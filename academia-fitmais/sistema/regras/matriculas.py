from sistema import dados
from sistema.validacoes import buscar_por_id


def cadastrar(aluno_id, plano_id):
    aluno = buscar_por_id(dados.alunos, aluno_id)
    plano = buscar_por_id(dados.planos, plano_id)
    if not aluno:
        return False, "Aluno não encontrado."
    if not plano:
        return False, "Plano não encontrado."
    if not aluno["ativo"] or not plano["ativo"]:
        return False, "Aluno ou plano inativo."
    if any(m["aluno_id"] == aluno_id and m["status"] == "Ativa"
           for m in dados.matriculas):
        return False, "O aluno já possui uma matrícula ativa."

    matricula = {
        "id": dados.gerar_id("matricula"),
        "aluno_id": aluno_id,
        "plano_id": plano_id,
        "status": "Ativa",
    }
    dados.matriculas.append(matricula)
    return True, f"Matrícula criada com ID {matricula['id']}."


def listar():
    return dados.matriculas


def consultar(identificador):
    return buscar_por_id(dados.matriculas, identificador)


def alterar_plano(identificador, novo_plano_id):
    matricula = consultar(identificador)
    plano = buscar_por_id(dados.planos, novo_plano_id)
    if not matricula:
        return False, "Matrícula não encontrada."
    if not plano:
        return False, "Novo plano não encontrado."
    if matricula["status"] != "Ativa":
        return False, "Somente matrículas ativas podem ser alteradas."
    matricula["plano_id"] = novo_plano_id
    return True, "Plano da matrícula atualizado."


def cancelar(identificador):
    matricula = consultar(identificador)
    if not matricula:
        return False, "Matrícula não encontrada."
    if matricula["status"] == "Cancelada":
        return False, "Esta matrícula já está cancelada."
    matricula["status"] = "Cancelada"
    return True, "Matrícula cancelada."
