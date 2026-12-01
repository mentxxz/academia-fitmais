from sistema.telas import alunos, planos, matriculas, pagamentos


def executar():
    while True:
        print("\n" + "=" * 46)
        print("              ACADEMIA FITMAIS")
        print("        Sistema de Gerenciamento")
        print("=" * 46)
        print("1 - Gerenciar alunos")
        print("2 - Gerenciar planos")
        print("3 - Gerenciar matrículas")
        print("4 - Gerenciar pagamentos")
        print("0 - Sair")
        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "1":
            alunos.menu()
        elif opcao == "2":
            planos.menu()
        elif opcao == "3":
            matriculas.menu()
        elif opcao == "4":
            pagamentos.menu()
        elif opcao == "0":
            print("Sistema encerrado. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")
