# Academia Fitmais — Sistema de Gerenciamento

## 1. Descrição
O Academia Fitmais é um sistema acadêmico desenvolvido em Python para apoiar o gerenciamento básico de uma academia. A aplicação funciona exclusivamente pelo terminal e utiliza `input()` e `print()`.

## 2. Objetivo
Organizar informações de alunos, planos, matrículas e pagamentos, aplicando conceitos de programação, modularização, funções, listas e regras de negócio.

## 3. Funcionalidades
- Cadastro, consulta, listagem, alteração e exclusão de alunos.
- Cadastro, consulta, listagem, alteração e exclusão de planos.
- Criação, consulta/listagem, alteração de plano e cancelamento de matrículas.
- Registro e listagem de pagamentos.
- Validação de e-mail, telefone, valores numéricos e identificadores.
- Impede e-mail duplicado, matrícula ativa duplicada para o mesmo aluno e exclusão de aluno/plano com matrícula ativa.

## 4. Tecnologias
- Python 3
- Git e GitHub

Não são utilizadas bibliotecas externas, banco de dados ou arquivos para persistência.

## 5. Como executar
1. Instale o Python 3.
2. Faça o download ou clone este repositório.
3. Abra o terminal na pasta raiz do projeto.
4. Execute:

```bash
python main.py
```

No Windows, também pode ser necessário usar `py main.py`.

## 6. Organização do projeto

```text
academia-fitmais/
├── main.py
├── README.md
├── .gitignore
├── docs/
│   ├── PROMPTS_IA.md
│   └── ROTEIRO_VIDEO.md
└── sistema/
    ├── dados.py
    ├── entradas.py
    ├── validacoes.py
    ├── menu_principal.py
    ├── regras/
    │   ├── alunos.py
    │   ├── planos.py
    │   ├── matriculas.py
    │   └── pagamentos.py
    └── telas/
        ├── alunos.py
        ├── planos.py
        ├── matriculas.py
        └── pagamentos.py
```

- `dados.py`: listas em memória e geração de IDs.
- `entradas.py`: leitura e validação básica de entradas.
- `validacoes.py`: funções reutilizáveis de validação e busca.
- `regras/`: regras de negócio e operações sobre os dados.
- `telas/`: menus e interação com o usuário.
- `menu_principal.py`: menu inicial.

## 7. Armazenamento
Os dados são mantidos em listas Python durante a execução. Conforme o enunciado, não há gravação em arquivos nem banco de dados. Ao fechar o programa, os dados cadastrados são perdidos.

## 8. Regras de negócio
- O e-mail deve possuir formato básico válido e não pode ser repetido.
- O telefone deve conter 10 ou 11 dígitos, considerando o DDD.
- O mesmo aluno não pode possuir duas matrículas ativas.
- Não é permitido excluir aluno ou plano vinculado a matrícula ativa.
- Somente matrícula ativa pode ter seu plano alterado.

## 9. GitHub e colaboração
O grupo deve utilizar repositório compartilhado, branches, commits e Pull Requests. Sugestão de fluxo:
1. Criar a branch `main` como versão principal.
2. Criar branches de tarefa, por exemplo `feature/cadastro-alunos`, `feature/planos` e `feature/matriculas`.
3. Cada integrante realiza commits pequenos e descritivos.
4. Abrir Pull Request para integrar a branch à `main`.
5. Revisar e testar antes de aprovar o Pull Request.

Exemplos de commits:
- `feat: implementa cadastro e consulta de alunos`
- `feat: adiciona gerenciamento de planos`
- `feat: implementa regras de matrícula`
- `docs: adiciona README e prompts utilizados`

## 10. Limitações
Este é um projeto didático. Não possui autenticação, integração com pagamentos reais, banco de dados ou persistência após o encerramento.
