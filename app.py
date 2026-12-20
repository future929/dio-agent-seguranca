"""
LABORATORIO EDUCATIVO DE SEGURANCA - VERSAO CORRIGIDA (Etapa 2)

Este arquivo demonstra, em ambiente 100% local e isolado, como corrigir
a vulnerabilidade de SQL Injection usando consulta parametrizada (?).

Banco de dados: SQLite em memoria (nada e gravado no disco ou na rede).
"""

import sqlite3


def criar_banco_em_memoria() -> sqlite3.Connection:
    """Cria um banco temporario em memoria com usuarios ficticios."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL,
            perfil TEXT NOT NULL
        )
        """
    )

    usuarios_ficticios = [
        ("admin", "senha_lab_123", "administrador"),
        ("maria", "maria_2026", "estudante"),
    ]
    cursor.executemany(
        "INSERT INTO usuarios (usuario, senha, perfil) VALUES (?, ?, ?)",
        usuarios_ficticios,
    )
    conexao.commit()
    return conexao


def login_seguro(conexao: sqlite3.Connection, usuario: str, senha: str):
    """Versao CORRIGIDA: usa consulta parametrizada (?) separando SQL e dados."""
    consulta = (
        "SELECT id, usuario, perfil FROM usuarios "
        "WHERE usuario = ? AND senha = ?"
    )

    print("\n[SQL parametrizado]")
    print(consulta)
    print(f"[Parametros separados] usuario={usuario!r}, senha='***'")

    cursor = conexao.cursor()
    try:
        cursor.execute(consulta, (usuario, senha))
        return cursor.fetchone()
    except sqlite3.Error as erro:
        print(f"\n[Erro no SQL]: {erro}")
        return None


def main() -> None:
    conexao = criar_banco_em_memoria()

    print("=== Laboratorio Local: Login Seguro (Etapa 2) ===")
    print("Contas ficticias deste lab: admin / senha_lab_123 | maria / maria_2026")
    print("Digite 'sair' no campo usuario para encerrar.\n")

    try:
        while True:
            usuario = input("Usuario: ")
            if usuario.strip().lower() == "sair":
                print("Encerrando laboratorio.")
                break

            senha = input("Senha: ")
            resultado = login_seguro(conexao, usuario, senha)

            if resultado:
                user_id, nome, perfil = resultado
                print(
                    f"\n>> LOGIN AUTORIZADO (id={user_id}, usuario={nome}, perfil={perfil})\n"
                )
            else:
                print("\n>> ACESSO NEGADO (usuario ou senha invalidos)\n")

            print("-" * 55)
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
