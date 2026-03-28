from google import genai
from google.genai import errors
from dotenv import load_dotenv
import os
import json
import time

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extrair_info_vaga(vaga_texto):
    # modelo = "gemini-3-flash-preview"
    modelo = "gemini-3.1-flash-lite-preview"

    prompt = f"""
Extraia as informações da vaga abaixo e retorne em JSON:

{vaga_texto}
"""

    for tentativa in range(3):
        try:
            response = client.models.generate_content(
                model=modelo,
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_schema": {
                        "type": "OBJECT",
                        "properties": {
                            "cargo": {"type": "STRING"},
                            "tecnologias": {"type": "ARRAY", "items": {"type": "STRING"}},
                            "nivel": {"type": "STRING"},
                            "requisitos": {"type": "ARRAY", "items": {"type": "STRING"}},
                            "diferenciais": {"type": "ARRAY", "items": {"type": "STRING"}},
                            "soft_skills": {"type": "ARRAY", "items": {"type": "STRING"}}
                        }
                    }
                }
            )
            return json.loads(response.text)

        except errors.ClientError as e:
            if e.code == 429:
                print("⚠️ Rate limit... aguardando")
                time.sleep(20)
            else:
                print("Erro:", e.message)
                break

    return {}


def extrair_vaga(caminho_txt):
    with open(caminho_txt, "r", encoding="utf-8") as f:
        vaga_texto = f.read()

    return extrair_info_vaga(vaga_texto)

