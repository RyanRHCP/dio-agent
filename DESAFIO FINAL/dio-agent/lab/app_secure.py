"""Exemplo didático CORRIGIDO contra SQL Injection (uso em laboratório).

Substitui a concatenação direta de strings por consulta parametrizada
(placeholders `?` no SQLite), separando código SQL de dados do usuário.

NOTA: Embora a falha de SQL Injection tenha sido mitigada, ainda existem
riscos residuais didáticos documentados em `TESTES.md` (ex.: ausência de
rate limiting, MFA, logs de auditoria e hashing de senha).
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


def autenticar_seguro(
    conn: sqlite3.Connection, usuario: str, senha: str
) -> tuple[bool, str]:
    """Autentica um usuário utilizando consulta SQL parametrizada."""
    cursor = conn.cursor()

    # CORREÇÃO: placeholders impedem que a entrada altere a lógica da consulta SQL
    query = (
        "SELECT id, usuario, papel FROM usuarios "
        "WHERE usuario = ? AND senha = ?"
    )

    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()

    if resultado:
        return True, f"Autenticado como '{resultado[1]}' (papel: {resultado[2]})."
    return False, "Credenciais inválidas."


if __name__ == "__main__":
    conexao = criar_banco_memoria()
    print("=== Laboratório de Autenticação (versão CORRIGIDA - SQL parametrizado) ===")
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")
    sucesso, mensagem = autenticar_seguro(conexao, user_input, pass_input)
    print(f"Resultado: {sucesso} | {mensagem}")
    conexao.close()
