from llama_index.core import VectorStoreIndex, Settings
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.core.retrievers import QueryFusionRetriever
from llama_index.retrievers.bm25 import BM25Retriever
from flashrank import Ranker, RerankRequest
import chromadb
from llama_index.llms.groq import Groq
from app.core.config import settings

reranker = Ranker()

def query_engine(query_str: str):
    print(f"Received query: {query_str}")
    
    # 1. Setup Local Models
    embed_model = HuggingFaceEmbedding(model_name=settings.EMBEDDING_MODEL)
    Settings.embed_model = embed_model
    
    # Using Llama 3.3 via Groq
    llm = Groq(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        api_key=settings.GROQ_API_KEY
    )
    Settings.llm = llm

    try:
        # 2. Connect to local ChromaDB
        db = chromadb.PersistentClient(path=settings.CHROMA_DB_DIR)
        chroma_collection = db.get_collection("nexus_documents")
        vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
        
        # 3. Create Index and Vector Retriever
        index = VectorStoreIndex.from_vector_store(
            vector_store,
            embed_model=embed_model,
        )
        
        # Pull underlying documents for BM25
        # (In a true production app, BM25 state is persisted separately, but for now we rebuild from Chroma)
        nodes = index.docstore.docs.values() if index.docstore else []
        
        vector_retriever = index.as_retriever(similarity_top_k=25)
        
        if len(nodes) > 0:
            bm25_retriever = BM25Retriever.from_defaults(nodes=nodes, similarity_top_k=25)
            # Combine both retrievers into a Hybrid Search Retriever
            retriever = QueryFusionRetriever(
                [vector_retriever, bm25_retriever],
                similarity_top_k=25,
                num_queries=1,  # Number of query variations to generate (set to 1 to bypass LLM rewriting for speed right now)
                mode="reciprocal_rank",
            )
        else:
            retriever = vector_retriever

        # 4. Retrieve initial Top 25 Nodes
        retrieved_nodes = retriever.retrieve(query_str)
        
        # 5. Cross-Encoder Re-ranking using FlashRank
        # Format the nodes for FlashRank
        passages = [
            {"id": i, "text": node.node.get_content(), "meta": node.node.metadata}
            for i, node in enumerate(retrieved_nodes)
        ]
        
        rerankrequest = RerankRequest(query=query_str, passages=passages)
        rerank_results = reranker.rerank(rerankrequest)
        
        # Take the true Top 5 passages after strict reranking
        top_5_results = rerank_results[:5]
        
        # Build Context String for LLM
        context_str = "\n\n".join([res['text'] for res in top_5_results])
        
        # 6. Final LLM Synthesis
        prompt = f"""
        Context information is below.
        ---------------------
        {context_str}
        ---------------------
        Given the context information and not prior knowledge, answer the query.
        Be precise and cite your sources.
        
        Query: {query_str}
        Answer: 
        """
        
        response = llm.complete(prompt)
        
        # 7. Extract sources for UI citation
        sources = []
        for res in top_5_results:
            sources.append({
                "score": float(res.get("score", 0)),
                "text": res["text"][:200] + "...", 
                "metadata": res.get("meta", {})
            })

        return {
            "answer": str(response.text),
            "sources": sources
        }
    except ValueError as e:
        # Happens if the collection doesn't exist yet
        return {
            "answer": "The Knowledge Base is empty. Please upload a document first.",
            "sources": []
        }
    except Exception as e:
        print(f"Error during retrieval: {str(e)}")
        return {
            "answer": f"An error occurred during retrieval: {str(e)}",
            "sources": []
        }
