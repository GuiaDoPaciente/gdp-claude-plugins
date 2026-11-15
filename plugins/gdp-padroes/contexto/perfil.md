# Perfil · Guia do Paciente

Lido por todas as skills deste cliente. Sistema visual e gramática de layout em
`sistema-visual.md`. Como a casa liga o ProductOps, e a régua do RICE das apostas, em
`productops.md`. Os conectores recomendados (Linear e Amplitude), em `conectores.md`. O
que o Linear guarda e o que dele entra no roadmap, em `linear.md`. O cérebro da casa (o
porquê das decisões, com fonte), em `cerebro.md`.

**O que é de quem gera não mora aqui.** Squad, desenho do one page, abas próprias de uma
geração, URL de artifact e time do Linear de um squad ficam na pasta de trabalho
(`.rumbo/` e `.gdp-one-page/`, nunca versionados) ou no ProductOps. Este arquivo guarda
só o que vale para a casa inteira.

> **Este arquivo está incompleto de propósito.** O que está escrito abaixo foi apurado
> do template institucional e dos arquivos de dados. O resto está marcado como aberto,
> e é para o Juliano preencher. Campo sem informação fica vazio: não deduza.

## Quem é

Guia do Paciente®. Tagline do próprio material: "A única solução que centraliza e
oferece as melhores formas de adquirir medicamentos no Brasil."

Domínio `guiadopaciente.com.br`, contato `contato@guiadopaciente.com.br`.

Existe um produto de dados associado, distribuído em pacotes mensais
(`pharmdata-guia-paciente-<AAAAMM>.zip`): TSV de medicamentos em duas trilhas,
`regular` e `hospital`, mais um `qa.json` de qualidade. Os pacotes vistos vão de
maio a agosto de 2026.

**Aberto:** porte, modelo de negócio, quem paga.

## O contrato

**Aberto.** Na skill `codifica`, `gdp` aparece como um dos cinco projetos ao lado de
`gruppy`, `rumbo`, `productops` e `pessoal`, o que sugere frente própria e não cliente
de consultoria. Isso muda o que este plugin deve conter, e o Juliano é quem sabe.

## Cadência

O one page é **semanal** e **incremental**. Cada versão carrega o insight central do que
mudou, e é o incremento que se discute, não o documento inteiro.

O roadmap é **trimestral** e muda menos. Semana em que ele não muda é semana em que o one
page aponta a mesma versão de novo, e isso é resultado normal.

Métrica não tem cadência fixa. O desejado é semanal, mas há indicador que só fecha no mês
e há indicador binário de projeto inteiro. O que não pode faltar é saber quanto tempo
separa uma leitura da outra.

**Aberto:** que ritual o one page pauta aqui, e quem senta nele. Na Gruppy é o 1:1 entre
CPO e PM, e o documento existe para isso. Aqui ainda não se sabe, e enquanto não se souber
o artefato serve à governança de quem conduz o produto.

## Pessoas

**Aberto.** O template traz um slide de pessoa com "Andrea Uchoa" no lugar do nome, mas
é conteúdo de exemplo e não dá para afirmar que seja alguém do time.

| Nome | Papel | Como decide / o que valoriza |
|---|---|---|
| | | |

## Vocabulário

Glossário de-para do produto. **Ele vence o método geral e vence o hábito de quem
escreve.** Confira todo texto contra esta tabela antes de entregar.

**Escopo: o que o paciente lê.** Site, produto, material de marca e qualquer coisa que
saia para fora. Documento interno de governança fica de fora, e ali "Farmácia Popular",
"PBM" e "PSP" são os nomes certos: precisão entre quem conduz o produto vence tradução
de produto. Se um texto interno for citar algo que vai para fora, aí sim a citação segue
a tabela, marcada como citação.

| Evitar | Usar |
|---|---|
| SUS | Gratuito pelo SUS |
| Farmácia Popular | Grátis na farmácia |
| PBM | Desconto na farmácia |
| PSP | Apoio gratuito ao tratamento |
| Plano de saúde | Pelo seu convênio |
| Patologia | Condição de saúde |
| Requer diagnóstico | Verifique sua condição |
| Iniciar cadastro | Ativar meu desconto |
| Buscar UBS mais próxima | Encontrar UBS perto de você |

Rótulos de ação recomendados: ver como economizar, ver como conseguir grátis, ver opções
de acesso, ativar meu desconto, ativar meu suporte gratuito, encontrar UBS perto de você.
Evitar: cadastrar, enviar, iniciar processo, confirmar.

Preço em formato pt-BR. Valor zero é "Grátis", não "R$ 0,00". Economia em percentual e
em reais.

**Aberto:** trilhas `regular` e `hospital` dos pacotes de dados, confirmar o que separa
as duas.

## Posicionamento

Plataforma independente e neutra para destravar o caminho mais barato ou mais rápido de
acesso ao tratamento. **Oráculo, não inventário:** o produto existe para guiar a decisão,
não para listar opções.

Selo institucional: "Plataforma independente. Sem vínculo com laboratórios."

## Personalidade e tom

Empática, honesta, verdadeira, otimista e segura.

| Regra | O que significa |
|---|---|
| Segunda pessoa, sempre | Fala com a pessoa, não sobre ela |
| Ação nomeia o ganho | "Ver como economizar", nunca "Iniciar cadastro" |
| Sem jargão na camada principal | Sigla e nome interno ficam fora do que o paciente lê |
| Estado negativo com empatia e saída | Nunca termina no problema |
| Sem linguagem clínica prescritiva | Não orienta tratamento, em nenhuma circunstância |

Framework de mensagem: **você, ganho, emoção**, nessa ordem.

Disclaimer institucional: "Informações para fins educativos. Consulte sempre seu médico
ou farmacêutico."

Fonte: skill `patient-design-system` v5.0, seções 1, 2 e 11. Ela é a autoridade sobre
tom de voz do produto e vence o método geral quando divergirem.

## Cuidados

Contexto de saúde e de acesso a medicamento. Duas coisas valem antes de qualquer
material sair:

- **Número sobre preço, cobertura ou disponibilidade de medicamento carrega risco
  regulatório e clínico.** Fonte, recorte e ressalva não são formalidade aqui.
- **Nenhuma afirmação que soe como orientação de tratamento**, ainda que de leve.

**Aberto:** o que passa por aprovação, e de quem, antes de ir a público.
