from google import genai
from google.genai import errors # Importamos o módulo de erros
from dotenv import load_dotenv
import os
import json
import time # Importamos a biblioteca de tempo

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extrair_info_vaga(vaga_texto):
    modelo_escolhido = "gemini-3.1-flash-lite-preview" 
    prompt = f"Extraia as informações desta vaga: {vaga_texto}"

    # Sistema de Retry: Tenta até 3 vezes antes de desistir
    for tentativa in range(3):
        try:
            response = client.models.generate_content(
                model=modelo_escolhido,
                contents=prompt,
                config={
                    'response_mime_type': 'application/json',
                    'response_schema': {
                        'type': 'OBJECT',
                        'properties': {
                            'cargo': {'type': 'STRING'},
                            'tecnologias': {'type': 'ARRAY', 'items': {'type': 'STRING'}},
                            'nivel': {'type': 'STRING'},
                            'requisitos': {'type': 'ARRAY', 'items': {'type': 'STRING'}},
                            'diferenciais': {'type': 'ARRAY', 'items': {'type': 'STRING'}}
                        }
                    }
                }
            )
            
            # Se deu certo, sai do loop e processa o JSON
            try:
                return json.loads(response.text)
            except Exception as e:
                print(f"Erro ao converter para JSON: {e}")
                return {}

        except errors.ClientError as e:
            # Verifica se o erro é o 429 (Limite atingido)
            if e.code == 429:
                print(f"⚠️ Limite da API atingido. Pausando por 20 segundos... (Tentativa {tentativa + 1}/3)")
                time.sleep(20) # Pausa o script
            else:
                # Se for outro erro, mostra na tela e para tudo
                print(f"Erro na API: {e.message}")
                break
                
    return {}

# --- Execução ---
vaga = """Analista de Dados Pleno
iGreen Energy - Uberlândia, MG
Venha fazer parte da 3ª melhor empresa para se trabalhar em Minas Gerais!

A iGreen Energy foi reconhecida pelo Great Place To Work como uma das melhores empresas para se trabalhar no estado, graças à nossa cultura organizacional forte, ao respeito pelas pessoas e ao alto nível de engajamento dos nossos colaboradores.

Junte-se a nós e descubra o que torna essa experiência única!

Atividades:
Apoiar a coleta, organização e tratamento de dados de diferentes fontes
Desenvolver e atualizar relatórios e dashboards no Power BI
Criar consultas básicas em SQL para extração e conferência de dados
Auxiliar na análise de indicadores e resultados (KPIs)
Garantir a consistência e qualidade das informações utilizadas nos relatórios
Apoiar demandas pontuais de análise e relatórios

Requisitos:
Conhecimento intermediário a avançado em Excel (fórmulas, tabelas, gráficos, tabelas dinâmicas)
Conhecimento em Power BI (criação de relatórios e dashboards)
Conhecimento intermediário em SQL (SELECT, WHERE, JOIN)
Interesse em análise de dados e visualização de informações
Modelo 100% presencial.

Horário: Segunda à Sexta, das 9:00 às 18hrs.
Auxílio Alimentação: R$ 300,00
Auxílio Transporte: R$ 270,00
Salário: A combinar.
Tipo de vaga: Efetivo CLT
Pagamento: R$2.800,00 - R$3.500,00 por mês
Local do trabalho: Presencial""" 

dados = extrair_info_vaga(vaga)
print(json.dumps(dados, indent=4, ensure_ascii=False))