# Proof: γ(h) = C(0) - C(h)
### Step-by-step derivation | TU Bergakademie Freiberg

---

## What we want to show

Given the variogram definition and the covariance function under second-order stationarity, show that:

```
γ(h) = C(0) - C(h)
```

---

## What we are given

**Variogram definition:**
```
γ(h) = ½ E[(Z(x) - Z(x+h))²]
```

**Covariance at lag h (under stationarity):**
```
C(h) = Cov(Z(x), Z(x+h)) = E[(Z(x)-m)(Z(x+h)-m)]
```

**Covariance at lag zero (= variance):**
```
C(0) = Var(Z(x)) = E[(Z(x)-m)²]
```

Where m = E[Z(x)] = constant mean (from stationarity assumption).

---

## Step 1 — Expand the square inside γ(h)

```
γ(h) = ½ E[(Z(x) - Z(x+h))²]

     = ½ E[Z(x)² - 2·Z(x)·Z(x+h) + Z(x+h)²]

     = ½ [E[Z(x)²]  -  2·E[Z(x)Z(x+h)]  +  E[Z(x+h)²]]
```

We now handle each of the three terms separately.

---

## Step 2 — Handle E[Z(x)²] and E[Z(x+h)²]

Use the identity: `E[Z²] = Var(Z) + (E[Z])² = C(0) + m²`

Under stationarity, the variance is the same everywhere:
```
E[Z(x)²]   = C(0) + m²
E[Z(x+h)²] = C(0) + m²
```

So:
```
E[Z(x)²] + E[Z(x+h)²] = 2·C(0) + 2m²
```

---

## Step 3 — Handle E[Z(x)·Z(x+h)]

Expand the covariance definition:
```
C(h) = E[(Z(x)-m)(Z(x+h)-m)]
     = E[Z(x)·Z(x+h)] - m·E[Z(x+h)] - m·E[Z(x)] + m²
     = E[Z(x)·Z(x+h)] - m² - m² + m²
     = E[Z(x)·Z(x+h)] - m²
```

Rearranging:
```
E[Z(x)·Z(x+h)] = C(h) + m²
```

---

## Step 4 — Substitute everything back

```
γ(h) = ½ [E[Z(x)²] + E[Z(x+h)²]  -  2·E[Z(x)Z(x+h)]]

     = ½ [(2·C(0) + 2m²)  -  2·(C(h) + m²)]

     = ½ [2·C(0) + 2m² - 2·C(h) - 2m²]

     = ½ · 2 · [C(0) - C(h)]

     = C(0) - C(h)   ✓
```

The m² terms cancel exactly. This is why the proof works so cleanly.

---

## What this result means

| Situation | C(h) value | γ(h) value | Interpretation |
|---|---|---|---|
| h = 0 | C(0) = Var(Z) | 0 | Same point — no difference |
| h small | C(h) ≈ C(0) | γ(h) ≈ 0 | Nearby points very similar |
| h = range | C(h) = 0 | γ(h) = C(0) = sill | Beyond range — no correlation |
| h → ∞ | C(h) → 0 | γ(h) → C(0) = sill | Completely unrelated |

**The variogram and covariance function are mirror images of each other:**
- As correlation C(h) decreases with distance → γ(h) increases
- The sill of the variogram = C(0) = Var(Z)
- The range of the variogram = the range of C(h)

---

## Why this matters for Kriging

The Kriging system uses the variogram matrix Γ and vector γ. This proof shows that everything in the Kriging system could equivalently be expressed in terms of the covariance function C(h). In practice the variogram is preferred because:
1. It can be estimated without knowing the mean m
2. It applies under the weaker intrinsic hypothesis (not requiring finite variance)
3. It is more robust to non-stationarity

---

