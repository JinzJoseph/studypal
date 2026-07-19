# 📚 StudyPal

StudyPal is an AI-powered study assistant built using **Python**, **Streamlit**, **LangChain**, **ChromaDB**, and **Groq LLM**. It uses **Retrieval-Augmented Generation (RAG)** to provide accurate, context-aware answers from uploaded study materials instead of relying solely on the language model's general knowledge.

---

## 🚀 Features

* 📖 Chat with study materials (PDFs)
* 🔍 Retrieval-Augmented Generation (RAG)
* 🧠 Semantic search using vector embeddings
* 💬 Context-aware conversational AI
* 📚 Subject and chapter selection
* 🎥 YouTube video recommendations for further learning
* ⚡ Fast response generation using Groq LLM
* 💾 ChromaDB vector storage

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Programming Language:** Python
* **LLM:** Groq (Llama 3.3 70B)
* **Framework:** LangChain
* **Embedding Model:** Hugging Face Sentence Transformers
* **Vector Database:** ChromaDB
* **Document Loader:** Unstructured
* **PDF Processing:** Unstructured PDF Loader
* **Video Search:** YouTube Search Python

---

## 📂 Project Structure

```text
StudyPal/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── config/
├── data/
├── vector_db/
├── loaders/
├── preprocessing/
├── embeddings/
├── vectorstore/
├── llm/
├── chatbot/
├── services/
├── utils/
└── scripts/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd StudyPal
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Example:

```env
GROQ_API_KEY=your_groq_api_key
DEVICE=cpu
```

---

## ▶️ Running the Project

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the URL displayed in the terminal (typically `http://localhost:8501`) in your web browser.

---

## 🧠 How It Works

1. Load study material (PDFs).
2. Extract text from the documents.
3. Split the text into smaller chunks.
4. Generate embeddings using a Hugging Face embedding model.
5. Store embeddings in ChromaDB.
6. Convert the user's question into an embedding.
7. Retrieve the most relevant document chunks.
8. Send the retrieved context to the LLM.
9. Generate a context-aware answer.
10. Display related YouTube videos for additional learning.

---

## 📌 Future Enhancements

* Support DOCX and PPTX files
* Flashcard generation
* AI-generated quizzes
* Chapter summaries
* User authentication
* Persistent chat history
* Multi-document upload
* Source citations
* Multiple LLM providers (Groq, Ollama, OpenAI)

---

## 📄 License

This project is intended for educational and learning purposes.
