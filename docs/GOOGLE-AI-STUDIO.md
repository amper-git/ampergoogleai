# Continuar no Google AI Studio

O AI Studio (modo **Build**) importa projetos existentes pelo GitHub. Não precisa reconstruir nada.

## Passo a passo

1. **Suba o projeto para o GitHub** (comandos no `README.md`). Pode ser repositório privado.
2. Abra https://aistudio.google.com e entre em **Build**.
3. Na caixa de prompt, clique no **+** e escolha **Import from GitHub**. Autorize o GitHub se pedir e selecione o repositório `amper-landing`.
4. Antes de pedir qualquer mudança, cole o **prompt de abertura** abaixo.
5. Confira na pré-visualização que a página está igual à aprovada (compare com `original/amper-landing-avaliacao.html`).
6. Para não perder trabalho, ative a sincronização com o GitHub (**Sync with GitHub**) e faça commits a cada etapa aprovada.

## Prompt de abertura (copiar e colar)

```
Este é o projeto da landing page da Amper, já aprovado. Leia primeiro README.md,
docs/ESTRUTURA.md, docs/LOGICA-COMERCIAL.md, docs/ANIMACOES.md e brand/MANUAL-DE-MARCA.md.

Regras para este projeto:
- Não reescreva a página do zero e não converta para React, a não ser que eu peça.
  A página é HTML, CSS e JS puros: index.html, public/css/amper.css e public/js/main.js.
- Não mude textos, ordem das seções, cores, fontes (Lalezar nos títulos, Changa no texto),
  fórmulas, constantes (D=10% a.a., SELIC=13,75%, IPVA=4%, IR regressivo) nem a validação de placa,
  a menos que eu peça explicitamente.
- Texto sempre preto sobre fundo claro. Amarelo #FFE32F só em ação e destaque.
  Sem formas decorativas de fundo.
- Seguro, manutenção, custo/comissão e "e se não vender" continuam "a validar".
  Não invente valores, depoimentos ou dados.
- Mantenha o aviso de simulação ilustrativa e as fontes legais no rodapé.
- Mantenha o respeito a prefers-reduced-motion em toda animação nova.
- Faça uma mudança por vez e me diga exatamente quais arquivos alterou.

Confirme que entendeu e mostre a pré-visualização sem alterar nada.
```

## Cuidados

- O AI Studio costuma criar apps em React por padrão. Se ele propuser "migrar" ou "reestruturar", recuse: isso mudaria o projeto.
- Se ele mexer em `public/js/main.js`, peça para confirmar que as fórmulas de `docs/LOGICA-COMERCIAL.md` continuam iguais.
- A página não usa a API do Gemini nem chaves secretas. Não é preciso configurar `GEMINI_API_KEY`.
- Os arquivos `.rml` do Rive não abrem no AI Studio. Continue o Rive no computador com a Rive CLI (`rive/README.md`); quando publicar os `.riv`, coloque-os em `public/rive/` e peça ao AI Studio para embutir com `@rive-app/canvas`.
