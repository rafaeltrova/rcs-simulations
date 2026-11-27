"""RCS monostática de uma placa plana retangular perfeitamente condutora (PEC),
pela aproximação de óptica física (PO).

Geometria
---------
Placa no plano xy, centrada na origem, com lado `a` ao longo de x e lado `b`
ao longo de y. O radar está no plano xz (plano principal), e θ é o ângulo
medido a partir da normal da placa (eixo z). θ = 0 é incidência normal.

Fórmula (Knott, cap. 5; Balanis, cap. 11)
-----------------------------------------
    σ(θ) = 4π (a·b / λ)² · cos²θ · [ sin(k·a·sinθ) / (k·a·sinθ) ]²

  - 4π (ab/λ)²       → pico da RCS (reflexão especular, θ = 0)
  - cos²θ            → área projetada da placa vista pelo radar
  - [sin(x)/x]²      → padrão de lóbulos: interferência entre as correntes
                       induzidas em pontos diferentes da placa

Nulos em k·a·sinθ = nπ, ou seja, sinθ = nλ/(2a). O fator 2 aparece porque
no radar monostático a onda faz ida e volta, dobrando a diferença de fase.

Validade
--------
  - Placa eletricamente grande (a, b >> λ).
  - Ângulos longe do rasante (θ próximo de ±90°): perto de 90° a PO
    ignora a difração nas bordas e subestima a RCS.
  - A PO dá o mesmo resultado para as polarizações TE e TM neste plano.
"""

from pathlib import Path

import numpy as np

from analytic.common import to_dbsm, wavelength, wavenumber


def rcs_flat_plate(a, b, freq_hz, theta_rad):
    """RCS monostática (m²) de uma placa a × b no plano principal.

    Parâmetros
    ----------
    a, b : float
        Lados da placa em metros (`a` é o lado que "gira" com θ).
    freq_hz : float
        Frequência do radar em Hz.
    theta_rad : float ou array
        Ângulo a partir da normal, em radianos.
    """
    lam = wavelength(freq_hz)
    k = wavenumber(freq_hz)
    theta = np.asarray(theta_rad, dtype=float)

    peak = 4.0 * np.pi * (a * b / lam) ** 2
    x = k * a * np.sin(theta)

    # Atenção: np.sinc(u) = sin(πu) / (πu)  — a sinc "normalizada".
    # Queremos sin(x)/x, então passamos u = x/π. Bônus: np.sinc já trata
    # x = 0 sem dividir por zero.
    pattern = np.sinc(x / np.pi) ** 2

    return peak * np.cos(theta) ** 2 * pattern


def plot_flat_plate(a=1.0, b=1.0, freqs_hz=(1e9, 3e9), out_path=None):
    """Gera o gráfico σ(θ) em dBsm para uma ou mais frequências."""
    import matplotlib.pyplot as plt

    colors = ["#257de0", "#f47230"]  # azul, laranja (ordem fixa)
    text_primary, text_secondary, grid = "#191919", "#666666", "#e6e6e6"

    theta_deg = np.linspace(-90.0, 90.0, 3601)
    theta_rad = np.deg2rad(theta_deg)

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    fig.patch.set_facecolor("white")

    for freq, color in zip(freqs_hz, colors):
        sigma = rcs_flat_plate(a, b, freq, theta_rad)
        ax.plot(theta_deg, to_dbsm(sigma), color=color, lw=1.3,
                label=f"{freq / 1e9:g} GHz")

        peak_db = to_dbsm(rcs_flat_plate(a, b, freq, 0.0))
        ax.annotate(f"{float(peak_db):.1f} dBsm",
                    xy=(0, peak_db), xytext=(6, peak_db + 1.5),
                    color=text_primary, fontsize=9, va="bottom")

    ax.set_xlim(-90, 90)
    ax.set_ylim(-30, 40)
    ax.set_xticks(np.arange(-90, 91, 30))
    ax.set_xlabel("Ângulo a partir da normal, θ (graus)", color=text_secondary)
    ax.set_ylabel("RCS (dBsm)", color=text_secondary)
    ax.set_title(f"Placa plana PEC {a:g} m × {b:g} m — óptica física, monostática",
                 color=text_primary, fontsize=11, loc="left")

    ax.grid(True, color=grid, lw=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#bdbdbd")
    ax.tick_params(colors=text_secondary, labelsize=9)

    legend = ax.legend(loc="upper right", frameon=False, fontsize=9)
    for text in legend.get_texts():
        text.set_color(text_primary)

    fig.tight_layout()
    if out_path is not None:
        out_path = Path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, facecolor="white")
    return fig, ax


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parent.parent
    out = repo_root / "figures" / "flat_plate_rcs.png"

    for f in (1e9, 3e9):
        peak = rcs_flat_plate(1.0, 1.0, f, 0.0)
        null = np.rad2deg(np.arcsin(wavelength(f) / (2 * 1.0)))  # sinθ = λ/(2a)
        print(f"{f / 1e9:g} GHz: pico = {peak:,.1f} m² ({to_dbsm(peak):.1f} dBsm), "
              f"primeiro nulo em θ = {null:.1f}°")

    plot_flat_plate(out_path=out)
    print(f"Figura salva em {out}")
