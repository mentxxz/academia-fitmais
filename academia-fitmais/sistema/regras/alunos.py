from sistema import dados
from sistema.validacoes import validar_email, validar_telefone, buscar_por_id


def cadastrar(nome, email, telefone):
    if not validar_email(email):
        return False, "E-mail inválido."
    if not validar_telefone(telefone):
        return False, "Telefone inválido. Informe DDD e número."
    if any(aluno["email"].lower() == email.lower() for aluno in dados.alunos):
        return False, "Já existe um aluno cadastrado com esse e-mail."

    aluno = {
        "id": dados.gerar_id("aluno"),
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "ativo": True,
    }
    dados.alunos.append(aluno)
    return True, f"Aluno cadastrado com ID {aluno['id']}."


def listar():
    return dados.alunos


def consultar(identificador):
    return buscar_por_id(dados.alunos, identificador)


def alterar(identificador, nome, email, telefone):
    aluno = consultar(identificador)
    if not aluno:
        return False, "Aluno não encontrado."
    if not validar_email(email):
        return False, "E-mail inválido."
    if not validar_telefone(telefone):
        return False, "Telefone inválido."
    if any(a["id"] != identificador and a["email"].lower() == email.lower()
           for a in dados.alunos):
        return False, "Este e-mail já pertence a outro aluno."

    aluno.update({"nome": nome, "email": email, "telefone": telefone})
    return True, "Dados do aluno atualizados."


def excluir(identificador):
    aluno = consultar(identificador)
    if not aluno:
        return False, "Aluno não encontrado."
    if any(m["aluno_id"] == identificador and m["status"] == "Ativa"
           for m in dados.matriculas):
        return False, "Não é possível excluir aluno com matrícula ativa."
    dados.alunos.remove(aluno)
    return True, "Aluno excluído."
