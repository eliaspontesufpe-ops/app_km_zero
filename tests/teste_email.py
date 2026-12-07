
import requests
from getpass import getpass

url = input("Cole a URL do App da Web: ").strip()
chave = getpass("Digite a chave API_SECRET: ")
email = input("Digite o e-mail destinatário: ").strip()


def testar_envio(secret):
    resposta = requests.post(
        url,
        json={
            "secret": secret,
            "email": email,
            "codigo": "12345678"
        },
        timeout=60
    )

    print("Status HTTP:", resposta.status_code)
    resposta.raise_for_status()

    dados = resposta.json()
    print("Resposta:", dados)

    return dados


try:
    print("\n=== TESTE 1: SEGURANÇA ===")

    resultado = testar_envio("chave_incorreta")

    if (
        resultado.get("sucesso") is False
        and resultado.get("erro") == "Acesso não autorizado"
    ):
        print("APROVADO: acesso não autorizado bloqueado.")
    else:
        print("REPROVADO: resposta de segurança inesperada.")
        raise SystemExit(1)

    print("\n=== TESTE 2: ENVIO DE E-MAIL ===")

    resultado = testar_envio(chave)

    if resultado.get("sucesso") is True:
        print("APROVADO: e-mail enviado pelo serviço.")
        print("Verifique a caixa de entrada e o spam.")
    else:
        print("REPROVADO: falha no envio.")

except requests.RequestException as erro:
    print("Erro de comunicação:", type(erro).__name__)

except ValueError:
    print("O serviço não retornou um JSON válido.")
