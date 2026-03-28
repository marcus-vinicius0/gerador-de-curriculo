import pdfkit


def gerar_pdf(input_html, output_pdf, wkhtmltopdf_path=None):
    # Configuração opcional (caso precise no Windows)
    config = None
    if wkhtmltopdf_path:
        config = pdfkit.configuration(wkhtmltopdf=wkhtmltopdf_path)

    options = {
        "page-size": "A4",
        "margin-top": "2cm",
        "margin-bottom": "2cm",
        "margin-left": "3cm",
        "margin-right": "3cm",
        "encoding": "UTF-8"
    }

    pdfkit.from_file(
        input_html,
        output_pdf,
        configuration=config,
        options=options
    )

    print("✅ PDF gerado!")