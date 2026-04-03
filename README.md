# 📄 PDF RAG Chatbot (LangChain + Ollama)

A **production-ready conversational AI chatbot** that allows users to upload PDF documents and ask questions using **Retrieval-Augmented Generation (RAG)** — powered by a **local LLM (Mistral via Ollama)**.

---

## 🚀 Demo Features

* 📂 Upload any PDF document
* 🔍 Semantic search using vector embeddings
* 💬 Conversational chat with memory
* 🧠 Context-aware answers (RAG pipeline)
* ⚡ Runs completely **locally (no API required)**

---

## 🧠 Tech Stack

* **LangChain (LCEL)** – LLM orchestration
* **FAISS** – Vector database for similarity search
* **Ollama (Mistral)** – Local LLM
* **Sentence Transformers** – Embeddings
* **Streamlit** – Web UI
* **PyPDF2** – PDF processing

---

## 📁 Project Structure

```
pdf-rag-chatbot/
│
├── app/
│   ├── __init__.py
│   ├── main.py              # Streamlit UI (entry point)
│   ├── rag_chain.py        # RAG pipeline
│   ├── pdf_utils.py        # PDF loading + chunking
│   ├── vector_store.py     # FAISS vector DB
│   ├── llm.py              # Ollama LLM setup
│
├── requirements.txt       # Dependencies
├── README.md
├── .gitignore
```

---

## 🔧 Installation & Setup

---

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/pdf-rag-chatbot.git
cd pdf-rag-chatbot
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux

# OR

venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🧠 Install Ollama (Local LLM)

👉 Download and install Ollama:

https://ollama.com

---

### Pull Mistral Model

```bash
ollama pull mistral
```

---

### Run Model (Test)

```bash
ollama run mistral
```

---

## ▶️ Run Application

```bash
streamlit run app/main.py
```

👉 App will open in browser:

```
http://localhost:8501
```

---

## 🧪 How to Use

1. Upload a PDF file
2. Ask questions related to the document
3. Chat with the system (supports follow-ups)

---

## 🧠 How It Works (RAG Pipeline)

```
User Query
   ↓
Retriever (FAISS)
   ↓
Relevant Context
   ↓
Prompt + Chat History
   ↓
LLM (Mistral via Ollama - Local)
   ↓
Final Answer
```

---

## ✨ Key Features Explained

### 🔍 Semantic Search

Uses embeddings to find **meaningful matches**, not just keywords.

---

### 🧠 Conversational Memory

Maintains chat history to support **context-aware follow-up questions**.

---

### ⚡ Fully Local AI

* No API keys required
* No external dependencies
* Runs completely on your machine

---

### ⚡ Modular Architecture

Code is split into:

* LLM
* Vector DB
* RAG chain
* UI

---

## ⚠️ Limitations

* Performance depends on local hardware (CPU/RAM)
* Slower than cloud LLMs on low-end machines
* Chat history stored in session (not persistent)

---

## 🚀 Future Improvements

* 💬 ChatGPT-style UI (message bubbles)
* 📚 Multi-PDF support
* 🧠 Persistent memory (SQLite / Redis)
* 🌐 Cloud deployment (with fallback LLM)
* ⚡ GPU acceleration for faster inference

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 🙌 Acknowledgements

* Ollama for local LLM runtime
* LangChain for orchestration framework
* Streamlit for rapid UI development

---

## ⭐ If you found this useful

Give it a ⭐ on GitHub and share!

---
