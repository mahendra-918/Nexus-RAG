import os
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, StorageContext, Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
import chromadb
from app.core.config import settings

def process_document(file_path: str):
    """
    Ingests a PDF document, chunks it using a local sentence splitter,
    generates embeddings using a local HuggingFace model, 
    and stores them in a local ChromaDB instance.
    """
    if not os.path.exists(file_path):
        return {"status": "error", "message": "File not found"}

    print(f"Loading document: {file_path}")
    documents = SimpleDirectoryReader(input_files=[file_path]).load_data()

    print("Configuring local embedding model...")
    # Setup local HuggingFace Embedding model
    embed_model = HuggingFaceEmbedding(model_name=settings.EMBEDDING_MODEL)
    Settings.embed_model = embed_model
    
    # Text Splitting - default is 1024 chunk size with 200 overlap
    node_parser = SentenceSplitter(chunk_size=1024, chunk_overlap=200)
    Settings.node_parser = node_parser
    
    print("Connecting to local ChromaDB...")
    db = chromadb.PersistentClient(path=settings.CHROMA_DB_DIR)
    chroma_collection = db.get_or_create_collection("nexus_documents")
    
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    print("Creating Vector Store Index...")
    index = VectorStoreIndex.from_documents(
        documents,
        storage_context=storage_context,
        show_progress=True
    )

    return {
        "status": "success", 
        "file": os.path.basename(file_path),
        "documents_loaded": len(documents)
    }
