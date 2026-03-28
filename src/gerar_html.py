import json


def lista_para_html(lista):
    return "\n".join([f"<li>{item}</li>" for item in lista])


def lista_inline(lista):
    return " | ".join(lista)


def experiencias_para_html(exps):
    html = ""
    for exp in exps:
        html += f"<p><strong>{exp['titulo']}</strong></p>"
        html += "<ul>"
        html += "".join([f"<li>{a}</li>" for a in exp["atividades"]])
        html += "</ul>"
    return html


def mapear_links(base):
    return {proj["id"]: proj["link"] for proj in base["projetos"]}


def projetos_para_html(projetos, links):
    html = ""
    for proj in projetos:
        link = links.get(proj["id"], "#")

        html += f'<p><strong><a href="{link}" target="_blank">{proj["nome"]}</a></strong></p>'
        html += "<ul>"
        html += "".join([f"<li>{d}</li>" for d in proj["descricao"]])
        html += "</ul>"
    return html


def gerar_html(curriculo_path, base_path, template_path, output_path):
    with open(curriculo_path, "r", encoding="utf-8") as f:
        dados = json.load(f)

    with open(base_path, "r", encoding="utf-8") as f:
        base = json.load(f)

    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    links = mapear_links(base)

    html = template
    html = html.replace("{{perfil}}", dados["perfil"])
    html = html.replace("{{tecnologias}}", dados["tecnologias"])
    html = html.replace("{{projetos}}", projetos_para_html(dados["projetos"], links))
    html = html.replace("{{experiencias}}", experiencias_para_html(dados["experiencias"]))
    html = html.replace("{{soft_skills}}", lista_inline(dados["soft_skills"]))

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print("✅ HTML gerado!")
