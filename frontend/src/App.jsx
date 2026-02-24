import React, { useState } from 'react';
import { uploadDocument, queryDocument } from './services/api';

function App() {
  const [file, setFile] = useState(null);
  const [query, setQuery] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  const [isLoading, setIsLoading] = useState(false);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) return;
    setIsLoading(true);
    const res = await uploadDocument(file);
    alert(res.message || res.error);
    setIsLoading(false);
  };

  const handleQuery = async () => {
    if (!query.trim()) return;
    
    // Add user message to UI
    const newChat = [...chatHistory, { role: 'user', content: query }];
    setChatHistory(newChat);
    setQuery('');
    setIsLoading(true);

    const res = await queryDocument(query);
    
    // Add bot response to UI
    setChatHistory([...newChat, { role: 'bot', content: res.details?.answer || res.message || res.error }]);
    setIsLoading(false);
  };

  return (
    <div className="flex h-screen bg-gray-50">
      {/* Sidebar - Document Management */}
      <div className="w-1/3 bg-white border-r p-6 flex flex-col shadow-sm">
        <h1 className="text-2xl font-bold mb-6 text-gray-800">Nexus-RAG</h1>
        
        <div className="bg-gray-50 p-4 rounded-lg border border-dashed border-gray-300">
          <h2 className="text-lg font-semibold mb-2">Upload Context</h2>
          <input 
            type="file" 
            accept=".pdf" 
            onChange={handleFileChange}
            className="mb-4 block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-md file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
          />
          <button 
            onClick={handleUpload}
            disabled={!file || isLoading}
            className="w-full bg-blue-600 text-white py-2 px-4 rounded hover:bg-blue-700 disabled:opacity-50 transition-colors"
          >
            {isLoading ? 'Processing...' : 'Upload API Document'}
          </button>
        </div>
      </div>

      {/* Main Chat Area */}
      <div className="flex-1 flex flex-col">
        <div className="flex-1 p-6 overflow-y-auto w-full max-w-4xl mx-auto">
          {chatHistory.length === 0 ? (
            <div className="flex items-center justify-center h-full text-gray-400">
              Upload a document and ask a question to start.
            </div>
          ) : (
            chatHistory.map((msg, idx) => (
              <div key={idx} className={`mb-4 flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                <div className={`p-4 rounded-lg max-w-[80%] shadow-sm ${msg.role === 'user' ? 'bg-blue-600 text-white' : 'bg-white border text-gray-800'}`}>
                  {msg.content}
                </div>
              </div>
            ))
          )}
        </div>

        {/* Input Area */}
        <div className="p-4 bg-white border-t">
          <div className="max-w-4xl mx-auto flex gap-4">
            <input 
              type="text" 
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleQuery()}
              placeholder="Ask a question about your documents..."
              className="flex-1 border rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <button 
              onClick={handleQuery}
              disabled={!query.trim() || isLoading}
              className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 disabled:opacity-50 font-medium transition-colors"
            >
              Send
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
