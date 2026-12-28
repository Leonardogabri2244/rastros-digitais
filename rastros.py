
from datetime import datetime

DOMINIO = input("Digite o domínio para investigar: ").strip().lower()

fontes = [
    {
        "nome": "IANA — Example Domains",
        "url": "https://www.iana.org/help/example-domains",
        "informacao": "Example.com é reservado para documentação e exemplos."
    },
    {
        "nome": "ICANN — Domínios",
        "url": "https://www.icann.org/",
        "informacao": "A ICANN coordena políticas e processos relacionados aos nomes de domínio."
    }
]


def validar_dominio(dominio):
    if not dominio:
        return False

    if " " in dominio:
        return False

    if "." not in dominio:
        return False

    if dominio.startswith(".") or dominio.endswith("."):
        return False

    return True



def gerar_relatorio():
    data = datetime.now().strftime("%d/%m/%Y %H:%M")

    with open("relatorio.md", "w", encoding="utf-8") as arquivo:
        arquivo.write("# Relatório OSINT\n\n")
        arquivo.write(f"**Domínio investigado:** {DOMINIO}\n\n")
        arquivo.write(f"**Data:** {data}\n\n")

        arquivo.write("## Informações encontradas\n\n")
        arquivo.write("Nenhuma informação específica sobre este domínio foi coletada.\n\n")

        arquivo.write("## Fontes de referência\n\n")

        for fonte in fontes:
            arquivo.write(f"### {fonte['nome']}\n")
            arquivo.write(f"- Contexto: {fonte['informacao']}\n")
            arquivo.write(f"- Fonte: {fonte['url']}\n\n")

        arquivo.write("## Limites da investigação\n\n")
        arquivo.write("- Foram utilizadas fontes públicas de referência.\n")
        arquivo.write("- Não foram realizados testes de invasão ou varreduras.\n")
        arquivo.write("- Informações não verificadas não foram tratadas como fatos.\n")

    print("Relatório criado com sucesso: relatorio.md")


if validar_dominio(DOMINIO):
    gerar_relatorio()
else:
    print("Domínio inválido! Tente novamente.")
