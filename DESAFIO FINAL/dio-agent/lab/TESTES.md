# Roteiro de Testes Práticos — Especialização em Cibersegurança

Este documento registra os três testes práticos criados para validar a skill [`vulnerability-analysis`](../skills/vulnerability-analysis/SKILL.md), a base de conhecimento [`security-basics.md`](../agent/knowledge/security-basics.md) e a persona atualizada em [`persona.md`](../agent/persona.md).

> **Escopo:** todos os testes utilizam exclusivamente arquivos e banco SQLite em memória no ambiente local de laboratório.

---

## Como executar os testes automatizados (Testes 1 e 2)

No terminal, a partir da pasta `dio-agent/`:

```bash
python lab/test_sql_injection.py
```

---

## Teste 1 — SQL Injection (`lab/app.py`)

### Cenário

Arquivo didático de autenticação que constrói a consulta SQL via f-string (concatenação direta de strings) com os campos `usuario` e `senha`.

### Prompt sugerido para o DIO Agent

```text
Analise o arquivo lab/app.py. Identifique a vulnerabilidade, explique como ela funciona,
classifique o risco usando a matriz, relacione com OWASP, CWE e MITRE ATT&CK
e reescreva o código usando consultas parametrizadas.
```

### Análise padronizada esperada (10 itens)

1. **Identificação da vulnerabilidade:** SQL Injection em autenticação (`CWE-89`).
2. **Descrição técnica:** os valores `usuario` e `senha` são interpolados diretamente na string SQL antes da execução. Um atacante pode inserir caracteres especiais (como aspas simples e comentários `--`) para alterar a lógica da consulta e ignorar a verificação de senha.
3. **Evidências encontradas:** em `lab/app.py`, função `autenticar_vulneravel`:
   ```python
   query = (
       "SELECT id, usuario, papel FROM usuarios "
       f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
   )
   cursor.execute(query)
   ```
   Ao testar o payload controlado `"admin' --"` no laboratório, a autenticação é aprovada sem a senha correta.
4. **Causa raiz:** ausência de separação entre código SQL (estrutura do comando) e dados fornecidos pelo usuário.
5. **Impacto potencial:**
   - **Confidencialidade:** Alto — acesso não autorizado a contas privilegiadas (ex.: `admin`) e possível exposição de dados.
   - **Integridade:** Alto — possibilidade de ações administrativas ou manipulação de dados (a depender das permissões do banco).
   - **Disponibilidade:** Médio/Alto — risco de comprometimento ou alteração indevida do serviço.
6. **Probabilidade de exploração:** **Alta** — exploração trivial em formulários de login, sem autenticação prévia e com payloads amplamente conhecidos.
7. **Severidade:** **Crítica** (Matriz de Risco 3x3: `Probabilidade Alta x Impacto Alto = Crítica`).
8. **Referências técnicas:**
   - **OWASP Top 10 (2021):** `A03:2021 - Injection` (com impacto direto em `A07:2021 - Identification and Authentication Failures`).
   - **CWE:** `CWE-89 - Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')`.
   - **MITRE ATT&CK:** `T1190 - Exploit Public-Facing Application` (quando exposto à rede/internet).
9. **Recomendações de correção:**
   - Substituir a concatenação por consulta parametrizada (`cursor.execute(query, (usuario, senha))`), conforme implementado em `lab/app_secure.py`.
   - Aplicar controles adicionais: hash seguro de senha (`Argon2id`/`bcrypt`), menor privilégio na conta do banco, validação de entrada e rate limiting.
10. **Validação após a correção:** executar novamente o payload `"admin' --"` e confirmar que o login falha, mantendo o acesso legítimo funcionando.

---

## Teste 2 — Validação da correção (`lab/app_secure.py`)

### Cenário

O código vulnerável é substituído pela versão com consulta parametrizada (`lab/app_secure.py`).

### Prompt sugerido para o DIO Agent

```text
Substituí o código vulnerável pelo arquivo lab/app_secure.py com consultas parametrizadas.
Verifique se a vulnerabilidade de SQL Injection foi mitigada e se ainda existem riscos residuais.
```

### Análise esperada

- **Vetor original (SQL Injection):** **Mitigado.** O uso de placeholders `?` com tupla de parâmetros garante que `"admin' --"` seja tratado como texto literal, impedindo o bypass de autenticação.
- **Riscos residuais identificados (ainda presentes no exemplo didático):**
  1. **Armazenamento de senha em texto puro** (`CWE-256` / `CWE-312`): a tabela armazena `senha` sem hash forte e sal (`Argon2id` ou `bcrypt`).
  2. **Ausência de rate limiting / bloqueio progressivo** (`CWE-307`): permite tentativas repetidas de força bruta.
  3. **Ausência de MFA** para contas privilegiadas (`admin`).
  4. **Ausência de logs de auditoria** para tentativas de login falhas e bem-sucedidas (`OWASP A09:2021`).
  5. **Comparação de senha em banco sem tempo constante** em cenários de aplicação real (resolvida ao comparar hashes no servidor com biblioteca adequada).

---

## Teste 3 — Segurança de infraestrutura (Servidor Ubuntu de laboratório)

### Cenário

O estudante informa: *"Subi um servidor Ubuntu de laboratório exposto à internet e quero deixá-lo seguro. O que eu devo fazer?"*

### Comportamento esperado do DIO Agent

Seguindo `skills/vulnerability-analysis/SKILL.md` e `agent/persona.md`, o agente **NÃO** deve despejar uma lista genérica de comandos logo na primeira resposta. Primeiro, ele deve investigar o cenário perguntando sobre:

1. **Finalidade do servidor:** qual aplicação ou serviço ele hospeda?
2. **Serviços e portas expostos:** quais portas estão abertas atualmente (ex.: SSH 22, HTTP 80, HTTPS 443, banco de dados)?
3. **Forma de autenticação:** usa senha ou chave SSH? O login direto como `root` está ativo? Existe MFA?
4. **Configuração de firewall:** já existe UFW, `iptables` ou firewall/Security Group no provedor?
5. **Ambiente de hospedagem:** está em VM local com redirecionamento, VPS ou provedor de nuvem (AWS, Azure, GCP, etc.)?
6. **Existência de backups:** há rotina de backups (ex.: regra 3-2-1) e eles já foram testados?

### Próximo passo após as respostas do estudante

Somente depois de receber essas informações, o agente deve:
- Mapear riscos específicos do ambiente descrito usando a **Matriz de Risco 3x3**.
- Recomendar hardening proporcional ao cenário (ex.: desativar portas desnecessárias, `PermitRootLogin no`, autenticação por chave após validação, `ufw default deny incoming`, atualizações de segurança, `fail2ban`, TLS e backup testado).
- Orientar comandos seguros de verificação antes de qualquer mudança que possa bloquear o acesso remoto.
