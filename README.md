# Pdf_Rag_System

# 📄 Multi-PDF RAG Chatbot

## 🚀 Overview

The **Multi-PDF RAG Chatbot** is an AI-powered application that allows users to upload multiple PDF files and interact with them using natural language queries.
It uses **Retrieval-Augmented Generation (RAG)** to extract relevant information from documents and provide accurate answers.

---

## ✨ Features

* 📁 Upload multiple PDF files
* 🔍 Extract and process text automatically
* ✂️ Chunking of large documents for better retrieval
* 🧠 Semantic search using embeddings
* 🤖 AI-powered question answering (LLM-based)
* ⚡ Fast and interactive Streamlit UI
* 📚 Context-aware responses from documents

---

## 🛠️ Tech Stack

* Python 🐍
* Streamlit 🎈
* LangChain 🦜
* OpenAI / LLM Models 🤖
* FAISS / Vector Database 📦
* PyPDF 📄

---

## 📂 Project Structure

```
multi-pdf-rag/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Dependencies
├── rag.py
│                         # PDF reading logic
│                         # Chunking logic
│                         # Embeddings & storage
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

https://github.com/Gokulsrinivasan-s/Pdf_Rag_System

```bash

```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Then open:

```
http://localhost:8501
```

---

## 💡 How It Works

1. Upload multiple PDF files
2. Text is extracted and split into chunks
3. Chunks are converted into embeddings
4. Stored in a vector database (FAISS / Chroma)
5. User asks a question
6. Relevant chunks are retrieved
7. LLM generates final answer based on context

---

## 📸 Demo

<img width="1360" height="768" alt="Screenshot 2026-06-25 154021" src="https://github.com/user-attachments/assets/fbc0d845-9d08-4bd3-89d1-bad3665cce6b" />


---

## 🔮 Future Improvements

* Add support for Word & Excel files
* Improve memory-based chat history
* Deploy on cloud (AWS / HuggingFace / Render)
* Add authentication system

---

## 👨‍💻 Author

**Gokul S**
Machine Learning & Data Science Enthusiast
Python • LLM • RAG • AI Systems

---

## 📜 License

This project is open-source and available under the MIT License.
