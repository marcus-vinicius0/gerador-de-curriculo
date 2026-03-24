from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("Buscando IDs exatos dos modelos Flash na sua chave...\n")

# Pede para a API listar todos os modelos disponíveis para você
for model in client.models.list():
    # Filtra só os que têm "flash" no nome para facilitar
    if "flash" in model.name.lower():
        print(f"Nome no Painel: {model.display_name}")
        print(f"ID PARA USAR NO CÓDIGO: {model.name}")
        print("-" * 40)