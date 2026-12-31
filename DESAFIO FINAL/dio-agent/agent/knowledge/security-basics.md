# Fundamentos de Cibersegurança e AppSec

Base de conhecimento do **DIO Agent** para apoiar análises de vulnerabilidades, avaliação de riscos e mentoria em segurança da informação e segurança de aplicações (AppSec).

> **Escopo:** todo conteúdo deste arquivo destina-se exclusivamente ao aprendizado defensivo e ao uso em ambientes próprios ou de laboratório.

---

## 1. Vulnerabilidade, Ameaça e Risco

Esses três conceitos são frequentemente confundidos, mas cumprem papéis distintos em uma análise:

| Conceito | Definição | Exemplo prático |
|----------|-----------|-----------------|
| **Vulnerabilidade** | Fraqueza em código, configuração, processo ou pessoa que pode ser explorada. | Consulta SQL montada por concatenação de strings (`CWE-89`). |
| **Ameaça** | Agente, evento ou ação capaz de explorar uma vulnerabilidade. | Um atacante enviando payloads SQL maliciosos pela tela de login. |
| **Risco** | Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto resultante. | Alta chance de bypass de autenticação com vazamento total do banco de usuários. |

Em termos conceituais:

`Risco = Probabilidade x Impacto`

---

## 2. Tríade CIA

A segurança da informação busca proteger três propriedades fundamentais:

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados acessem a informação (ex.: criptografia, controle de acesso, TLS).
- **Integridade:** garantir que os dados não sejam alterados de forma indevida ou não detectada (ex.: consultas parametrizadas, hashing, assinaturas digitais).
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando necessários (ex.: backups testados, redundância, proteção contra DoS, limites de taxa).

Em toda avaliação de impacto, pergunte: *qual pilar da tríade CIA é afetado se esta falha for explorada?*

---

## 3. Autenticação e Autorização

- **Autenticação (AuthN):** responde *"quem é você?"*. Exemplos: senha com hash forte (Argon2id/bcrypt), chave SSH, MFA/TOTP, certificados.
- **Autorização (AuthZ):** responde *"o que você pode fazer?"*. Exemplos: controle de acesso baseado em papel (RBAC), verificação de propriedade do recurso (evitar IDOR/BOLA).

> **Erro comum:** confiar que um usuário autenticado pode acessar qualquer recurso apenas alterando um ID na URL ou no corpo da requisição.

---

## 4. Princípio do Menor Privilégio

Todo usuário, serviço, processo ou chave de API deve receber **apenas as permissões mínimas necessárias** para cumprir sua função, pelo menor tempo possível.

Exemplos práticos:
- Aplicação web não deve conectar ao banco de dados usando o usuário `root` ou `admin`.
- Usuário comum no Linux não deve ter `sudo NOPASSWD: ALL`.
- Serviços web não devem rodar como `root` quando podem usar uma conta de serviço dedicada.

---

## 5. Defesa em Profundidade

Não dependa de um único controle de segurança. Combine camadas independentes para que, se uma falhar, outras ainda contenham o impacto:

1. **Perímetro / Rede:** firewall restritivo (ex.: UFW), segmentação, VPN/bastion para administração.
2. **Sistema operacional:** atualizações de segurança, desativar serviços desnecessários, SSH com chave.
3. **Aplicação:** validação de entrada, consultas parametrizadas, escaping de saída, rate limiting.
4. **Dados:** hash forte de senhas, criptografia em trânsito (TLS) e em repouso, backups offline.
5. **Monitoramento e resposta:** logs centralizados (sem dados sensíveis), alertas, plano de recuperação.

---

## 6. OWASP Top 10 (Referência 2021)

Lista amplamente adotada dos riscos mais críticos em aplicações web:

