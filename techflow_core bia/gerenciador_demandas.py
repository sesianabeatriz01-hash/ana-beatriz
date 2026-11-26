
# TECHFLOW CORE
# ETAPA 07 - GERENCIADOR DE DEMANDAS

from utils import (
    limpar_tela,
    exibir_cabecalho,
    validar_texto_nao_vazio,
    validar_prioridade,
    formatar_cep
)

demandas = []


def cadastrar_demanda():
    """Cadastra uma demanda e verifica a integridade dos dados."""
    exibir_cabecalho("CADASTRAR DEMANDA")

    try:
        identificador = int(input("Digite o ID: "))
    except ValueError:
        print("Erro: o ID deve ser um numero inteiro.")
        return

    if identificador <= 0:
        print("Erro: o ID deve ser maior que zero.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            print("Erro: este ID ja esta cadastrado.")
            return

    titulo = validar_texto_nao_vazio("Digite o titulo: ")
    solicitante = validar_texto_nao_vazio("Digite o solicitante: ")
    prioridade = validar_prioridade()

    while True:
        cep_digitado = validar_texto_nao_vazio("Digite o CEP: ")

        try:
            cep = formatar_cep(cep_digitado)
            break
        except ValueError as erro:
            print(f"Erro: {erro}")

    cidade = validar_texto_nao_vazio("Digite a cidade: ")
    status = validar_texto_nao_vazio("Digite o status: ")

    nova_demanda = {
        "id": identificador,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "cep": cep,
        "cidade": cidade,
        "status": status
    }

    demandas.append(nova_demanda)
    print("Demanda cadastrada com sucesso!")


def listar_demandas():
    """Apresenta todas as demandas cadastradas."""
    exibir_cabecalho("LISTA DE DEMANDAS")

    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return

    for demanda in demandas:
        print("-" * 40)

        for campo, valor in demanda.items():
            print(f"{campo.capitalize()}: {valor}")


def buscar_demanda():
    """Localiza uma demanda utilizando seu identificador."""
    exibir_cabecalho("BUSCAR DEMANDA")

    try:
        identificador = int(input("Digite o ID da demanda: "))
    except ValueError:
        print("Erro: digite um ID numerico.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            print("Demanda encontrada:")

            for campo, valor in demanda.items():
                print(f"{campo.capitalize()}: {valor}")

            return

    print("Demanda nao encontrada.")


def atualizar_status():
    """Atualiza o status de uma demanda cadastrada."""
    exibir_cabecalho("ATUALIZAR STATUS")

    try:
        identificador = int(input("Digite o ID da demanda: "))
    except ValueError:
        print("Erro: digite um ID numerico.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            novo_status = validar_texto_nao_vazio(
                "Digite o novo status: "
            )

            demanda["status"] = novo_status
            print("Status atualizado com sucesso!")
            return

    print("Demanda nao encontrada.")


def excluir_demanda():
    """Remove uma demanda pelo seu identificador."""
    exibir_cabecalho("EXCLUIR DEMANDA")

    try:
        identificador = int(input("Digite o ID da demanda: "))
    except ValueError:
        print("Erro: digite um ID numerico.")
        return

    for demanda in demandas:
        if demanda["id"] == identificador:
            demandas.remove(demanda)
            print("Demanda excluida com sucesso!")
            return

    print("Demanda nao encontrada.")


def menu():
    """Apresenta o menu e direciona as operacoes do gerenciador."""
    while True:
        limpar_tela()
        exibir_cabecalho("TECHFLOW CORE")

        print("1 - Cadastrar demanda")
        print("2 - Listar demandas")
        print("3 - Buscar demanda")
        print("4 - Atualizar status")
        print("5 - Excluir demanda")
        print("0 - Sair")

        opcao = input("\nEscolha uma opcao: ").strip()

        if opcao == "1":
            cadastrar_demanda()
        elif opcao == "2":
            listar_demandas()
        elif opcao == "3":
            buscar_demanda()
        elif opcao == "4":
            atualizar_status()
        elif opcao == "5":
            excluir_demanda()
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opcao invalida. Tente novamente.")

        input("\nPressione Enter para continuar...")


