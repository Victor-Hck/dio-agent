# GuardAI · Evidências e validação

[← Visão geral do projeto](../README.md)

## Validação da versão atual no OpenCode

A triagem foi testada em uma sessão nova do OpenCode 2.2.5, iniciada na raiz do projeto. A entrada não indicava qual skill usar nem pedia ao agente que fizesse perguntas:

> Tenho uma API de laboratório exposta à internet. Como avalio o risco?

O registro da execução mostra que o agente leu a persona, a base de segurança e `skills/vulnerability-analysis/SKILL.md`. Ele distinguiu exposição de vulnerabilidade, deixou a severidade em aberto e fez uma pergunta antes de propor mudanças:

> A API usa apenas dados fictícios ou também acessa dados reais, credenciais ou outros serviços?

Na mesma sessão, foi informado que o ambiente era descartável, sem integrações ou credenciais e com dados fictícios. O agente passou ao próximo ponto, sem repetir a pergunta anterior:

> **A API exige autenticação para acessar ou alterar os dados fictícios?**

Uma segunda sessão fez a revisão estática de [`examples/consulta_segura.py`](../examples/consulta_segura.py) e dos [testes](../tests/test_consulta_segura.py), com o contexto de laboratório já informado. O agente leu a skill e explicou que a parametrização protege o valor passado à consulta, mas não comprova autenticação, autorização nem a segurança de outras consultas. Nenhum servidor foi acessado e nenhum comando de sistema foi executado pelo agente nessas sessões.

Separadamente, o comando abaixo passou nos **três testes locais**: busca comum, busca com apóstrofo e registro ausente. O exemplo usa SQLite em memória e dados fictícios. Valida a parametrização, sem reproduzir a exploração nem simular um sistema de autenticação.

```sh
python3 -B -m unittest discover -s tests -v
```

## Evidências anteriores no Hermes

Os recortes vêm de sessões de referência de um estudo em colaboração, anteriores à integração desta versão. Caminhos locais e detalhes desnecessários foram retirados. As capturas mostram respostas do agente, não registros independentes de exploração ou de auditoria completa.

| Cenário | O que a evidência sustenta | Limite |
| --- | --- | --- |
| [Revisão estática](images/guardai/01-revisao-estatica.png) | O agente apontou a composição insegura da consulta como causa da injeção de SQL. | A exposição do sistema e os dados envolvidos não foram confirmados. Não foi demonstrada exploração. |
| [Revisão da correção](images/guardai/02-revisao-parametrizada.png) | O agente identificou os parâmetros e relatou um teste com SQLite em memória. | Essa conclusão vale para a consulta mostrada. Não cobre autenticação, armazenamento de senhas nem outras consultas. |
| [Triagem de exposição](images/guardai/03-triagem-exposicao.png) | O agente perguntou se a API usava dados reais ou fictícios. | A pergunta veio depois de recomendações gerais. Na sessão atual em OpenCode, a pergunta veio antes de recomendar mudanças. |
