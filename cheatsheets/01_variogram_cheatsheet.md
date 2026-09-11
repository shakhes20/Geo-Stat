# Variogram Cheatsheet

---

## Definition
```
γ(h) = ½ E[(Z(s) - Z(s+h))²]
```

## Key Identity
```
γ(h) = C(0) - C(h)
```

## Parameters
| Parameter | Symbol | At this value... |
|---|---|---|
| Nugget | c₀ | γ(0⁺) — jump at origin |
| Sill | c₀+c | γ(h) flattens here |
| Range | a | γ(a) = sill — no correlation beyond |

## Three Models

### Spherical
```
γ(h) = c₀ + c·[1.5·h/a - 0.5·(h/a)³]  if h ≤ a
γ(h) = c₀ + c                            if h > a
```
Reaches sill exactly at a. Linear at origin. Most used in mining.

### Exponential
```
γ(h) = c₀ + c·[1 - exp(-h/a)]
```
Never fully reaches sill. Practical range ≈ 3a. More gradual.

### Gaussian
```
γ(h) = c₀ + c·[1 - exp(-h²/a²)]
```
Parabolic at origin — very smooth fields.

## Experimental Variogram
```
γ̂(h) = [1/(2·N(h))] · Σ [Z(sᵢ) - Z(sⱼ)]²
```
where N(h) = number of pairs separated by lag h.

## Reading a Variogram
```
γ(h)
sill ─────────────────────────────
     |          ___________________
     |        /
     |      /
nug  |____/
     |___________________________
     0        range              h
     ↑                ↑
 nugget effect    spatial correlation
 (no structure)   dies out here
```

## Decision: Which model?
- Variogram reaches sill → OK (stationary mean)
- Variogram keeps rising → trend → UK
- Large nugget → noisy data, nearby samples less trusted
- Long range → distant samples still get weight
