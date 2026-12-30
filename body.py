"""G1 - Corpo rígido e hidrostática. Contrato v1.2.0."""
from __future__ import annotations
import numpy as np
from proa.types import quat_to_euler
from proa.params import weight, buoyancy

IMPLEMENTED = True


def rigid_body_mass(p: dict) -> np.ndarray:
    """Matriz de massa 6x6 com a inércia de uma caixa homogênea."""
    m = p["mass"]
    g = p["geometry"]
    L, W, H = g["length"], g["width"], g["height"]

    Ixx = m / 12 * (W**2 + H**2)
    Iyy = m / 12 * (L**2 + H**2)
    Izz = m / 12 * (L**2 + W**2)

    M = np.zeros((6, 6))
    M[0:3, 0:3] = m * np.eye(3)
    M[3:6, 3:6] = np.diag([Ixx, Iyy, Izz])
    return M


def restoring_g(eta: np.ndarray, p: dict) -> np.ndarray:
    """Termo hidrostático g(eta) de peso e empuxo, conforme o notebook."""
    W_ = weight(p)
    B = buoyancy(p)
    xg, yg, zg = p["r_g"]
    xb, yb, zb = p["r_b"]

    phi, theta, psi = quat_to_euler(eta[3:7])
    cphi, sphi = np.cos(phi), np.sin(phi)
    cth, sth = np.cos(theta), np.sin(theta)

    g = np.zeros(6)
    g[0] = (W_ - B) * sth
    g[1] = -(W_ - B) * cth * sphi
    g[2] = -(W_ - B) * cth * cphi
    g[3] = -(yg * W_ - yb * B) * cth * cphi + (zg * W_ - zb * B) * cth * sphi
    g[4] = (zg * W_ - zb * B) * sth + (xg * W_ - xb * B) * cth * cphi
    g[5] = -(xg * W_ - xb * B) * cth * sphi - (yg * W_ - yb * B) * sth
    return g
