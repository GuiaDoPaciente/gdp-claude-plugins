# Plugins do Guia do Paciente

Marketplace de plugins do Claude Code para o Guia do Paciente. Repositório
privado da organização: **o que é específico daqui mora aqui, e só aqui.**

## O que tem

**`gdp-padroes`** — o sistema visual da marca, a gramática de layout do template
institucional, o de-para do Linear, e três skills derivadas: deck, release notes e
one page.

A skill de deck gera o `.pptx` no KV do brand book de abril/2026 e do site:
mosaicos geométricos, GC Quark, Inter Tight e Playfair Display, fotos de momentos
reais de acesso a medicamento e telas de aparelho sempre com o print do site. Gera
por `python-pptx` a partir de um envelope JSON, com doze layouts fechados. A GC Quark
tem licença comercial e não está no repositório: precisa estar instalada na máquina.

A skill de one page publica um artifact de **uma URL e duas abas**, One page e
Roadmap. Não há servidor: o histórico das versões vive embutido na própria página,
e cada versão de one page guarda a grade de roadmap que projetou. Publicar um
roadmap novo não muda o que uma versão já publicada mostra.

O movimento vem do Linear, pelo `linear-server`. Ele precisa de autorização OAuth
uma vez por máquina, com `/mcp`, e sem ela a skill para e avisa em vez de escrever
um documento sem movimento.

## Como instalar

```
/plugin marketplace add GuiaDoPaciente/gdp-claude-plugins
/plugin install gdp-padroes@gdp
```

Depois é só pedir em linguagem normal: "monta o one page do Guia do Paciente",
"atualiza o roadmap com o que está no Linear", "o que mudou essa semana no GDP".

E o método, que é público e cliente-agnóstico:

```
/plugin marketplace add Rumbo-Builders/product-skills
/plugin install rumbo-core@rumbo
```

Os dois são necessários. As skills daqui **delegam** para o método: elas trazem o
que é do Guia do Paciente (sistema visual, tom, caminhos, pessoas) e mandam o
`rumbo-core` executar o fluxo. Sem ele, elas param e avisam, em vez de improvisar.

## A regra que sustenta a separação

O método é genérico e público. O binding é específico e privado. Um cliente nunca
lê o binding de outro, porque eles nem estão no mesmo lugar: cada um vive na
organização do seu dono.

Disso decorre uma regra dura para quem editar este repositório:

- **Nada específico do Guia do Paciente vai para o `product-skills`.** Nome de
  cliente, de pessoa, de sistema ou de ferramenta não entra lá, que é público.
- **Nenhum método genérico vem para cá.** Se a regra serve a qualquer produto,
  ela pertence ao `rumbo-core`, e trazê-la para cá cria uma segunda cópia que
  diverge em semanas.
- **A derivada não lê o método por caminho, ela delega por nome.** Nenhum caminho
  começando com `plugins/`, `../` ou `~/` apontando para dentro de outro plugin.
