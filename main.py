import os
import json

from src.extrair_vaga import extrair_vaga
from src.gerar_curriculo import gerar_curriculo
from src.gerar_html import gerar_html
from src.gerar_pdf import gerar_pdf

CURRICULO_BASE_PATH = "data/curriculo_base.json"
VAGA_TXT_PATH = "data/vaga.txt"

OUTPUT_VAGA_JSON = "output/vaga.json"
OUTPUT_JSON = "output/curriculo_adaptado.json"
OUTPUT_HTML = "output/curriculo_final.html"
OUTPUT_PDF = "output/curriculo_final.pdf"

TEMPLATE_PATH = "data/template.html"
WKHTMLTOPDF_PATH = r"D:\programasBaixados\wkhtmltopdf\bin\wkhtmltopdf.exe"


def main():
    # =========================
    # ETAPA 1 - VAGA
    # =========================
    if os.path.exists(OUTPUT_VAGA_JSON):
        print("📄 Vaga já extraída, pulando...")
        with open(OUTPUT_VAGA_JSON, "r", encoding="utf-8") as f:
            vaga = json.load(f)
    else:
        print("📄 Extraindo vaga...")
        vaga = extrair_vaga(VAGA_TXT_PATH)

        with open(OUTPUT_VAGA_JSON, "w", encoding="utf-8") as f:
            json.dump(vaga, f, indent=2, ensure_ascii=False)

    # =========================
    # ETAPA 2 - CURRÍCULO
    # =========================
    if os.path.exists(OUTPUT_JSON):
        print("📚 Currículo já gerado, pulando...")
    else:
        print("🤖 Gerando currículo...")

        with open(CURRICULO_BASE_PATH, "r", encoding="utf-8") as f:
            base = json.load(f)

        curriculo = gerar_curriculo(vaga, base)

        if not curriculo:
            print("❌ Falha ao gerar currículo")
            return

        with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
            json.dump(curriculo, f, indent=2, ensure_ascii=False)

    # =========================
    # ETAPA 3 - HTML
    # =========================
    if os.path.exists(OUTPUT_HTML):
        print("🌐 HTML já gerado, pulando...")
    else:
        print("🌐 Gerando HTML...")
        gerar_html(
            OUTPUT_JSON,
            CURRICULO_BASE_PATH,
            TEMPLATE_PATH,
            OUTPUT_HTML
        )

    # =========================
    # ETAPA 4 - PDF
    # =========================
    if os.path.exists(OUTPUT_PDF):
        print("📄 PDF já gerado, pulando...")
    else:
        print("📄 Gerando PDF...")
        gerar_pdf(OUTPUT_HTML, OUTPUT_PDF, WKHTMLTOPDF_PATH)

    print("✅ Pipeline finalizado!")


if __name__ == "__main__":
    main()