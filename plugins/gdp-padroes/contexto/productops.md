# O ProductOps do Guia do Paciente

Lido pelas skills de estratégia e de one page quando as tools do ProductOps estão na
sessão. Diz como a casa está no módulo, e guarda as réguas que o módulo não tem campo
para guardar. O método está no `rumbo-core`, em `modulos/productops/MODULO.md`; aqui só
o que é desta casa.

## Onde as coisas ficam

Casa `guiadopaciente`. Origem `RUMBO_ORIGEM=productops`. Ciclo vigente: Q4 2026.

| Squad | Slug | O que carrega |
|---|---|---|
| Tech | `tech` | O one page e o roadmap do produto, e as apostas de produto. Era `guia` até 16/10/2026; o slug mudou na tela. O one page v7 do artifact foi portado para cá como v1 em rascunho em 17/10/2026, sem a aba do Conselho e sem as seis ideias não priorizadas do estacionamento; o binding da skill ainda publica no artifact, e isso precisa de decisão |
| Curadoria | `curadoria` | A aposta de curadoria de alto custo |
| Marketing | `marketing` | O one page e o roadmap de marketing, e os dois OKRs da Juliana |
| Comercial | `comercial` | Ainda sem aposta nem one page |
| Jurídico | `juridico` | Os três OKRs da Natalia, do one page Legal e Financeiro |

Pessoas cadastradas em 16/10/2026: Juliano (três cadastros: Sopra, Guia e Membro), Vera,
Andrea, Bruno, Natalia, Juliana. Só o Arthur ainda não está lá. Dono e escalada só aceitam
quem existe em `pessoas_buscar`; quem não existe entra pelo nome no texto, e a
comunicação é manual.

## A régua do RICE

Decisão do Juliano, registrada em 16/10/2026. O módulo calcula o escore; estas
convenções dizem o que cada número significa, e sem elas as apostas não se comparam.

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
maior do ciclo; a unidade não foi declarada, e é por comparação entre as apostas.

**RICE mede valor por esforço, não prioridade estratégica.** Piloto de alcance pequeno e
esforço alto sai com RICE baixo, e isso é informação. A ordem estratégica é a
**relevância**, e é por ela que a listagem de apostas vem ordenada.

## A estratégia publicada

v2, revisão de conselho, publicada em 18/10/2026 na origem (`/empresas/guiadopaciente/artefatos/estrategia?v=2`). Conduzida como conversa com o Juliano em 17/10, no fluxo do rumbo-core 0.9.0. O que a v2 fixou como regra da casa:
- Onde jogar são quatro recortes com rótulo: Produto, Molécula (a substância em protocolo do SUS cuja farmacêutica navega sozinha, sem ter perdido a patente), Canal (o médico convida o paciente na prescrição) e Geografia (o Brasil estado a estado). Ferramentas e entregas não são onde jogar.
- Como ganhar: referência e confiança (o lugar neutro), velocidade de curadoria, e jornada em peças (página do produto, Iara e LME). "Valor, não margem" foi abandonado: regra de preço não é vantagem.
- Capacidades (cinco): vender à farma como fornecedor homologável (Comercial com Jurídico), prototipar (Tech), operar a mesa de curadoria (Curadoria com Tech), manter o paciente ativo no buscador (Tech com Marketing), fazer o Guia e a Andrea referência (Marketing). Medir o acesso e conhecer o custo saíram.
- Sem sistemas, sem renúncia fora da aspiração ("o fora só quando é essencial"), sem apostas nem OKRs no envelope: vivem no módulo.
- Premissas: a indústria não exige volume; o médico como canal; o patrocínio não corrói a confiança. Preço e ritmo de curadoria são perguntas, não premissas.
- Elo mais fraco não é julgado pelo Juliano: entra como proposta do condutor e a análise da IA o confronta. Insight só factual.
- Ninguém recebe mensagem ao publicar: comunicação da estratégia é manual.

## Como apostas e OKRs se ligam

