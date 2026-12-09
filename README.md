# Amper · Landing de avaliação de veículos

Landing page da Amper para quem quer **vender o carro sem sair de casa**: a pessoa digita a placa, vê quanto o carro vale, entende quanto perde deixando o carro parado na garagem e compara as três formas de vender.

> **Estado deste pacote:** cópia fiel da versão aprovada em 09/12/2026 (artefato Claude, versão `1796834772-c5ac`).
> Nada foi alterado no design, nos textos, nas fórmulas ou nas animações. O arquivo `original/amper-landing-avaliacao.html` é byte a byte igual ao publicado (SHA-256 `c4368a32f5c36ac24c8b1e0edd769041c78bc4b8ce272ff891e5e3e4c75a2c83`).
> A versão separada em HTML + CSS + JS foi comparada pixel a pixel com o original em desktop (1440 px) e celular (390 px), incluindo a tela de resultado depois da placa: idêntica e sem erros no console.

---

## Rodar no computador

Precisa do **Node.js 18 ou mais novo** (https://nodejs.org).

```bash
npm install
npm run dev
```

Abra o endereço que aparece no terminal (normalmente http://localhost:5173).

Para gerar a versão de produção:

```bash
npm run build     # cria a pasta dist/
npm run preview   # testa a pasta dist/ localmente
```

**Sem instalar nada:** dê dois cliques em `original/amper-landing-avaliacao.html`. É a página completa num arquivo só (imagens embutidas). Só precisa de internet para baixar as fontes do Google Fonts.

---

## Estrutura

```
amper-landing/
├── index.html                  Página (estrutura e textos de todas as seções)
├── public/
│   ├── css/amper.css           Todo o visual, dividido por seção (01 a 14)
│   ├── js/main.js              Calculadora, fórmulas, animações, formulários, tela de resultado
│   └── img/parceiros/          Logos da faixa de parceiros (BV, Santander, C6, Bradesco, Porto)
├── original/
│   └── amper-landing-avaliacao.html   Versão de referência em arquivo único (não editar)
├── rive/
│   ├── README.md               Como abrir e continuar os arquivos Rive
│   ├── medidor/                Velocímetro de depreciação (medidor.rml)
│   └── painel/                 Painel estilo "instrument cluster" (painel.rml + gerador gen.py)
├── brand/
│   ├── MANUAL-DE-MARCA.md      Cores, tipografia, vidro, tom de voz, regras visuais
│   ├── logos/                  Logo Amper e logos dos parceiros (SVG e PNG)
│   └── fonts/                  Lalezar e Changa (TTF)
├── docs/
│   ├── ESTRUTURA.md            Ordem das seções, IDs e o que cada bloco faz
│   ├── LOGICA-COMERCIAL.md     Fórmulas, constantes, regras de placa e fontes legais
│   ├── ANIMACOES.md            Todas as animações e como desligam com "reduzir movimento"
│   ├── PENDENCIAS.md           O que ainda falta validar ou receber
│   └── GOOGLE-AI-STUDIO.md     Passo a passo para continuar no Google AI Studio
├── package.json / vite.config.js
└── .gitignore
```

**Por que CSS, JS e imagens ficam em `public/`:** o Vite copia essa pasta sem mexer em nada. Assim a página publicada fica igual ao protótipo aprovado, sem minificação ou reescrita de código.

Não há componentes React neste projeto: a página é HTML, CSS e JavaScript puros. Não há dependências de execução, apenas o Vite para servir e empacotar. Fontes vêm do Google Fonts.

---

## Subir para o GitHub

```bash
git init
git add .
git commit -m "Landing Amper: versão aprovada 09/12/2026"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/amper-landing.git
git push -u origin main
```

Crie o repositório vazio antes em github.com/new (de preferência **privado**). O `.gitignore` já deixa de fora `node_modules/`, `dist/` e as pastas `build/` do Rive.

## Continuar no Google AI Studio

Veja `docs/GOOGLE-AI-STUDIO.md`. Em resumo: suba para o GitHub, abra o AI Studio em **Build**, use **+ → Import from GitHub** e cole o prompt de abertura que está nesse arquivo, para o Gemini não reescrever a página do zero.

---

## Regras que valem para qualquer mudança

1. Textos em **preto** sobre fundo claro. Nada de cinza claro sobre branco.
2. Títulos em **Lalezar**, texto em **Changa**. Amarelo `#FFE32F` só em ação e destaque.
3. Sem formas decorativas de fundo.
4. Não inventar números: seguro, manutenção, custo/comissão e "e se não vender" continuam **a validar** até a Amper confirmar.
5. Toda simulação mantém o aviso "Simulações ilustrativas" e as fontes no rodapé.
