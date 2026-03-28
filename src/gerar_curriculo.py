from google import genai
from google.genai import errors
from dotenv import load_dotenv
import os
import json
import time

# =========================
# CONFIG
# =========================
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# =========================
# FUNÇÃO PRINCIPAL
# =========================
def gerar_curriculo(vaga, base):
    # modelo = "gemini-2.5-flash-lite"
    modelo = "gemini-3.1-flash-lite-preview"
    #modelo = "gemini-3-flash-preview"

    prompt = f"""
Você é um especialista em currículos técnicos.

Seu objetivo é adaptar o currículo para maximizar aderência à vaga, SEM inventar informações.

REGRAS:
- NÃO invente nenhuma informação
- Use apenas dados do currículo base
- NÃO adicione tecnologias, experiências ou resultados inexistentes
- Apenas reescreva, reorganize e priorize
- Use palavras-chave da vaga quando possível

========================
ANÁLISE (OBRIGATÓRIA)
========================
Antes de gerar o currículo:
- Compare vaga e currículo base
- Identifique:
  - tecnologias em comum
  - áreas em comum (ex: dados, backend, web)
  - experiências relevantes
  - lacunas

Use isso para decidir o que destacar.
- Priorize o que é mais relevante
- NÃO tentar compensar lacunas com invenção ou exagero

========================
PERFIL
========================
- Comece com o cargo da vaga (remover júnior/pleno/sênior)
- Formato:
  "<cargo> com experiência em ..."
- Incluir:
  - principais tecnologias da vaga presentes no currículo
  - área principal (dados, backend, etc.)
- Evitar:
  - frases genéricas
  - buzzwords vazias

========================
TECNOLOGIAS
========================
- Priorize tecnologias da vaga
- Mantenha tecnologias complementares relevantes
- Agrupe por categoria
- Manter consistência com currículo base

========================
PROJETOS (CRÍTICO)
========================
Cada projeto possui:
- id
- tecnologias
- topicos
- area
- peso

REGRAS:
- Selecione entre 2 e 4 projetos mais relevantes
- Priorize por:
  1. Match de tecnologias com a vaga
  2. Match de área
  3. Peso do projeto

- NÃO inventar projetos
- NÃO alterar IDs
- NÃO criar novos IDs

DESCRIÇÃO:
- Reescrever de forma técnica e objetiva
- Cada projeto deve ter de 2 a 4 bullets
- Incluir:
  - tecnologias usadas
  - objetivo
  - contexto (ex: ETL, backend, otimização, etc.)
- Usar termos da vaga quando possível


EXPERIÊNCIAS:
- Reescrever atividades com mais densidade técnica
- Inclua tecnologias quando relevante
- Sempre que possível, adicione contexto ou finalidade (ex: para análise de dados, melhoria de sistema, etc.)
- Incorpore soft skills de forma implícita nas atividades (ex: comunicação, colaboração, organização)
- Priorize experiências mais relevantes
- Preserve SEMPRE as datas originais das experiências
- Nunca remova ou altere períodos (ex: 2024/25)
- As datas devem aparecer junto ao título ou claramente visíveis

SOFT SKILLS:
- Usar apenas as do currículo base
- Selecionar até 5 mais relevantes
- Priorizar alinhadas com a vaga
- Não inventar

COMPORTAMENTO:
- NÃO exagerar experiência
- NÃO tentar "compensar" lacunas
- Ser estratégico e honesto

FORMATAÇÃO:
- Seja claro, direto e profissional
- Evite repetições
- Evite textos muito longos ou muito vagos

VAGA:
{json.dumps(vaga, ensure_ascii=False)}

CURRÍCULO BASE:
{json.dumps(base, ensure_ascii=False)}

RETORNE JSON:

{{
  "perfil": "texto",

  "tecnologias": "<p><strong>Categoria:</strong> techs</p>",

  "soft_skills": ["string"],

  "projetos": [
    {{
      "id": "string",
      "nome": "string",
      "descricao": ["string"]
    }}
  ],

  "experiencias": [
    {{
      "titulo": "texto",
      "atividades": ["texto"]
    }}
  ]
}}
"""

    # =========================
    # RETRY (3 tentativas)
    # =========================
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
                            "perfil": {"type": "STRING"},
                            "tecnologias": {"type": "STRING"},
                            "soft_skills": {
                                "type": "ARRAY",
                                "items": {"type": "STRING"}
                            },
                            "projetos": {
                                "type": "ARRAY",
                                "items": {
                                    "type": "OBJECT",
                                    "properties": {
                                        "id": {"type": "STRING"},
                                        "nome": {"type": "STRING"},
                                        "descricao": {
                                            "type": "ARRAY",
                                            "items": {"type": "STRING"}
                                        }
                                    }
                                }
                            },
                            "experiencias": {
                                "type": "ARRAY",
                                "items": {
                                    "type": "OBJECT",
                                    "properties": {
                                        "titulo": {"type": "STRING"},
                                        "atividades": {
                                            "type": "ARRAY",
                                            "items": {"type": "STRING"}
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            )

            return tratar_resposta_json(response.text)

        except errors.ClientError as e:
            if e.code == 429:
                print(f"⚠️ Rate limit... aguardando 20s (tentativa {tentativa+1}/3)")
                time.sleep(20)
            else:
                print(f"❌ Erro na API: {e.message}")
                break

        except Exception as e:
            print(f"❌ Erro inesperado: {e}")

    return {}

def tratar_resposta_json(resposta):
    if not resposta:
        print("❌ Resposta vazia da IA")
        return {}

    resposta = resposta.strip()

    # Remove markdown ```json
    if resposta.startswith("```"):
        resposta = resposta.replace("```json", "").replace("```", "").strip()

    # Extrai JSON dentro do texto
    inicio = resposta.find("{")
    fim = resposta.rfind("}") + 1

    if inicio != -1 and fim != -1:
        resposta = resposta[inicio:fim]

    try:
        return json.loads(resposta)
    except Exception as e:
        print("❌ Erro ao converter JSON:")
        print(resposta)
        print(e)
        return {}

# =========================
# EXECUÇÃO
# =========================
if __name__ == "__main__":

    # Carrega arquivos
    try:
        with open("data/vaga.json", "r", encoding="utf-8") as f:
            vaga = json.load(f)

        with open("data/curriculo_base.json", "r", encoding="utf-8") as f:
            base = json.load(f)

    except Exception as e:
        print(f"❌ Erro ao carregar arquivos: {e}")
        exit()

    # Gera currículo
    curriculo = gerar_curriculo(vaga, base)

    if not curriculo:
        print("❌ Falha ao gerar currículo")
        exit()

    # Salva resultado
    try:
        with open("output/curriculo_adaptado.json", "w", encoding="utf-8") as f:
            json.dump(curriculo, f, ensure_ascii=False, indent=2)

        print("✅ curriculo_adaptado.json gerado com sucesso!")

    except Exception as e:
        print(f"❌ Erro ao salvar arquivo: {e}")