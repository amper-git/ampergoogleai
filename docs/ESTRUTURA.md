# Estrutura da página

Ordem definida para **não enterrar a proposta**: primeiro a solução da Amper, depois o motivo para vender agora, depois as provas.

| # | Seção | Âncora / ID | CSS (`amper.css`) | O que faz |
|---|---|---|---|---|
| — | Header de vidro | `header.nav` | 02 | Fixo no topo, vidro claro. Links: Como funciona, Dinheiro na mesa, Comparar, Dúvidas. Botão "Avaliar meu carro". |
| 1 | Hero | `#topo` | 03 | Fundo escuro. "Venda seu carro sem sair de casa." Selos (laudo de cortesia, polimento e fotos, comprador verificado). Card de vidro com **placa + km** (`#qe`, `#placa`, `#km`, `#msg`) e botão "Ver quanto vale". |
| 1b | Faixa de parceiros | `section.mq` | 04 | Logos reais rolando em loop: BV, Santander, C6 Bank, Bradesco, Porto. |
| 2 | Como funciona | `#como-funciona` | 05 | Fundo escuro, 3 passos animados: `#a1` placa sendo digitada + faróis + valor avaliado + "Aceitar proposta"; passo 2 concierge no mapa (`#rt`); `#a3` cadeado e dinheiro caindo. |
| 3 | Dinheiro na mesa | `#dinheiro` | 06 | "Quanto custa deixar seu carro parado na garagem?" Garagem ilustrada com parquímetro (`#pm`, `#dia`), cards de custo flutuando (`.fc`: depreciação, seguro, IPVA, manutenção), gráfico em escada "Inteligência patrimonial" (`#ip-line`, `#ip-area`, `#ip-car`, `#ip-hoje`, `#ip-ano`, `#g-tot`) e **calculadora** (faixas `#fx`, slider `#t`, atalhos `#tks`, resultado `#perda`, `#rend`). Botão "Ver o valor real pela placa". |
| 4 | Compare 3 saídas | `#comparar` | 07 | Fundo escuro. Tabela Concessionária × Venda particular × Amper em 5 critérios. |
| 5 | Garantias | `#garantias` | 08 | 6 cards gerados pelo JS (`#ben`): parceiros Platinum, certificado de garantia, comprador verificado, pagamento confirmado, cartório e pós-venda, LGPD. |
| 6 | Pra que serve o dinheiro | `#uso-box` | 09 | Chips: viagem, reforma, pagar funcionários, capital de giro, investir na Selic, entrada do 0 km. |
| 7 | FAQ | `#faq` | 10 | 5 perguntas. Duas respostas ainda **"A confirmar pela Amper"**. |
| 8 | CTA final | `section.turbo` | 11 | "Avalie seu carro em 30 segundos." Segundo formulário de placa (`#qe2`). |
| 9 | Rodapé | `footer.ft` | 12 | Contato, endereço, CNPJ, fontes e avisos legais. |
| — | Barra fixa do celular | `#sb` | 13 | Placa, km e "Quero vender" **numa linha só**. Aparece quando o formulário do hero sai da tela (`#qe3`, `#placa3`, `#km3`). |
| — | Tela de resultado | `#rs` | 14 | Abre ao enviar uma placa válida. Mostra placa, km, "A Amper consegue vender seu carro por" (valor de exemplo R$ 58.500), velocímetro de depreciação (`#rag`) com abas 3/6/12 meses (`#rs-tabs`) e botão "Quero vender com a Amper". Fecha com ×, Esc ou clique fora. |

## Onde mexer

- **Textos e ordem das seções:** `index.html`.
- **Visual:** `public/css/amper.css`, cada seção marcada com `/* ===== NN. Nome ===== */`. Os tokens de cor ficam no topo (`:root`).
- **Comportamento e contas:** `public/js/main.js`. O script depende dos IDs listados acima; ao renomear um ID no HTML, renomeie também no JS.
- **Logo Amper:** está embutido no `index.html` como `<symbol id="amper">` e é usado com `<use href="#amper">`. Cópias em `brand/logos/`.

## Responsivo

- Conteúdo até 1300 px de largura (`.wrap`).
- Em telas até 860 px, os links do header somem e aparece a barra fixa inferior.
- Com "reduzir movimento" ligado no sistema, todas as animações param e os gráficos aparecem já no estado final (ver `ANIMACOES.md`).
