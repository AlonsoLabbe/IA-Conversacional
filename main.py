from fastapi import FastAPI
import openai
import os

app = FastAPI()

openai.api_key = os.getenv("OPENAI_API_KEY")

@app.get("/")
def root():
    return {"mensaje": "Servidor FastAPI funcionando 🚀"}

@app.post("/chat/")
def chat(mensaje: str, perfil: str):
    prompt = f"Eres {perfil}. Responde como en tu ficha pedagógica. Usuario: {mensaje}"
    respuesta = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "system", "content": prompt}]
    )
    return {"respuesta": respuesta.choices[0].message["content"]}