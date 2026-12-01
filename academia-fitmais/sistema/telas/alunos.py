from sistema import entradas
from sistema.regras import alunos


def menu():
    while True:
        print("\n--- GERENCIAR ALUNOS ---")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Consultar aluno")
        print("4 - Alterar aluno")
        print("5 - Excluir aluno")
        print("0 - Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            nome = entradas.ler_texto("Nome: ")
            email = entradas.ler_texto("E-mail: ")
            telefone = entradas.ler_texto("Telefone com DDD: ")
            print(alunos.cadastrar(nome, email, telefone)[1])
        elif opcao == "2":
            listar()
        elif opcao == "3":
            item = alunos.consultar(entradas.ler_inteiro("ID do aluno: "))
            print(item if item else "Aluno não encontrado.")
        elif opcao == "4":
            id_aluno = entradas.ler_inteiro("ID do aluno: ")
            nome = entradas.ler_texto("Novo nome: ")
            email = entradas.ler_texto("Novo e-mail: ")
            telefone = entradas.ler_texto("Novo telefone: ")
            print(alunos.alterar(id_aluno, nome, email, telefone)[1])
        elif opcao == "5":
            print(alunos.excluir(entradas.ler_inteiro("ID do aluno: "))[1])
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def listar():
    if not alunos.listar():
        print("Nenhum aluno cadastrado.")
        return
    for aluno in alunos.listar():
        print(f"ID: {aluno['id']} | Nome: {aluno['nome']} | E-mail: {aluno['email']} | "
              f"Telefone: {aluno['telefone']} | Ativo: {aluno['ativo']}")
