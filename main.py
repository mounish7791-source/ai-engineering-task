from fastapi import FastAPI
from transformers import pipeline

app = FastAPI()

print("Loading AI model...")

generator = pipeline(
    "text-generation",
    model="gpt2"
)

print("Model loaded!")

@app.get("/")
def home():

    return {
        "message": "AI API Running"
    }

@app.get("/generate")
def generate(prompt: str):

    result = generator(
        prompt,
        max_length=50
    )

    return {
        "response": result[0]["generated_text"]
    }