
import json
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
import socket


def consultar_api(url):
    """Realiza consulta HTTP com tratamento de erros."""
    try:
        requisicao = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urlopen(requisicao, timeout=15) as resposta:
            return json.loads(resposta.read().decode("utf-8"))

    except HTTPError as erro:
        raise Exception(f"Erro HTTP: {erro.code}")

    except URLError as erro:
        raise Exception(
            f"Falha de conexão com a API: {erro.reason}"
        )

    except socket.timeout:
        raise Exception("Tempo limite de conexão excedido.")


def consultar_cep(cep):
    """Consulta endereço utilizando ViaCEP."""

    cep = "".join(c for c in str(cep) if c.isdigit())

    if len(cep) != 8:
        raise ValueError("O CEP deve conter exatamente 8 números.")

    url = f"https://viacep.com.br/ws/{cep}/json/"

    dados = consultar_api(url)

    if dados.get("erro"):
        raise ValueError("CEP não encontrado.")

    return dados


def consultar_cotacao():
    """Consulta cotação do dólar utilizando AwesomeAPI."""

    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

    dados = consultar_api(url)

    if "USDBRL" not in dados:
        raise ValueError("Cotação não encontrada.")

    return dados["USDBRL"]


if __name__ == "__main__":

    print("\n===== TESTE DA API VIACEP =====")

    try:
        resultado = consultar_cep("01001000")
        print(json.dumps(resultado, indent=4, ensure_ascii=False))

    except Exception as erro:
        print(f"Erro ViaCEP: {erro}")

    print("\n===== TESTE DA AWESOMEAPI =====")

    try:
        resultado = consultar_cotacao()
        print(f"Dólar: R$ {resultado['bid']}")

    except Exception as erro:
        print(f"Erro AwesomeAPI: {erro}")
