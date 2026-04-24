from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from backend.data import data

chat_history = []

model = SentenceTransformer('all-MiniLM-L6-v2')

questions = [item["question"] for item in data]
embeddings = model.encode(questions)

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))


def get_answer(query):
    chat_history.append({"user": query})
    query_lower = query.lower()

    if query_lower in ["hi", "hello", "hey"]:
       return {
        "question": query,
        "answer": "Hello! 😊 How can I help you today?",
        "confidence": 1.0
        }

    if query_lower in ["ok", "okay", "thanks", "thank you"]:
        return {
        "question": query,
        "answer": "You're welcome! 😊",
        "confidence": 1.0
        }
    if "how are you" in query_lower:
        return {
        "question": query,
        "answer": "I'm just a bot, but I'm doing great! 😄 How can I help you?",
        "confidence": 1.0
        }
    
    if "explain more" in query_lower or "tell me more" in query_lower:
        if chat_history:
            last_question = chat_history[-2]["user"] if len(chat_history) > 1 else ""
        
            return {
            "question": query,
            "answer": f"You asked about '{last_question}'. Here's more info: Try asking a more specific question!",
            "confidence": 0.9
         }

    query_vector = model.encode([query])

    D, I = index.search(query_vector, k=3)

    best_score = D[0][0]

    if best_score > 1.0:
        return {
            "question": query,
            "answer": "Sorry, I don't know the answer.",
            "confidence": float(best_score)
        }

    best_index = I[0][0]
    final_answer = data[best_index]["answer"]

    return {
        "question": query,
        "answer": f"Based on my knowledge: {final_answer}",
        "confidence": float(best_score)
    }