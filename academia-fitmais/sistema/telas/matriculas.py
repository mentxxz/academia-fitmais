from sistema import entradas
from sistema.regras import matriculas


def menu():
    while True:
        print("\n--- GERENCIAR MATRÍCULAS ---")
        print("1 - Nova matrícula")
        print("2 - Listar matrículas")
        print("3 - Alterar plano")
        print("4 - Cancelar matrícula")
        print("0 - Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            aluno_id = entradas.ler_inteiro("ID do aluno: ")
            plano_id = entradas.ler_inteiro("ID do plano: ")
            print(matriculas.cadastrar(aluno_id, plano_id)[1])
        elif opcao == "2":
            if not matriculas.listar():
                print("Nenhuma matrícula cadastrada.")
            for item in matriculas.listar():
                print(item)
        elif opcao == "3":
            id_matricula = entradas.ler_inteiro("ID da matrícula: ")
            plano_id = entradas.ler_inteiro("Novo ID do plano: ")
            print(matriculas.alterar_plano(id_matricula, plano_id)[1])
        elif opcao == "4":
            print(matriculas.cancelar(entradas.ler_inteiro("ID da matrícula: "))[1])
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
