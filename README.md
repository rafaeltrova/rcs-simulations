# rcs-simulations

Simulações de **seção reta radar** (RCS, *radar cross section*) em Python, comparando soluções
analíticas clássicas com métodos numéricos.

## Objetivo

Construir, passo a passo, um conjunto de modelos de RCS para geometrias canônicas
(placa plana, esfera, cilindro) e validá-los contra um solver numérico próprio (FDTD).

## Estrutura

```
rcs-simulations/
├── analytic/     # fórmulas analíticas (óptica física, série de Mie, ...)
├── numerical/    # solvers numéricos (FDTD 1D/2D)
├── notebooks/    # análises e comparações em Jupyter
├── figures/      # gráficos gerados pelos scripts
└── tests/        # verificações físicas automáticas
```

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python -m analytic.flat_plate    # gera figures/flat_plate_rcs.png
python -m pytest                 # roda as verificações
```

## Progresso

- [x] Placa plana — óptica física
- [ ] Esfera — Rayleigh, Mie e óptico
- [ ] Cilindro — incidência normal e oblíqua
- [ ] FDTD 2D e comparação com o analítico

## Resultados

### Placa plana (óptica física)

![RCS da placa plana](figures/flat_plate_rcs.png)

Placa quadrada de 1 m × 1 m. No ângulo normal (θ = 0°) a RCS atinge o máximo
σ = 4πA²/λ². Com o aumento da frequência, o pico sobe (∝ f²) e o lóbulo principal
estreita (primeiro nulo em sinθ = λ/2a). Já a envoltória dos lóbulos laterais
**não depende da frequência**: ela vale b²cos²θ / (π sin²θ), por isso as duas
curvas tocam a mesma "linha" fora do lóbulo principal.

| Frequência | Pico | Primeiro nulo |
|---|---|---|
| 1 GHz | 21,5 dBsm | 8,6° |
| 3 GHz | 31,0 dBsm | 2,9° |

## Referências

- E. F. Knott, J. F. Shaeffer, M. T. Tuley, *Radar Cross Section*, 2ª ed., SciTech, 2004.
- C. A. Balanis, *Advanced Engineering Electromagnetics*, 2ª ed., Wiley, 2012.

## Licença

MIT — veja [LICENSE](LICENSE).
