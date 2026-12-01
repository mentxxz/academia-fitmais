from sistema import entradas
from sistema.regras import planos


def menu():
    while True:
        print("\n--- GERENCIAR PLANOS ---")
        print("1 - Cadastrar plano")
        print("2 - Listar planos")
        print("3 - Consultar plano")
        print("4 - Alterar plano")
        print("5 - Excluir plano")
        print("0 - Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            nome = entradas.ler_texto("Nome do plano: ")
            valor = entradas.ler_float("Valor mensal (R$): ")
            duracao = entradas.ler_inteiro("Duração em dias: ")
            print(planos.cadastrar(nome, valor, duracao)[1])
        elif opcao == "2":
            listar()
        elif opcao == "3":
            item = planos.consultar(entradas.ler_inteiro("ID do plano: "))
            print(item if item else "Plano não encontrado.")
        elif opcao == "4":
            id_plano = entradas.ler_inteiro("ID do plano: ")
            nome = entradas.ler_texto("Novo nome: ")
            valor = entradas.ler_float("Novo valor: ")
            duracao = entradas.ler_inteiro("Nova duração em dias: ")
            print(planos.alterar(id_plano, nome, valor, duracao)[1])
        elif opcao == "5":
            print(planos.excluir(entradas.ler_inteiro("ID do plano: "))[1])
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def listar():
    if not planos.listar():
        print("Nenhum plano cadastrado.")
        return
    for plano in planos.listar():
        print(f"ID: {plano['id']} | {plano['nome']} | R$ {plano['valor']:.2f} | "
              f"{plano['duracao_dias']} dias")
