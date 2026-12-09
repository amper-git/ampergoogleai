# Animações existentes

Todas respeitam `prefers-reduced-motion`: com "reduzir movimento" ligado, nada se mexe e cada animação mostra o estado final.

| Onde | O que acontece | Como é feita |
|---|---|---|
| Faixa de parceiros | Logos rolando sem parar | CSS `@keyframes mq`, 28 s, linear, infinito (a lista de logos é duplicada para o loop não ter emenda) |
| Como funciona · passo 1 (`#a1`) | Faróis acendem, a placa `ABC-1D23` é digitada letra por letra, aparece o valor avaliado, o botão "Aceitar proposta" é pressionado | JS `a1Run()`, ciclo de 6,5 s com classes `lit`, `val-on`, `ok-on`, `ok-press` |
| Como funciona · passo 2 | Concierge Amper indo até o cliente num mapa estilo app de corrida | SVG + CSS |
| Como funciona · passo 3 (`#a3`) | Cadeado abre e fecha; dinheiro caindo | JS alterna `closed` a cada 1,8 s; CSS `@keyframes fall`, 2,6 s |
| Garagem (`.scn`) | A cena entra quando aparece na tela | `IntersectionObserver` (35% visível) adiciona `in` |
| Parquímetro (`#pm`) | Contador em reais sobe dia a dia; dia e noite se alternam; LED pisca; sol e lâmpada mudam | JS `gTick()` a cada 0,7 s |
| Cards de custo (`.fc`) | Depreciação, seguro, IPVA e manutenção acendem um de cada vez, sincronizados com os chips | JS `gTick()` alterna `on` |
| Gráfico em escada (`#ip-car`) | Carrinho desce a escada de 12 meses | JS `ipLoop()` com `requestAnimationFrame`, 7 s por volta |
| Calculadora (`#perda`) | Valor da perda conta até o novo número | JS `count()`, 650 ms, easing cúbico |
| Tela de resultado (`#rag`) | Ponteiro do velocímetro sai de −90° e vai até a perda | CSS transition no `transform`, disparada 120 ms depois de abrir |
| Botões | Sobem 1 px no hover | CSS `transition: transform .12s` |

## Rive (em desenvolvimento, ainda não está na página)

Os arquivos em `rive/` são a próxima camada visual: painel perolado estilo "instrument cluster" com carro, faróis e estrada em movimento, e o velocímetro de depreciação. Ver `rive/README.md`.
