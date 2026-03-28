# 🤖 Gerador de Currículos com Agentes de IA

Em processos seletivos modernos, não basta ter um bom currículo — ele precisa estar alinhado com cada vaga. Sistemas de triagem automatizados (ATS) e recrutadores buscam palavras-chave, contexto técnico e aderência direta aos requisitos.

Este projeto nasce exatamente desse problema:

Como adaptar um currículo de forma estratégica, consistente e escalável para diferentes vagas, sem inventar informações?

A solução proposta é um pipeline baseado em Agentes de IA, onde cada etapa simula o comportamento de um especialista:

Um agente interpreta a vaga
Outro reestrutura o currículo com foco estratégico
Outros cuidam da apresentação e entrega final

💡 O diferencial não está apenas no uso de IA, mas na organização do processo como um sistema inteligente e modular, inspirado em arquiteturas reais utilizadas em produtos de IA.

Com isso, o projeto demonstra na prática:

Aplicação de IA em um problema real
Engenharia de prompt orientada a resultado
Organização de código com separação de responsabilidades
Construção de pipelines automatizados

---

## 🚀 Por que esse projeto é diferente?

Em vez de apenas chamar uma API de IA, este projeto simula um **sistema de agentes especializados**, onde cada etapa do pipeline possui uma responsabilidade clara:

* 🧠 Agente de Extração de Vaga
* ✍️ Agente de Adaptação de Currículo
* 🌐 Agente de Renderização (HTML)
* 📄 Agente de Conversão (PDF)

Isso aproxima o projeto de arquiteturas modernas usadas em sistemas reais com IA.

---

## ⚙️ Arquitetura baseada em Agentes

O sistema funciona como um pipeline inteligente:

1. **Agente de Extração de Vaga**

   * Interpreta texto bruto
   * Estrutura dados (cargo, tecnologias, requisitos)

2. **Agente de Currículo**

   * Analisa vaga vs currículo base
   * Reorganiza conteúdo estrategicamente
   * Otimiza para ATS

3. **Agente de HTML**

   * Transforma JSON estruturado em layout profissional

4. **Agente de PDF**

   * Converte HTML em documento final pronto para envio

---

## 📁 Estrutura do Projeto

```
gerador-de-curriculo/
│
├── src/
│   ├── extrair_vaga.py        # Agente de extração
│   ├── gerar_curriculo.py     # Agente de adaptação
│   ├── gerar_html.py          # Agente de renderização
│   ├── gerar_pdf.py           # Agente de conversão
│   └── main.py                # Orquestrador dos agentes
│   └── template.html
│
├── data/
│   ├── curriculo_base.json
│   ├── vaga.txt
│   └── vaga.json
│
├── output/
│   ├── curriculo_adaptado.json
│   ├── curriculo_final.html
│   └── curriculo_final.pdf
│
├── .env
├── requirements.txt
└── README.md
```

---

## 🧩 Tecnologias Utilizadas

* Python 3.10+
* Google Gemini API
* pdfkit
* wkhtmltopdf
* python-dotenv

---

## 🔑 Configuração

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/gerador-de-curriculo.git
cd gerador-de-curriculo
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
source venv/bin/activate
venv\\Scripts\\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar API Key

Crie um arquivo `.env`:

```env
GEMINI_API_KEY=sua_chave_aqui
```

---

## 📄 Dependência externa

Instale o **wkhtmltopdf**:

👉 [https://wkhtmltopdf.org/downloads.html](https://wkhtmltopdf.org/downloads.html)

---

## ▶️ Execução

Primeiro coloque a vaga de interesse em `data/vaga.txt` e o currículo base em `data/curriculo_base.json`. Depois, execute:
```bash
python -m src.main
```

---

## 🧠 Inteligência do Sistema

O sistema aplica conceitos reais de IA:

* Engenharia de prompt avançada
* Extração estruturada de dados
* Adaptação semântica de conteúdo
* Otimização para sistemas ATS

⚠️ **Importante:**

* Nenhuma informação é inventada
* Apenas reorganização estratégica e melhoria de escrita

---

## 🔁 Pipeline Inteligente (Economia de API)

* Evita chamadas desnecessárias à IA
* Reutiliza resultados já gerados
* Permite recuperação de falhas sem reprocessar tudo

---

## 🛠️ Possíveis Evoluções

* CLI interativa (`python main.py vaga.txt`)
* API com FastAPI
* Interface web
* Sistema multi-agente mais avançado
* Cache inteligente por hash

---

## 📌 Resultado

Entrada:

```
data/vaga.txt
```

Saída:

```
output/curriculo_final.pdf
```