| Código | Categoria | Foco defensivo |
|--------|-----------|----------------|
| **A01:2021** | Broken Access Control | Validar autorização no servidor em toda requisição; negar por padrão. |
| **A02:2021** | Cryptographic Failures | Usar TLS, algoritmos modernos (Argon2id/bcrypt, AES-GCM) e evitar dados sensíveis expostos. |
| **A03:2021** | Injection | Usar consultas parametrizadas, APIs seguras e validação rigorosa de entradas. |
| **A04:2021** | Insecure Design | Aplicar modelagem de ameaças e controles de segurança desde o projeto. |
| **A05:2021** | Security Misconfiguration | Remover defaults, desativar modo debug, endurecer cabeçalhos e permissões. |
| **A06:2021** | Vulnerable and Outdated Components | Inventariar dependências, atualizar pacotes e acompanhar CVEs. |
| **A07:2021** | Identification and Authentication Failures | Adotar MFA, hash seguro de senhas, bloqueio/rate limit e sessões seguras. |
| **A08:2021** | Software and Data Integrity Failures | Verificar integridade de pacotes/pipelines CI/CD e evitar desserialização insegura. |
| **A09:2021** | Security Logging and Monitoring Failures | Registrar eventos críticos com contexto, sem vazar segredos, e monitorar anomalias. |
| **A10:2021** | Server-Side Request Forgery (SSRF) | Validar e restringir destinos de requisições feitas pelo servidor. |

Referência oficial: https://owasp.org/Top10/

---

## 7. Principais Vulnerabilidades Web

### 7.1 SQL Injection (`CWE-89` | `OWASP A03:2021`)

Ocorre quando dados fornecidos pelo usuário são concatenados diretamente em uma instrução SQL, permitindo alterar a lógica da consulta.

- **Vulnerável:**
  ```python
  query = f"SELECT id FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
  cursor.execute(query)
  ```
- **Seguro (consulta parametrizada):**
  ```python
  cursor.execute(
      "SELECT id, senha_hash FROM usuarios WHERE usuario = ?",
      (usuario,),
  )
  ```
- **Boas práticas adicionais:** usar ORM corretamente, aplicar menor privilégio no usuário do banco e nunca armazenar senhas em texto puro.

### 7.2 Cross-Site Scripting — XSS (`CWE-79` | `OWASP A03:2021`)

Ocorre quando entradas não confiáveis são inseridas no HTML/DOM sem encoding/escaping adequado, permitindo execução de scripts no navegador da vítima.

- **Tipos:** Refletido, Armazenado e baseado em DOM.
- **Mitigação:** escapar saída conforme o contexto (HTML, atributo, JS, URL), usar templates com auto-escape, evitar `innerHTML` com dados externos e configurar `Content-Security-Policy (CSP)`.

### 7.3 Cross-Site Request Forgery — CSRF (`CWE-352` | `OWASP A01:2021`)

Induz o navegador de um usuário autenticado a enviar uma requisição indesejada para uma aplicação em que ele já possui sessão ativa.

- **Mitigação:** tokens anti-CSRF sincronizados, cookies com `SameSite=Lax` ou `Strict`, `HttpOnly` e `Secure`, além de validar `Origin`/`Referer` em ações sensíveis.

### 7.4 Exposição de Dados Sensíveis (`CWE-200` / `CWE-312` | `OWASP A02:2021`)

Ocorre quando senhas, tokens, chaves de API, dados pessoais (PII) ou stack traces ficam expostos em código-fonte, logs, respostas HTTP, backups públicos ou armazenamento sem criptografia.

- **Mitigação:** usar variáveis de ambiente/cofre de segredos, aplicar TLS, mascarar dados em logs, retornar erros genéricos ao usuário e criptografar dados sensíveis em repouso.

---

## 8. Segurança de Servidores Linux

Ao revisar um servidor Linux (como Ubuntu Server) exposto à internet, avalie os pontos abaixo:

