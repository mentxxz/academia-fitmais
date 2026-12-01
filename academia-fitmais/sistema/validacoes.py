def validar_email(email):
    return "@" in email and "." in email.split("@")[-1]


def validar_telefone(telefone):
    numeros = "".join(caractere for caractere in telefone if caractere.isdigit())
    return len(numeros) in (10, 11)


def buscar_por_id(lista, identificador):
    for item in lista:
        if item["id"] == identificador:
            return item
    return None
