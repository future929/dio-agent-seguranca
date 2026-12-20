# Boas práticas de segurança e SQL Injection

Contexto básico de programação segura para o agente orientar estudantes da DIO em laboratórios locais e projetos de estudo.

## O que é SQL Injection

SQL Injection é uma falha de segurança que acontece quando um programa monta comandos SQL colando diretamente o texto digitado pelo usuário. Com isso, caracteres especiais (como `'` e `--`) conseguem alterar o sentido do comando enviado ao banco de dados.

Exemplo vulnerável em Python com SQLite:

```python
consulta = (
    f"SELECT id, usuario, perfil FROM usuarios "
    f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
)
cursor.execute(consulta)
```

Se alguém digita `admin' --` no campo `usuario`, as aspas fecham o texto antes da hora e o `--` faz o banco ignorar o restante da linha, incluindo a verificação de senha.

## Como prevenir: consulta parametrizada

A principal defesa contra SQL Injection é usar **consulta parametrizada** (também chamada de *prepared statement*): o comando SQL vai como um molde fixo, e os dados do usuário vão separados.

Exemplo seguro em Python com SQLite (usando `?`):

```python
consulta = (
    "SELECT id, usuario, perfil FROM usuarios "
    "WHERE usuario = ? AND senha = ?"
)
cursor.execute(consulta, (usuario, senha))
```

Com isso, o banco trata `admin' --` apenas como um texto comum de nome de usuário, sem permitir que ele altere a regra da consulta.

> Observação: o marcador varia conforme a biblioteca/banco (no SQLite em Python usa-se `?`). Em caso de dúvida sobre outra tecnologia, consulte a documentação oficial usando a skill `web-search`.

## Boas práticas complementares

- **Proteja logs:** não imprima senhas, tokens ou dados sensíveis em texto puro.
- **Armazene senhas com segurança:** em laboratórios didáticos simples podem existir contas fictícias em texto puro, mas em sistemas reais senhas devem ser gravadas apenas como **hash** seguro.
- **Valide e teste três cenários:** após corrigir uma consulta de login em laboratório local, teste uma entrada inválida, uma entrada válida e uma entrada de teste educativa (como `admin' --`).

## Uso ético e responsável

Testes de SQL Injection devem ser feitos **exclusivamente em ambiente local e de laboratório** ou em sistemas próprios com autorização explícita. Nunca oriente nem execute testes contra sites, APIs ou bancos de terceiros.

## O que isso significa para o agente

Quando o estudante trouxer dúvidas sobre segurança ou vulnerabilidades em código de estudo:

- Use a skill `security-review`.
- Explique sempre o **porquê** do risco antes da correção, em português simples.
- Reforce a ética e o aprendizado defensivo.
