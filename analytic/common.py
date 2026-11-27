"""Constantes e funções comuns a todos os modelos de RCS."""

import numpy as np

C0 = 299_792_458.0  # velocidade da luz no vácuo [m/s]


def wavelength(freq_hz):
    """Comprimento de onda λ = c / f, em metros."""
    return C0 / np.asarray(freq_hz, dtype=float)


def wavenumber(freq_hz):
    """Número de onda k = 2π / λ, em rad/m."""
    return 2.0 * np.pi / wavelength(freq_hz)


def to_dbsm(sigma_m2, floor_dbsm=-60.0):
    """Converte RCS de m² para dBsm (decibéis relativos a 1 m²).

    Os nulos da RCS valem zero, e log10(0) = -inf. Por isso o resultado
    é limitado por baixo em `floor_dbsm`, para o gráfico não quebrar.
    """
    sigma = np.asarray(sigma_m2, dtype=float)
    floor_linear = 10.0 ** (floor_dbsm / 10.0)
    return 10.0 * np.log10(np.maximum(sigma, floor_linear))