Um objetivo aponta para uma aposta, no máximo. Como o objetivo de produto mede três
apostas, ele é pai, e cada aposta tem um objetivo filho com o KR que a mede: 29 bases
(Curadoria, Vera), Iara pronta para pilotar (Tech, Bruno), proposta com preço da página do
produto aceita (Tech, Andrea) e protótipo de LME comprado na planta (Tech, Andrea). O
buscador é medido pelo objetivo de marketing "Trazer pacientes ativos", da Juliana, porque
o KR de pacientes ativos é o indicador da aposta. Marca e os OKRs do Jurídico não medem
aposta, e isso é normal: são capacidades. Desenho de 16/10/2026.

## Vocabulário da conversa

- **"Impacto crítico", "impacto médio", "impacto baixo"** sobre uma aposta é a
  relevância, não o impacto do RICE. O impacto do RICE vem como "impacto 3 de 5".
- **Quadrante** segue a definição oficial do módulo, a que o avaliador usa. A regra
  de ouro entre expansão de mercado e aposta de risco: a casa já tem a expertise de
  produto e de mercado para entregar com previsibilidade? Sim às duas é expansão; não a
  qualquer uma é risco.
- **"Aposta adjacente"** é algo que não entra como aposta. Farmácia Popular ficou de
  fora assim em 16/10/2026.
- **Aposta sem marcos** é escolha legítima quando o roadmap aparece sob demanda, como
  o buscador. O módulo não apaga marco pelo MCP: o que já foi criado sai pela tela.

## O que o módulo não faz pelo MCP

Confirmado na prática em 16/10/2026. Quando algo daqui mudar, apague a linha.

- Marco e resultado esperado viraram legado em 18/10/2026: a execução da aposta passa a vir
  do one page do squad (`one_page_contexto`). As tools de atualizar e remover existem, mas
  só se usam a pedido explícito. Os cinco marcos do buscador e o resultado estreito dele
  perderam urgência por isso.
- OKR: aposta ligada, objetivo pai, dono, squad, escopo, ano e trimestre passaram a
  gravar pela tela e por `okr_atualizar` na revisão productops-00183. Aposta ou pai vazio
  desfaz a ligação; trocar dono ou escopo exige admin; pai não precisa ser OKR de empresa.
  OKR em escopo empresa continua fora do dossiê do squad.
- Não aceita KR numérico sem meta. KR "a definir" fica fora até ter número.
- Não ativa aposta: ela nasce como rascunho, e o ciclo de vida muda na tela.
- `aposta_avaliar_ia` devolve o veredito e não grava. O botão da tela grava.
- Em 18/10/2026 o servidor expõe 35 tools: entraram `sinais_listar`, `sinais_leitura` e
  `sinais_ler_de_novo` (riscos por camada, com leitura executiva da IA) e
  `one_page_desenho_ver` e `one_page_desenho_definir` (o desenho do one page por tipo de
  time, rumbo-core 0.11.0). Antes de qualquer one page, conferir o desenho do squad: em
  produção nenhum squad tem tipo ainda, e squad sem desenho reprova as alças novas.
  Em 18/10 os três one pages (tech, marketing, jurídico) foram regravados como rascunho v1
  no contrato 0.11.0, com desenho por time: tech = preset produto mais uma aba
  "Estacionamento" (outras_frentes); marketing e jurídico = presets. O roadmap de marketing
  v1 em rascunho ficou órfão. As tools novas podem ser chamadas por HTTP com a chave da
  origem (POST /api/mcp, JSON-RPC tools/call) quando o catálogo da sessão estiver velho.
- Em 17/10/2026 o servidor expunha 30 tools. `estrategia_avaliar` saiu; no lugar entraram
  `estrategia_analisar` (parecer gravado por versão, com até 4 sugestões de ação e decisão),
  `estrategia_analise` (lê o parecer) e `estrategia_acao_decidir` (adiciona ou ignora cada
  sugestão, com a resposta da liderança). Link público do artefato: `link_publico_ver`,
  `link_publico_definir`, `link_publico_emails`, `link_publico_fechar`. O corte do JSON da
  avaliação por IA foi corrigido no mesmo dia. Sessão aberta antes de um deploy enxerga o
  catálogo velho até reconectar com `/mcp`.
- O avaliador de apostas passou a ler a estratégia publicada em 18/10/2026 (commit 1192366 do
  ProductOps). Vereditos anteriores a essa data saíram sem onde jogar nem como ganhar.
- Resumo de status tem teto de 280 caracteres.
