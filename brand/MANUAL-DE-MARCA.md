# Manual de marca Amper · aplicação na web

Sistema visual usado nesta landing, alinhado ao site populares.amperautos.com.

## Voz

Startup automotiva confiante, direta, sem enfeite. Frases curtas, verbos de ação, números concretos ("30 segundos", "em média 7 dias"). Sem promessas que a Amper não confirmou.

## Cores

| Token CSS | Hex | Uso |
|---|---|---|
| `--y` | `#FFE32F` | **Amarelo Amper.** Só em ação e destaque: botões principais, chips, gráficos |
| `--yd` | `#F2D41C` | Amarelo no hover |
| `--ys` | `#FFF6C2` | Amarelo suave para fundos de destaque |
| `--gold` | `#8A6D00` | Destaque de texto sobre fundo claro (amarelo puro não tem contraste) |
| `--k` | `#0B0B0B` | Preto: texto principal e bandas escuras |
| `--k8` | `#1A1A1A` | Superfícies escuras |
| `--k7` | `#2B2B2B` | Links do header |
| `--k6` | `#4A4A4A` | Subtítulos |
| `--k5` | `#6E6E6E` | Rótulos pequenos em maiúsculas |
| `--k2` | `#D9D8D4` | Bordas |
| `--k1` | `#EDEBE6` | Bordas leves e divisórias |
| `--bg` | `#F7F6F2` | Off-white de fundo |
| `--paper` | `#FFFFFF` | Cards |
| `--red` | `#D92D20` | Perda / valor negativo |

**Regra de contraste:** texto sobre fundo claro é preto. Nada de cinza claro sobre branco.

## Tipografia

- **Lalezar** (400): títulos e números grandes. `line-height: 1.02`, `text-wrap: balance`.
- **Changa** (400–800): todo o resto. Corpo 16,5 px, `line-height: 1.55`, peso 500.
- Rótulos: 12 px, peso 700, maiúsculas, espaçamento 0,08em.
- Números com `font-variant-numeric: tabular-nums` (classe `.mono`).

Arquivos em `brand/fonts/`. Ambas são do Google Fonts, sob a SIL Open Font License 1.1 (uso comercial livre).

## Vidro (glassmorphism)

Sobre fundo escuro (classe `.glass`):

```css
background: rgba(255,255,255,.10);
border: 1px solid rgba(255,255,255,.24);
box-shadow: 0 24px 60px rgba(0,0,0,.24), inset 0 1px 0 rgba(255,255,255,.14);
backdrop-filter: blur(20px) saturate(140%);
```

Header claro: `rgba(247,246,243,.88)` com `blur(16px) saturate(140%)` e borda inferior `--k1`.

## Forma e ritmo

- Botões em pílula (`border-radius: 999px`), altura 52 px (58 px no grande).
- Cards com raio 24 px e borda `--k1`.
- Bandas cheias alternando escuro e claro; conteúdo até 1300 px; respiro vertical `clamp(56px, 7vw, 104px)`.
- Foco visível: contorno 2 px preto (amarelo nas bandas escuras).

## O que não fazer

- Formas decorativas de fundo (bolhas, blobs, quadros atrás do conteúdo).
- Amarelo como cor de texto sobre branco.
- Fontes fora de Lalezar e Changa.
- Logos de parceiros escritos em texto: usar sempre os arquivos reais de `brand/logos/parceiros/`.

## Logos

- `logos/amper-logo.svg`: logotipo Amper em preto.
- `logos/amper-logo-simbolo-site.svg`: o mesmo desenho usado no site, com `fill="currentColor"` (fica da cor do texto ao redor).
- `logos/parceiros/`: BV, Santander, C6 Bank, Bradesco e Porto em SVG e PNG. Uso conforme a autorização de marca de cada parceiro.

## Direção para o próximo passo (Rive)

Painel perolado claro com degradê e sombra suave, carro ao centro com faróis acendendo, sensação de "game/tecnologia" e o efeito de carro andando sobre a estrada. À esquerda "venda hoje" com o valor futuro embaixo; à direita o gráfico em escada do tempo parado com degradê. A ideia é levar esse acabamento para a página inteira.
