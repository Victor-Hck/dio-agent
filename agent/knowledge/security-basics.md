# Segurança: conceitos e critérios de risco

- **Ativo:** algo que merece proteção, como um serviço, uma conta ou um conjunto de dados.
- **Vulnerabilidade:** fraqueza em código, configuração ou processo. Um serviço aberto à internet está exposto; isso, por si só, não confirma uma vulnerabilidade.
- **Ameaça:** situação ou agente com potencial de causar dano. **Risco** combina a probabilidade de um cenário com seu impacto no ativo.
- **Confidencialidade:** acesso restrito a quem está autorizado. **Integridade:** proteção contra mudanças não autorizadas. **Disponibilidade:** o serviço e os dados podem ser usados quando necessário. **Autenticidade:** confiança na identidade ou na origem de uma ação.

## Critérios para a triagem

Avalie **impacto** como baixo, médio ou alto, justificando com o tipo de dado, os privilégios e o alcance do possível dano. Avalie **probabilidade** nas mesmas faixas, considerando exposição, pré-condições e controles confirmados. Se faltarem informações decisivas, registre o eixo como **indeterminado**; não presuma controles ausentes.

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Moderada |
| Médio | Baixa | Moderada | Alta |
| Alto | Moderada | Alta | Crítica |

A matriz é qualitativa: ajuda a comparar casos, mas não substitui CVSS nem os critérios de uma organização. Se um eixo estiver indeterminado, não feche a severidade. A confiança na análise depende da qualidade da evidência e é separada da severidade.

## Práticas defensivas

- **Banco de dados:** mantenha a instrução SQL fixa e passe dados por parâmetros. Validação de entrada complementa a parametrização, mas não a substitui.
- **Identidade:** aplique privilégio mínimo, proteja segredos e use uma biblioteca apropriada para armazenar e verificar hashes de senha. Não registre credenciais.
- **Infraestrutura:** restrinja serviços ao público necessário, aplique atualizações e monitore eventos de autenticação e mudanças de configuração.
- **Referências:** CWE descreve a classe de fraqueza; OWASP Top 10 organiza riscos em aplicações; ATT&CK descreve comportamentos adversários. Cite somente o que se aplica ao cenário e não trate uma técnica como prova de exploração.
