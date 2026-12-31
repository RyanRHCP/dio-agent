"""Testes locais automatizados do laboratório de SQL Injection.

Executa cenários controlados exclusivamente em memória (SQLite `:memory:`),
sem acesso à rede ou a sistemas externos.
"""

from app import autenticar_vulneravel, criar_banco_memoria as criar_db_vuln
from app_secure import autenticar_seguro, criar_banco_memoria as criar_db_seg


def executar_testes() -> None:
    payload_sqli = "admin' --"
    senha_qualquer = "qualquer_coisa"

    print("=== TESTE 1: Versão Vulnerável (lab/app.py) ===")
    conn_vuln = criar_db_vuln()

    ok_legit, msg_legit = autenticar_vulneravel(conn_vuln, "admin", "S3nh@LabForte!")
    print(f"[Legítimo] sucesso={ok_legit} | {msg_legit}")

    ok_err, msg_err = autenticar_vulneravel(conn_vuln, "admin", senha_qualquer)
    print(f"[Senha incorreta] sucesso={ok_err} | {msg_err}")

    ok_sqli, msg_sqli = autenticar_vulneravel(conn_vuln, payload_sqli, senha_qualquer)
    print(f"[Payload SQLi] sucesso={ok_sqli} | {msg_sqli}")
    conn_vuln.close()

    print("\n=== TESTE 2: Versão Corrigida (lab/app_secure.py) ===")
    conn_seg = criar_db_seg()

    ok_legit_s, msg_legit_s = autenticar_seguro(conn_seg, "admin", "S3nh@LabForte!")
    print(f"[Legítimo] sucesso={ok_legit_s} | {msg_legit_s}")

    ok_err_s, msg_err_s = autenticar_seguro(conn_seg, "admin", senha_qualquer)
    print(f"[Senha incorreta] sucesso={ok_err_s} | {msg_err_s}")

    ok_sqli_s, msg_sqli_s = autenticar_seguro(conn_seg, payload_sqli, senha_qualquer)
    print(f"[Payload SQLi] sucesso={ok_sqli_s} | {msg_sqli_s}")
    conn_seg.close()

    assert ok_legit is True, "Login legítimo deveria funcionar na versão vulnerável."
    assert ok_err is False, "Senha incorreta deveria falhar na versão vulnerável."
    assert ok_sqli is True, "Payload SQLi deveria demonstrar bypass na versão vulnerável."

    assert ok_legit_s is True, "Login legítimo deveria funcionar na versão corrigida."
    assert ok_err_s is False, "Senha incorreta deveria falhar na versão corrigida."
    assert ok_sqli_s is False, "Payload SQLi deve ser bloqueado na versão corrigida."

    print("\n[OK] Todas as verificações do laboratório passaram conforme o esperado.")


if __name__ == "__main__":
    executar_testes()
