---
name: one-page-guia-do-paciente
description: >-
  Monta e publica o one page e o roadmap do Guia do Paciente num artifact de duas
  abas, com indicadores e ação e decisão, puxando o movimento do Linear. Use
  quando pedirem o one page do Guia do Paciente ou do GDP, o roadmap do produto,
  "o que mudou essa semana no Guia do Paciente", atualizar o roadmap com o que
  está no Linear, publicar os indicadores do produto, ou preparar o status de
  produto do GDP.
---

# one-page-guia-do-paciente

Binding. Método no `rumbo-core`. Leia antes `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`
e `${CLAUDE_PLUGIN_ROOT}/contexto/linear.md`, que traz o de-para e a regra de triagem.

Este binding é maior que o teto de trinta linhas da convenção, e o desvio é declarado:
ele substitui as duas pontas do fluxo, a origem dos dados e o destino da publicação,
não só identificadores.

## ENTRADAS

- **Linear**, pelo `linear-server`. Time `GUI`, workspace `guia-do-paciente`. Duas
  buscas: o que mudou desde a última publicação, e tudo aberto em Urgent e High sem
  filtro de data. Não busque o backlog inteiro.
- **A versão anterior**, do próprio artifact, que é a **fonte de verdade** da cadeia de
  versões. Ele mora em

      https://claude.ai/code/artifact/9384598f-b109-46d7-b7d3-ee0fe62890e2

  e a v1 das três trilhas foi publicada em 07/09/2026. Leia com `action:"read"` e extraia
  o bloco `<script type="application/json" id="gdp-envelopes">` para
  `.gdp-one-page/anterior.json`. Se a URL não responder, ache por `action:"list"`, pelo
  título `One Page Guia do Paciente`.

  **Nunca comece do zero porque o diretório local está vazio.** Os envelopes de toda
  versão publicada estão dentro do artifact, e o diretório é cache.
- **A triagem**, `.gdp-one-page/triagem.json`. Identificador que já está nele não volta a
  ser triado. **Este é o único arquivo do diretório que é versionado em git**, e a razão
  é que ele não se reconstrói: ele guarda o que ficou de fora do roadmap e por quê, e o
  que ficou de fora não aparece em envelope nenhum. Sem ele, as mesmas perguntas voltam
  na semana seguinte sobre os mesmos itens.

## SAÍDAS

- Um artifact, **uma URL, três abas**, nesta ordem: One page, Roadmap Conselho e
  Roadmap detalhado. Título `One Page Guia do Paciente`, favicon 🩺, `label` no formato
  `one page v<N> · roadmap v<M> · conselho v<K>`.
- **Três trilhas, três contadores.** Cada uma anda sozinha, e é isso que permite o
  Conselho andar por mês e o roadmap por semana sem um obrigar a publicação do outro.
  Cada versão de one page congela a cópia do roadmap e do conselho que projetou.
- Na republicação, recupere a URL com `action:"list"` e passe em `url`. Publicar sem
  `url` cria um artifact novo e quebra o link que já circulou.
- **Origem.** Quando `RUMBO_ONEPAGE_TOKEN_PRODUCTOPS` existir no ambiente, a casa tem
  origem no ProductOps (`RUMBO_ORIGEM=productops`): é lá que a estratégia do Guia é
  publicada e lida (binding `estrategia-guia-do-paciente`), e a cascata que o one page
  cita vem de lá. Lá a casa é `guiadopaciente` e o squad do produto é `tech` (era `guia` até 16/10/2026;
  os demais squads estão em `contexto/productops.md`). O one page segue no
  artifact por enquanto. Sem a chave, nada muda.

## DESVIOS

- **Passo 1 do método é local.** Não existe API de dossiê aqui. Depois de ler o Linear,
  salve o resultado normalizado no formato do cabeçalho de `scripts/contexto.mjs` e rode
  `node ${CLAUDE_PLUGIN_ROOT}/skills/one-page-guia-do-paciente/scripts/contexto.mjs`
  com `--anterior`, `--linear` e `--triagem`. Leia o briefing, não os JSON.
- **A triagem é sua, a aritmética é do script.** Escolher o que do Linear entra no
  roadmap é julgamento: projeto sem objetivo vai para a faixa "outros" ou fica de fora
  com motivo, e issue nunca vira item de roadmap. Delta, percentual, dias e o diff entre
  versões saem do script, e você não os redecide.
