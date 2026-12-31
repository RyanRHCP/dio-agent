"""Exemplo didático VULNERÁVEL a SQL Injection (uso exclusivo em laboratório).

Este arquivo demonstra uma falha clássica de autenticação em que a consulta
SQL é montada por concatenação direta de strings com entrada do usuário.

AVISO: Nunca utilize este padrão em produção.
Veja a versão corrigida em `app_secure.py`.
"""

import sqlite3


def criar_banco_memoria() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com um usuário fictício de laboratório."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL,
            papel TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha, papel) VALUES (?, ?, ?)",
        ("admin", "S3nh@LabForte!", "administrador"),
    )
    conn.commit()
    return conn


def autenticar_vulneravel(
    conn: sqlite3.Connection, usuario: str, senha: str
) -> tuple[bool, str]:
    """Autentica um usuário utilizando concatenação insegura de SQL."""
    cursor = conn.cursor()

    # VULNERABILIDADE (CWE-89): entrada do usuário concatenada diretamente na query
    query = (
        "SELECT id, usuario, papel FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )

    cursor.execute(query)
    resultado = cursor.fetchone()

    if resultado:
        return True, f"Autenticado como '{resultado[1]}' (papel: {resultado[2]})."
    return False, "Credenciais inválidas."


if __name__ == "__main__":
    conexao = criar_banco_memoria()
    print("=== Laboratório de Autenticação (versão VULNERÁVEL) ===")
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")
    sucesso, mensagem = autenticar_vulneravel(conexao, user_input, pass_input)
    print(f"Resultado: {sucesso} | {mensagem}")
    conexao.close()
