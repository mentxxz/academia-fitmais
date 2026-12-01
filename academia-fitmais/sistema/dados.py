# Dados mantidos apenas em memória. Ao encerrar o programa, são perdidos.
alunos = []
planos = []
matriculas = []
pagamentos = []

proximo_id = {
    "aluno": 1,
    "plano": 1,
    "matricula": 1,
    "pagamento": 1,
}


def gerar_id(tipo):
    identificador = proximo_id[tipo]
    proximo_id[tipo] += 1
    return identificador
