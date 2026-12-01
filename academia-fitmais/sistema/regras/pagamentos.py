from sistema import dados
from sistema.validacoes import buscar_por_id


def registrar(aluno_id, valor):
    if not buscar_por_id(dados.alunos, aluno_id):
        return False, "Aluno não encontrado."
    pagamento = {
        "id": dados.gerar_id("pagamento"),
        "aluno_id": aluno_id,
        "valor": valor,
        "status": "Pago",
    }
    dados.pagamentos.append(pagamento)
    return True, f"Pagamento registrado com ID {pagamento['id']}."


def listar():
    return dados.pagamentos


def consultar(identificador):
    return buscar_por_id(dados.pagamentos, identificador)
