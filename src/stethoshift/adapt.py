import numpy as np
from scipy.special import expit, xlogy
from scipy.optimize import minimize
from sklearn.covariance import LedoitWolf


def objective(w, x, y, prior, strength):
    z = x @ w
    delta = w - prior
    return np.mean(np.logaddexp(0, z) - y * z) + strength * delta @ delta, x.T @ (
        expit(z) - y
    ) / len(y) + 2 * strength * delta


def fit(x, y, prior=None, strength=0.04):
    # Last coordinate is an intercept, penalized toward its source value too.
    if not len(y) or strength <= 0:
        raise ValueError("no training subjects or invalid penalty")
    start = np.zeros(x.shape[-1]) if prior is None else prior
    result = minimize(
        objective, start, args=(x, y, start, strength), method="L-BFGS-B", jac=True
    )
    if not result.success:
        raise RuntimeError(result.message)
    return result.x


def scores(x, w, ensemble, cov):
    z = x @ w
    p = expit(z)
    return dict(
        confidence=np.minimum(p, 1 - p),
        entropy=-xlogy(p, p) - xlogy(1 - p, 1 - p),
        energy=-np.logaddexp(z / 2, -z / 2),
        disagreement=expit(x @ ensemble.T).std(1),
        mahalanobis=cov.mahalanobis(x[:, :-1]),
    )


def detectors(x, y, w, seed):
    rng = np.random.default_rng(seed)
    heads = [w]
    for _ in range(2):
        idx = rng.choice(len(x), len(x))
        heads.append(fit(x[idx], y[idx]))
    cov = LedoitWolf().fit(x[:, :-1])
    return lambda z: scores(z, w, np.stack(heads), cov)
