"""Noise floor of the monthly-deaths WAPE: the WAPE that a PERFECT model would still show, because deaths are
counts. Draws n series O* ~ Poisson(O_model) and returns the mean (and 99th percentile) of WAPE(O*, O_model).
A model whose WAPE is within the floor cannot be improved on the deaths series. Defined for deaths only.

    from noise_floor import floor; floor(O_model, n=2000, seed=1)"""
import numpy as np
def wape(y, yh): return float(np.abs(y - yh).sum() / max(y.sum(), 1))
def floor(O_model, n=2000, seed=1):
    lam = np.clip(np.asarray(O_model, float), 1e-9, None); rng = np.random.default_rng(seed)
    w = np.array([wape(rng.poisson(lam).astype(float), lam) for _ in range(n)])
    return dict(mean=100 * w.mean(), sd=100 * w.std(), q99=100 * np.quantile(w, .99))