- **Passo 8 do método é renderizar e publicar.** `scripts/render.mjs` com `--one-page`,
  `--roadmap`, `--conselho` e `--anterior`. Omitir `--roadmap` ou `--conselho` significa
  que aquela trilha não mudou: o one page aponta a mesma versão de novo. Confira o HTML
  antes de publicar, e prefira conferir **renderizado**, não lido: uma captura headless
  do arquivo pega o que o HTML não mostra.
- **Rascunho é UMA VERSÃO NOVA no mesmo documento.** Regra do Juliano, registrada em
  11/09/2026 depois de duas tentativas erradas. Rascunho da semana significa: extrair o
  bloco `<script id="gdp-envelopes">` do artifact para `anterior.json`, renderizar
  **com `--anterior`**, e publicar **na URL de sempre**. O seletor de versão passa a
  oferecer v1 e v2, a v1 continua lá, imutável, e a v2 é o rascunho que se discute.

  **Nunca renderize sem `--anterior` num documento que já tem versão publicada.** Sem
  ele o script trata a publicação como primeira versão: a página volta a ter uma versão
  só, e a v1 é recarimbada com a data de hoje. Foi assim que a v1 de 07/09 apareceu
  datada de 11/09 e o conteúdo dela saiu do ar.

  **E nunca publique o rascunho como artifact separado.** Rascunho em outra URL não é
  rascunho do documento: é um segundo documento que ninguém vai olhar de novo, e o
  histórico de versões existe justamente para não precisar dele.

  Promover, aqui, é só o ato de dizer que a versão está boa. Ela já está publicada como
  versão desde o primeiro render, e o que muda depois da aprovação é o compartilhamento,
  não o arquivo.

- **Correção de versão publicada não anda o contador.** Pedido de ajuste numa versão que
  já está no ar, como trocar um título ou acrescentar uma linha, se resolve renderizando
  com o `anterior.json` de quando aquela versão foi publicada, para o carimbo de data
  dela não mudar. O contador anda quando o ciclo anda, não quando o texto é corrigido.
- **O corpo carrega o que foi pedido, e nada além.** Seção que você achou que ficaria
  boa é seção que alguém vai mandar tirar. Se falta contexto, pergunte; não invente
  narrativa para preencher a página.
- **Não há canal.** A publicação é o link do artifact, e quem o distribui é quem publica.
  Pergunta continua exigindo destinatário nomeado.
- **Registro interno, não linguagem de paciente.** O glossário de-para do `perfil.md`
  vale para o que o paciente lê. Aqui "Farmácia Popular", "PBM" e "PSP" são os nomes
  certos: precisão entre quem conduz o produto vence tradução de produto.
- **Contexto de saúde.** Número sobre preço, cobertura ou disponibilidade de medicamento
  carrega risco regulatório: fonte e ressalva não são formalidade. Nada pode soar como
  orientação de tratamento.
- **A unidade publicada é a do produto, não a da execução.** Curadoria se publica em
  **protocolo**; a contagem de medicamentos por trás dele é detalhe técnico e não sobe.
  Ela deriva a complexidade do protocolo, e escalá-la troca a conversa de acesso por uma
  conversa de esforço. Quando a régua interna estiver numa unidade e o artefato noutra,
  publique a do artefato e deixe a conversão de fora: converter entre as duas é produzir
  número, e você explica número, não produz.
- **Célula de roadmap.** Sem a palavra "concluído", uma iniciativa por célula, texto
  curto. Duas iniciativas numa célula só fazem parecer que a segunda é continuação da
  primeira, e foi assim que o Farmácia Popular ficou escondido dentro do geocoding.
- **O farol é julgamento de quem conduz o produto.** Você preenche a partir do que o
  documento já afirma, e diz que preencheu. Verde, laranja, vermelho e cinza têm quatro
  níveis fixos: no prazo, atenção, risco e parado.
- **Cor.** A lima não é cor de letra sobre fundo claro (2,02:1). Quem cuida disso é o
  tema; não escreva cor no HTML.

## DELEGAÇÃO

Carregue a skill `rumbo-one-page` e execute o fluxo dela com as ENTRADAS, SAÍDAS e
DESVIOS acima. Onde o método conflitar com este arquivo, **este arquivo vence**.

O passo 7, a régua executável, roda sem modificação: o formato do envelope é o mesmo, e
é isso que sustenta a delegação.

Se a skill não existir, **pare e diga**: falta o plugin `rumbo-core@rumbo`, e sem o
método não há fluxo para executar. Não improvise um one page sem ele.

Se o `linear-server` não estiver autorizado, **pare e diga** também. Ele precisa de um
`/mcp` numa sessão interativa. Escrever o documento sem o movimento produz um one page
que parece completo e não é.
