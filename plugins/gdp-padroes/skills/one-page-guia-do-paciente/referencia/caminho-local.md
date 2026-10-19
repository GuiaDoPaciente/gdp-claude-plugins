# O caminho sem chave do ProductOps

Vale só quando não há chave do ProductOps na sessão. A condução continua sendo a do
`rumbo-one-page`, etapa por etapa. Este arquivo troca duas pontas dela: a etapa
`contexto`, que aqui lê arquivos locais, e a etapa `publicar`, que aqui renderiza pelo
motor do Guia e publica num artifact do Claude. O resto do mapa não muda.

Os scripts estão em `${CLAUDE_PLUGIN_ROOT}/skills/one-page-guia-do-paciente/scripts/`.

## O que é de quem gera: `.gdp-one-page/config.json`

Na pasta de trabalho, nunca versionado. Guarda o que é desta geração, e não da casa:

```json
{
  "artifact_url": "https://claude.ai/code/artifact/<id>",
  "titulo": "One Page Guia do Paciente",
  "trilhas": ["one_page", "roadmap", "conselho"],
  "linear": { "<squad>": "<time do Linear>" },
  "rascunho": null,
  "conectores": { "dispensados": [] }
}
```

- `trilhas`: `one_page` e `roadmap` sempre; `conselho` só se quem gera publica um
  roadmap de conselho próprio, com contador próprio. Sem `conselho` na lista, renderize
  com `--sem-conselho`, e a página sai sem essa aba mesmo que a cadeia tenha uma versão
  dela.
- `linear`: que time do Linear alimenta cada squad (ver `contexto/linear.md`).
- `rascunho`: a versão em rascunho aberta, se houver (ver a etapa `contexto`).
- **Sem o arquivo**, procure o artifact por `action:"list"` pelo título e **pergunte
  sempre**: se achou, se é esse; se não achou, se já existe um artifact deste one page e
  qual a URL. Só trate como primeira versão quando a pessoa confirmar que não existe:
  publicar um artifact novo por engano quebra o link que já circula e zera a cadeia.
  Grave o config logo depois.

## Etapa `contexto`

1. **A versão anterior vem do artifact**, que é a fonte de verdade da cadeia de versões.
   **Com `rascunho` aberto no config, não extraia de novo**: o artifact já mostra o
   rascunho como versão atual, e extrair agora faria cada ajuste virar uma versão nova.
   Use o `.gdp-one-page/anterior-rascunho.json` guardado quando o rascunho começou.
   **Sem rascunho aberto**, leia `artifact_url` com `action:"read"` e extraia o bloco
   `<script type="application/json" id="gdp-envelopes">` para `.gdp-one-page/anterior.json`.
   **Nunca comece do zero porque o diretório local está vazio**: o diretório é cache.
2. **O movimento.** Com o Linear ligado, leia como `contexto/linear.md` manda e salve o
   resultado normalizado no formato do cabeçalho de `scripts/contexto.mjs`. Sem ele, o
   movimento vem da pessoa.
3. **Rode o briefing:** `node .../scripts/contexto.mjs --anterior --linear --triagem`. Leia
   o briefing, não os JSON. Delta, percentual, dias e diff saem do script, e você não os
   redecide. Escolher o que do Linear entra no roadmap é julgamento: projeto sem objetivo
   vai para a faixa "outros" ou fica de fora com motivo, e issue nunca vira item de
   roadmap.

## Etapa `publicar`

1. **Renderize:** `node .../scripts/render.mjs --one-page --roadmap [--conselho] --anterior
   --titulo`. Omitir `--roadmap` ou `--conselho` significa que aquela trilha não mudou: o
   one page aponta a mesma versão de novo. Passe `--conselho` só se a trilha estiver no
   config.
2. **Confira renderizado, não lido.** Uma captura headless do arquivo pega o que o HTML
   não mostra.
3. **Publique** com a ferramenta de artifact, passando `artifact_url` em `url`. Publicar
   sem `url` cria um artifact novo e quebra o link que já circulou. `label` no formato
   que o render sugere, favicon 🩺.

**Rascunho é uma versão nova no mesmo documento.** Regra do Juliano, de 11/09/2026.
Rascunho da semana é extrair o bloco do artifact para `anterior.json`, renderizar **com
`--anterior`** e publicar **na URL de sempre**. O seletor passa a oferecer a versão
anterior, intacta, e a nova, que é o rascunho que se discute.

Ao abrir o rascunho, copie o `anterior.json` para `.gdp-one-page/anterior-rascunho.json`
e grave no config `"rascunho": <versão>`. Todo ajuste renderiza de novo a partir dessa
cópia, para o contador não andar a cada ajuste, inclusive numa sessão nova. Quando a
pessoa disser que a versão está boa, volte `rascunho` para `null`: a próxima semana
extrai do artifact, e aí sim a versão aprovada é a anterior.

**Nunca renderize sem `--anterior` num documento que já tem versão publicada.** Sem ele
o script trata a publicação como primeira versão: a página volta a ter uma versão só, e
a v1 é recarimbada com a data de hoje. **E nunca publique o rascunho como artifact
separado**: rascunho em outra URL é um segundo documento que ninguém vai olhar de novo.

**Não há canal.** A publicação é o link do artifact, e quem o distribui é quem publica.
Pergunta continua exigindo destinatário nomeado.
