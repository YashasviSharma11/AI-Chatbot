# AI Chatbot( using FastAPI & FAISS)

# Overview
This is a simple AI chatbot built using FastAPI, FAISS, and sentence embeddings.  
It can answer questions based on stored knowledge and also provides a confidence score with each response.

The chatbot includes basic conversational handling for greetings like "hi", "hello", etc., and a clean chat-style frontend interface.

---

## 🚀 Features
- FastAPI backend for API handling
- Semantic search using FAISS
- Sentence embeddings using sentence-transformers
- Rule-based replies for basic conversation
- WhatsApp-style chat UI (HTML, CSS, JavaScript)
- Confidence score for each response

---

## 🛠️ Tech Stack
- Python
- FastAPI
- FAISS
- Sentence Transformers
- HTML, CSS, JavaScript

---

## 📂 Project Structure
Chatbot/
│
├── backend/
│   ├── main.py
│   ├── model.py
│   └── data.py
│
├── frontend/
│   └── index.html
│
├── README.md
├── requirements.txt
└── .gitignore

---

## ▶️ How to Run

### 1. Clone the repository
git clone https://github.com/yashasvisharma11/ai-chatbot.git  
cd ai-chatbot

---

### 2. Install dependencies
pip install -r requirements.txt

---

### 3. Run backend server
uvicorn backend.main:app --reload

---

### 4. Run frontend
python -m http.server 5500

Open in browser:  
http://127.0.0.1:5500/frontend/index.html

---

## 💬 Example Queries
- What is AI?
- What is Machine Learning?
- Hi / Hello

---

#Demo
![Chatbot UI](frontend/Screenshot.png)

---

# Future Improvements
- Add conversational memory
- Integrate LLM for human-like responses
- Improve UI/UX
- Deploy the project online

---

# Author
Yashasvi Sharma