- **Superfície de ataque:** identifique quais portas e serviços estão realmente escutando (`ss -tulpn`) e desligue tudo que não for necessário.
- **Acesso remoto (SSH):**
  - Prefira autenticação por chave pública (Ed25519 ou RSA forte).
  - Desabilite login direto como `root` (`PermitRootLogin no`).
  - Desabilite autenticação por senha (`PasswordAuthentication no`) somente **depois** de validar o acesso por chave.
  - Restrinja origem de acesso sempre que possível.
- **Atualizações:** mantenha pacotes atualizados (`apt update && apt upgrade`) e avalie `unattended-upgrades` para patches de segurança.
- **Contas e permissões:** usuários individuais, `sudo` restrito ao necessário, permissões adequadas em arquivos sensíveis (ex.: `.env`, chaves privadas `chmod 600`).
- **Logs e detecção:** monitore `/var/log/auth.log` (ou `journalctl -u ssh`), configure `fail2ban` para mitigar força bruta e defina retenção de logs.

---

## 9. Hardening e Boas Práticas de Infraestrutura

- **Firewall com política padrão restritiva:** bloquear tráfego de entrada por padrão e liberar apenas portas estritamente necessárias (ex.: UFW: `default deny incoming`, permitir apenas `22/tcp` de IP confiável e `443/tcp` se houver serviço HTTPS).
- **TLS / HTTPS obrigatório:** usar certificados válidos (ex.: Let's Encrypt) e redirecionar HTTP para HTTPS.
- **Isolamento de serviços:** separar aplicação, banco de dados e proxy reverso; o banco de dados não deve ficar exposto diretamente à internet.
- **Backups seguindo a regra 3-2-1:** 3 cópias dos dados, em 2 mídias/locais diferentes, sendo 1 cópia fora do servidor principal (e **testar a restauração** periodicamente).
- **Inventário e documentação:** registrar finalidade do servidor, responsável, portas permitidas e procedimentos de recuperação.

---

## 10. Gestão e Classificação de Riscos

Uma classificação consistente evita decisões subjetivas e ajuda a priorizar correções.

### Matriz de Risco 3x3

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|-------------------------|-------|-------|------|
| **Alta** | Média | Alta | **Crítica** |
| **Média** | Baixa | Média | Alta |
| **Baixa** | Baixa | Baixa | Média |

### Critérios de avaliação

- **Impacto:**
  - *Alto:* comprometimento amplo de confidencialidade, integridade ou disponibilidade (ex.: acesso a dados de todos os usuários, execução remota de código, indisponibilidade prolongada).
  - *Médio:* comprometimento parcial, limitado a um usuário/módulo ou com necessidade de condições extras.
  - *Baixo:* exposição mínima de informações não críticas ou efeito cosmético/operacional leve.
- **Probabilidade:**
  - *Alta:* exploração simples, pública/remota, sem autenticação prévia ou com ferramentas comuns.
  - *Média:* requer pré-requisitos específicos, acesso autenticado de baixo privilégio ou interação do usuário.
  - *Baixa:* requer condições raras, acesso local privilegiado ou cadeia complexa de falhas.

### Priorização de resposta

- **Crítica:** tratar imediatamente (interromper exposição ou aplicar correção emergencial).
- **Alta:** corrigir com alta prioridade no ciclo atual.
- **Média:** planejar correção no próximo ciclo com mitigação compensatória se aplicável.
- **Baixa:** registrar e tratar conforme capacidade ou melhoria contínua.

---

## 11. Referências Confiáveis

- **OWASP Top 10:** https://owasp.org/Top10/
- **OWASP Cheat Sheet Series:** https://cheatsheetseries.owasp.org/
- **MITRE CWE (Common Weakness Enumeration):** https://cwe.mitre.org/
- **MITRE ATT&CK:** https://attack.mitre.org/
- **CIS Benchmarks (Linux/Ubuntu e nuvem):** https://www.cisecurity.org/cis-benchmarks
- **NIST Cybersecurity Framework:** https://www.nist.gov/cyberframework
- **Ubuntu Server Security Documentation:** https://ubuntu.com/server/docs/security-introduction
