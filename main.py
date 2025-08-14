import json


ARQUIVO_CADASTRO = "cadastro.json"


def exibir_menu():
    print("\n========== MENU CADASTRO ==========")
    print("1. Cadastrar novo usuário")
    print("2. Ver cadastros")
    print("3. Sair")
    print("====================================")


def salvar_cadastros(cadastros):
    with open(ARQUIVO_CADASTRO, "w") encoding="utf-8") as arquivo:
        json.dump(cadastros, arquivo, indent=4, ensure_ascii=False)


def carregar_cadastros():
    try:
        with open(ARQUIVO_CADASTRO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def carregar_pessoa(cadastros):
    nome = input("Nome: ")
    idade = input("Idade: ")
    turma = input("Turma: ")
    curso = input("Curso: ")

    cadastros.append({"nome": nome, "idade": idade, "turma": turma, "curso": curso})
    salvar_cadastros(cadastros)
    print("cadastro realizado com sucesso!")


def ver_cadastros(cadastros):
    if not cadastros:
        print("Nenhum cadastro encontrado.")
    else:
        print("\n===== LISTA DE CADASTROS =====")
        for i, pessoa in enumerate(cadastros, start=1):
            print(f"{i}. Nome: {pessoa['nome']}, Idade: {pessoa['idade']}, Turma: {pessoa['turma']}, Curso: {pessoa['curso']}")
        print("====================================")

