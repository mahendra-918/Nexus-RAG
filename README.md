# Nexus-RAG

Nexus-RAG is a High-Precision Retrieval-Augmented Generation (RAG) system. 
This repository contains a full-stack application built with a **FastAPI** backend and a **React + Vite** frontend.

## 🚀 Features

- **Backend**: High-performance API built with FastAPI.
- **Frontend**: Fast and responsive UI built with React, Vite, and Tailwind CSS.
- **RAG Architecture**: Designed for accurate information retrieval and augmented generation.

---

## 📁 Project Structure

- `backend/` - Contains the Python FastAPI server, ChromaDB integrations, system logic, and APIs.
- `frontend/` - Contains the React Vite frontend application.
- `Nexus-PRD.pdf` - Project Requirements Document detailing the scope and objectives.

---

## ⚙️ Prerequisites

Before you begin, ensure you have the following installed:
- [Python 3.9+](https://www.python.org/downloads/)
- [Node.js 18+](https://nodejs.org/) (Recommended 20+)

---

## 🛠️ Installation & Setup

### 1. Backend Setup

Navigate to the backend directory, create a virtual environment, and install dependencies:

```bash
cd backend
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies (assuming you have a requirements.txt or pipenv set up)
pip install -r requirements.txt
```

### 2. Frontend Setup

Navigate to the frontend directory and install the Node dependencies:

```bash
cd frontend
npm install
```

---

## 🚦 Running the Application

### Start the Backend Server

With the virtual environment activated, navigate to the `backend` folder and start the FastAPI server:

```bash
cd backend
uvicorn app.main:app --reload
```
The FastAPI backend will be running at [http://localhost:8000](http://localhost:8000).
Interactive API documentation (Swagger) is available at [http://localhost:8000/docs](http://localhost:8000/docs).

### Start the Frontend Server

In a new terminal window, navigate to the `frontend` folder and start the Vite development server:

```bash
cd frontend
npm run dev
```
The React frontend will be running at [http://localhost:5173](http://localhost:5173).

---

## 📄 License

This project is proprietary. All rights reserved.
