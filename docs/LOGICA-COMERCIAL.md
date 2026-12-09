# Lógica comercial e fórmulas

Tudo isto está em `public/js/main.js`. Este documento descreve o que o código faz; a fonte da verdade é o código.

## Constantes

| Nome no código | Valor | Significado |
|---|---|---|
| `D` | `0.10` | Desvalorização média de **10% ao ano** |
| `SELIC` | `0.1375` | Selic de **13,75% a.a.** (Copom, desde 05/11/2026) |
| `IPVA` | `0.04` | IPVA de **4%** em São Paulo (Lei estadual 13.296/2008) |
| `ESC` | `0.20` | Fundo de escala do velocímetro da tela de resultado: o ponteiro chega ao fim em 20% de perda |
| `RV` | `58500` | Valor de **exemplo** da tela de resultado (no site real virá da avaliação pela placa) |

Seguro e manutenção aparecem como **"a validar"** e não entram em nenhuma conta até a Amper informar médias reais.

## Faixas de valor (botões da calculadora)

| Botão | Valor usado na conta |
|---|---|
| Até 25 mil | R$ 20.000 |
| 26–35 mil | R$ 30.000 |
| 36–50 mil | R$ 43.000 |
| 51–70 mil | R$ 60.000 (**padrão**) |
| 71–100 mil | R$ 85.000 |
| +100 mil | R$ 150.000 |

Tempo parado: controle deslizante de **3 a 24 meses**, com atalhos em 3, 6, 12, 18 e 24 meses. Padrão: **12 meses**.

## Fórmulas

**Perda por desvalorização em T meses** (composta):

```
perda = V × (1 − (1 − D)^(T/12))
```

**Quanto deixa de ganhar** se vendesse hoje e aplicasse na Selic, já descontado o IR:

```
rendimento = V × ((1 + SELIC)^(T/12) − 1) × (1 − IR(T))
```

**IR pela tabela regressiva** (função `ir`):

| Prazo | Alíquota |
|---|---|
| até 6 meses | 22,5% |
| de 6 a 12 meses (menos de 12) | 20% |
| de 12 a 24 meses | 17,5% |
| acima de 24 meses | 15% |

**Custo anual de manter o carro parado** (bloco "Inteligência patrimonial"):

```
depreciação/ano = V × D
IPVA/ano        = V × IPVA
custo total/ano = depreciação + IPVA      (seguro e manutenção: a validar)
valor em 1 ano  = V × (1 − D)
```

**Parquímetro (taxímetro da garagem):** soma por dia `(V×D + V×IPVA) / 365`, avança 1 dia a cada 0,7 s e reinicia no dia 365. Dias pares viram noite na ilustração.

**Gráfico em escada (12 meses):** 12 degraus mensais da curva `1 − (1 − D)^(m/12)`, de "Preço de venda hoje" até "Valor em 1 ano parado". Um carrinho percorre a escada em 7 s.

**Tela de resultado (depois da placa):**

```
p = 1 − (1 − D)^(RM/12)          RM = 3, 6 ou 12 meses (abas; padrão 12)
ângulo do ponteiro = −90° + 180° × min(1, p / ESC)
perda mostrada = RV × p
```

**Animação do passo 1 ("Digite a placa"):** o valor avaliado mostrado é `V × 0,975`.

## Placa e quilometragem

- A placa é convertida para maiúsculas, só letras e números, até 7 caracteres, com hífen depois do 3º: `ABC-1D23`.
- Válida se casar com `^[A-Z]{3}[0-9][A-Z0-9][0-9]{2}$`: aceita o padrão antigo (`ABC1234`) e o Mercosul (`ABC1D23`).
- Mensagens: "Placa válida. É só continuar." / "Confira a placa: use ABC1D23 ou ABC1234." / "Digite a placa completa para continuar."
- Quilometragem: só números, até 7 dígitos, formatada com ponto de milhar (pt-BR).
- Três formulários usam a mesma lógica: hero (`#qe`), CTA final (`#qe2`) e barra fixa do celular (`#qe3`). Ao enviar uma placa válida, abre a tela de resultado (`#rs`).

> **Hoje o envio não manda dados para lugar nenhum.** A tela de resultado usa valor de exemplo. Ao ligar no backend real (avaliação pela placa, WhatsApp, CRM), mantenha a validação acima.

## Proposta e promessas que aparecem na página

- Avaliação pela placa em **30 segundos**; venda em média em **7 dias**.
- A Amper vai até a pessoa: laudo cautelar de cortesia, polimento, fotos, vídeo 4K e campanha para até 500 mil pessoas.
- Comprador verificado com biometria e financiamento pré-aprovado; transferência só depois do pagamento confirmado; cartório e pós-venda com a Amper.
- Parceiros Platinum: BV, Santander, C6, Bradesco e Porto.
- Atende carros, utilitários e caminhões em São Paulo.

## Avisos legais do rodapé (manter)

1. IPVA: Lei estadual 13.296/2008 (SP), 4% sobre o valor venal para automóveis de passeio.
2. Banco Central do Brasil, Copom: meta da Selic em 13,75% a.a. desde 05/11/2026.
3. Simulações ilustrativas, sem garantia de resultado; rendimento com 100% da Selic e IR regressivo, sem ser recomendação de investimento; financiamento sujeito a análise de crédito; a Amper atua como correspondente bancário.

Dados da empresa: Amper Intermediação de Veículos e Financiamentos Ltda. · CNPJ 34.641.404/0001-86 · Av. Thomás Rabelo e Silva, 197B · Freguesia do Ó · São Paulo/SP · WhatsApp (11) 5343-0777.

**Quando a Selic mudar**, atualize `SELIC` em `main.js` **e** a data e o valor na nota 2 do rodapé.
