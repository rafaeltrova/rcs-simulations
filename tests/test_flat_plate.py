"""Verificações físicas da RCS da placa plana.

Cada teste confere uma propriedade que sabemos ser verdadeira pela teoria.
Se alguém (inclusive você no futuro) quebrar a fórmula, os testes avisam.
"""

import numpy as np

from analytic.common import wavelength
from analytic.flat_plate import rcs_flat_plate

A, B, F = 1.0, 0.5, 10e9  # placa 1 m × 0,5 m em 10 GHz (banda X)


def test_pico_na_incidencia_normal():
    """Em θ = 0 a RCS deve ser exatamente 4π(ab)²/λ²."""
    lam = wavelength(F)
    esperado = 4 * np.pi * (A * B) ** 2 / lam**2
    assert np.isclose(rcs_flat_plate(A, B, F, 0.0), esperado)


def test_primeiro_nulo():
    """O primeiro nulo ocorre quando k·a·sinθ = π, ou seja, sinθ = λ/(2a).

    O fator 2 vem do caminho de ida e volta do radar monostático.
    """
    theta_nulo = np.arcsin(wavelength(F) / (2 * A))
    pico = rcs_flat_plate(A, B, F, 0.0)
    assert rcs_flat_plate(A, B, F, theta_nulo) < 1e-12 * pico


def test_simetria():
    """A placa é simétrica: σ(θ) = σ(-θ)."""
    theta = np.linspace(0, np.pi / 2, 50)
    assert np.allclose(rcs_flat_plate(A, B, F, theta),
                       rcs_flat_plate(A, B, F, -theta))


def test_pico_escala_com_frequencia_ao_quadrado():
    """Dobrar a frequência deve multiplicar o pico por 4 (+6 dB)."""
    razao = rcs_flat_plate(A, B, 2 * F, 0.0) / rcs_flat_plate(A, B, F, 0.0)
    assert np.isclose(razao, 4.0)
