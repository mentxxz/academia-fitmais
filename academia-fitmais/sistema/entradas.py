def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Este campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo=1):
    while True:
        try:
            valor = int(input(mensagem))
            if valor >= minimo:
                return valor
            print(f"Digite um número igual ou maior que {minimo}.")
        except ValueError:
            print("Digite um número inteiro válido.")


def ler_float(mensagem, minimo=0):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor >= minimo:
                return valor
            print(f"Digite um valor igual ou maior que {minimo}.")
        except ValueError:
            print("Digite um valor numérico válido.")


def confirmar(mensagem):
    return input(f"{mensagem} (s/n): ").strip().lower() == "s"
