export const uploadDocument = async (file) => {
    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('http://127.0.0.1:8000/api/upload', {
            method: 'POST',
            body: formData,
        });
        return await response.json();
    } catch (error) {
        console.error('Error uploading document:', error);
        return { error: 'Upload failed' };
    }
};

export const queryDocument = async (query) => {
    try {
        const response = await fetch(`http://127.0.0.1:8000/api/query?query=${encodeURIComponent(query)}`, {
            method: 'POST',
        });
        return await response.json();
    } catch (error) {
        console.error('Error querying document:', error);
        return { error: 'Query failed' };
    }
};
