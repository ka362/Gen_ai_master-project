from fastapi import FastAPI
import ollama

app = FastAPI()

@app.get("/")
def home():

    return {
        "message":"Medical Claims RAG API"
    }


@app.post("/ask")
def ask_question(question:str):

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role":"user",
                "content":question
            }
        ]
    )

    return {
        "question":question,
        "answer":response["message"]["content"]
    }