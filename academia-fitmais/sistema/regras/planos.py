from sistema import dados
from sistema.validacoes import buscar_por_id


def cadastrar(nome, valor, duracao):
    if any(p["nome"].lower() == nome.lower() for p in dados.planos):
        return False, "Já existe um plano com esse nome."
    plano = {
        "id": dados.gerar_id("plano"),
        "nome": nome,
        "valor": valor,
        "duracao_dias": duracao,
        "ativo": True,
    }
    dados.planos.append(plano)
    return True, f"Plano cadastrado com ID {plano['id']}."


def listar():
    return dados.planos


def consultar(identificador):
    return buscar_por_id(dados.planos, identificador)


def alterar(identificador, nome, valor, duracao):
    plano = consultar(identificador)
    if not plano:
        return False, "Plano não encontrado."
    if any(p["id"] != identificador and p["nome"].lower() == nome.lower()
           for p in dados.planos):
        return False, "Já existe outro plano com esse nome."
    plano.update({"nome": nome, "valor": valor, "duracao_dias": duracao})
    return True, "Plano atualizado."


def excluir(identificador):
    plano = consultar(identificador)
    if not plano:
        return False, "Plano não encontrado."
    if any(m["plano_id"] == identificador and m["status"] == "Ativa"
           for m in dados.matriculas):
        return False, "Não é possível excluir plano com matrícula ativa."
    dados.planos.remove(plano)
    return True, "Plano excluído."
