from sistema import entradas
from sistema.regras import pagamentos


def menu():
    while True:
        print("\n--- PAGAMENTOS ---")
        print("1 - Registrar pagamento")
        print("2 - Listar pagamentos")
        print("0 - Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            aluno_id = entradas.ler_inteiro("ID do aluno: ")
            valor = entradas.ler_float("Valor pago (R$): ")
            print(pagamentos.registrar(aluno_id, valor)[1])
        elif opcao == "2":
            if not pagamentos.listar():
                print("Nenhum pagamento registrado.")
            for item in pagamentos.listar():
                print(item)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
