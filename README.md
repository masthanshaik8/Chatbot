# 📄 PDF Chatbot using LangChain, ChromaDB & Ollama

## 📌 Overview

This project is a **Retrieval-Augmented Generation (RAG)** chatbot that enables users to ask questions from a PDF document using a locally running Large Language Model (LLM). The application reads a PDF, splits it into smaller text chunks, generates embeddings using HuggingFace Sentence Transformers, stores them in ChromaDB, retrieves the most relevant content, and produces accurate answers using **Ollama (Llama 3)**.

---

## ✨ Features

- 📄 Chat with PDF documents
- 🤖 Local LLM using Ollama (Llama 3)
- 🧠 HuggingFace Sentence Transformer Embeddings
- 🗄️ ChromaDB Vector Database
- 🔍 Semantic Search with RAG
- 🔒 Offline and Privacy-Friendly
- ⚡ Fast Document Retrieval

---

## 📂 Project Structure

```text
chatbot/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── TCS-annual-report-2024-2025.pdf
└── chroma_db/
```

---

## 🚀 Installation

### 1️⃣ Create and Activate Virtual Environment

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Install Ollama and Download Llama 3

```bash
ollama pull llama3
ollama serve
```

### 4️⃣ Add Your PDF

Place the PDF file inside the `data/` folder.

### 5️⃣ Run the Application

```bash
python app.py
```

---

## 🔄 Workflow

```
PDF
   ↓
Load Document
   ↓
Split into Chunks
   ↓
Generate Embeddings
   ↓
Store in ChromaDB
   ↓
Retrieve Relevant Chunks
   ↓
Build Prompt
   ↓
Ollama (Llama 3)
   ↓
Generate Answer
```

---

## 🛠 Technologies Used

- Python
- LangChain
- ChromaDB
- HuggingFace Sentence Transformers
- Ollama (Llama 3)
- PyPDF

---

## ✅ Advantages

- No OpenAI API required
- Runs completely on your local machine
- Privacy-friendly
- Accurate document-based responses
- Easily extendable for multiple PDFs

---

## ⚠️ Common Issues

| Issue | Solution |
|-------|----------|
| PDF not found | Verify the PDF exists inside the `data/` folder. |
| Ollama model missing | Run `ollama pull llama3`. |
| ChromaDB error | Delete the `chroma_db/` folder and rerun the application. |
| Import errors | Install all dependencies using `pip install -r requirements.txt`. |

---

## 🚀 Future Enhancements

- Streamlit Web Interface
- Flask/FastAPI REST API
- Multiple PDF Support
- Chat History
- Source Citations
- Voice Interaction

---

## 👨‍💻 Author

**Masthan Shaik**

Python Developer | AI/ML Enthusiast | Generative AI Learner