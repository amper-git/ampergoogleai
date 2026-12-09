# Arquivos Rive

Em desenvolvimento. **Ainda não estão na página**: são a próxima camada visual (acabamento estilo "Instrument Clusters" do rive.app/use-cases/automotive).

Formato: **RML** (Rive Markup Language), compilado pela Rive CLI 1.14. Cada pasta é um projeto independente com seu `rive.yaml`.

## Abrir a pré-visualização

Com a Rive CLI instalada (no Windows ela fica em `%USERPROFILE%\.rive\bin\rive`):

```powershell
cd rive\painel
& "$HOME\.rive\bin\rive" .
```

Troque `painel` por `medidor` para abrir o velocímetro. A janela recarrega sozinha quando o arquivo é salvo. Erros aparecem em `build/problems.log`.

## painel/ — painel do carro (1280 × 520)

- `painel.rml` é **gerado** por `gen.py` (Python 3, sem dependências). Para mudar o painel, edite `gen.py` e rode `python gen.py`, que reescreve o `painel.rml`.
- Camadas (de cima para baixo): abas HOJE/3M/6M/12M com pílula amarela; aba inferior "−5.850 em 12 meses"; disco à esquerda (VENDA HOJE 58,5 mil / PARADO 12 MESES 52,7 mil) com arco e brilho; gráfico em escada em perspectiva à direita (R$ 60.000 hoje → R$ 54.000 em 12 meses) com linha, brilho e área em degradê amarelo; carro de frente com faróis, faixa amarela Amper, grade, para-choque e placa; halo; faixas da estrada; campo de pontos; painel perolado com sombra interna.
- Animações: `Balanco` (carro balançando), `Luz` (faróis 25% → 100%), `Estrada` (pista andando em loop de 30 quadros).
- ViewModel `Painel` (para ligar aos dados da página): `hoje`, `futuro`, `perda`, `selX`, `fracHoje`, `fracGrafico`, `rotuloPeriodo`, `rotuloMeses`, `hojeRS`, `futuroRS`.
- Sombras e brilhos usam `Feather` (desfoque real do Rive).

## medidor/ — velocímetro de depreciação (560 × 360)

- `medidor.rml` escrito à mão. Painel perolado com ponteiro.
- ViewModel: `angulo`, `valor`, `sub`, `frac`.

## Próximos passos

1. Carro mais realista (imagem de SUV branco com fundo transparente e faróis acesos) no lugar do carro vetorial.
2. Mesmo acabamento para o velocímetro da tela de resultado, os 3 passos de "Como funciona" e o gráfico em escada.
3. Publicar os `.riv` (conta Rive da Amper; o plano gratuito pode colocar marca d'água) e embutir na página com o runtime web do Rive (`@rive-app/canvas`), ligando o ViewModel às mesmas fórmulas de `public/js/main.js`.

## Notas técnicas de RML

- IDs no formato `N:M`, únicos no documento. Cores em ARGB hex (`FFFFE32F`).
- O **primeiro filho é desenhado na frente**.
- `TrimPath` fica dentro de um `Stroke`; `Feather` dentro de `Fill` ou `Stroke`.
- Keyframe com `interpolationType="cubic"` precisa de um `<CubicEaseInterpolator>` dentro.
- Uma camada de State Machine por animação em loop.
