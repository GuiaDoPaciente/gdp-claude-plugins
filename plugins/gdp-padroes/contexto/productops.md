# O ProductOps do Guia do Paciente

Lido pelas skills de one page, estratégia, apostas, OKRs, captura e consolidação. Diz como a casa liga o
ProductOps e guarda as réguas que o módulo não tem campo para guardar. O método está no
`rumbo-core` (módulo `productops`); aqui só o que é desta casa.

**O que não está aqui, de propósito.** Squads, pessoas, a estratégia publicada, as
apostas e os OKRs de hoje: o ProductOps é a fonte, e cada um se lê de lá na hora
(`squads_listar`, `pessoas_buscar`, `estrategia_contexto`, `apostas_listar`,
`okrs_listar`). Cópia aqui envelhece na semana seguinte. O porquê das decisões mora no
cérebro, que também é do ProductOps e se lê pelas tools `cerebro_*` (ver `cerebro.md`).

## Como ligar

Casa `guiadopaciente`, sem hífens: é o `time` do envelope da estratégia e o slug da
empresa no ProductOps. Base `https://app.rumbo.builders`.

Três variáveis no ambiente de quem gera, nunca num arquivo versionado:

```bash
export RUMBO_ORIGEM=productops
export RUMBO_ONEPAGE_API_PRODUCTOPS="https://app.rumbo.builders"
export RUMBO_ONEPAGE_TOKEN_PRODUCTOPS="po_..."
```

A chave se cria no ProductOps, em Configuração > Chaves de API
(`/empresas/guiadopaciente/chaves-api`). Escopos: `artefatos` para one page e
estratégia, `apostas`, `okrs` e `insights` para o resto, mais `cerebro` para ler o
cérebro e registrar episódios. Chave sem um escopo não trava o
fluxo: aquela parte cai para o texto pronto para colar na tela, como o módulo descreve.

O plugin já declara o servidor MCP `productops` com essa chave. Com ela no ambiente, as
tools aparecem na sessão e o módulo liga sozinho. **A empresa é a da chave**: se
`ciclo_ativo` não devolver `guiadopaciente`, pare e diga que a chave é de outra casa.

## Os dois degraus

| | Sem a chave | Com a chave |
|---|---|---|
| One page | Artifact do Claude, pelo motor do Guia | ProductOps, no squad escolhido |
| Estratégia | Página local do método | ProductOps, `/empresas/guiadopaciente/artefatos/estrategia` |
| Apostas e OKRs | Rascunhos em `.rumbo/` | O módulo relacional |
| URL que circula | A do artifact | O link público, `<base>/p/<token>` |

**O link público é a URL que sai daqui.** Ele vale por artefato, não por versão: mostra
sempre a última publicada, e o mesmo endereço segue valendo nas semanas seguintes.
Criar, trocar o modo (aberto ou restrito por e-mail) e fechar exigem admin e confirmação
explícita, a cada vez. O endereço de preview (`/empresas/...?v=N`) pede login e não é
para circular.

## A régua do RICE

Decisão do Juliano, de 16/10/2026. O servidor calcula o escore; estas convenções dizem o
que cada número significa, e sem elas as apostas não se comparam.

**Alcance é faixa de 1 a 5 sobre a base de alto custo**, não sobre toda a base de
pacientes. A cascata renuncia à base grande, e medir alcance contra ela invertia a
ordem: uma aposta de toda a base valia dez vezes uma aposta de recorte, e nenhum
impacto compensava.

| Faixa | O que significa |
|---|---|
| 5 | Toda a base de alto custo |
| 4 | Mais da metade |
| 3 | Entre um quinto e a metade |
| 2 | Um recorte: uma patologia, uma molécula, um piloto |
| 1 | Um nicho dentro do recorte |

Impacto de 1 a 5 e confiança de 0 a 100 são os do módulo. Esforço vai de 1 a 5, e 5 é o
maior do ciclo; a unidade é por comparação entre as apostas.

**RICE mede valor por esforço, não prioridade estratégica.** Piloto de alcance pequeno e
esforço alto sai com RICE baixo, e isso é informação. A ordem estratégica é a
**relevância**, e é por ela que a listagem de apostas vem ordenada.

## Como apostas e OKRs se ligam

Um objetivo aponta para uma aposta, no máximo. Objetivo que mede várias apostas vira
**pai**, e cada aposta ganha um objetivo filho com o KR que a mede. Objetivo de outra
área pode medir uma aposta quando o KR dele é o indicador dela. OKR que não mede aposta
é normal: é capacidade.

## Vocabulário da conversa

- **"Impacto crítico", "impacto médio", "impacto baixo"** sobre uma aposta é a
  relevância, não o impacto do RICE. O impacto do RICE vem como "impacto 3 de 5".
- **Quadrante** segue a definição do módulo. Entre expansão de mercado e aposta de
  risco, a pergunta é se a casa já tem a expertise de produto e de mercado para
  entregar com previsibilidade: sim às duas é expansão, não a qualquer uma é risco.
- **"Aposta adjacente"** é algo que não entra como aposta.
- **Aposta sem marcos** é escolha legítima quando o roadmap aparece sob demanda. A
  execução da aposta vem do one page do squad.
