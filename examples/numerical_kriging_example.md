# Numerical Kriging Example — Full Hand Calculation

---

## Setup

3 gold drill holes. Predict grade at s₀ = (2, 2).

| Sample | x | y | Grade (g/t) |
|---|---|---|---|
| s₁ | 0 | 0 | 2.0 |
| s₂ | 4 | 0 | 6.0 |
| s₃ | 0 | 4 | 4.0 |

**Prediction point:** s₀ = (2, 2)

**Variogram:** Spherical, nugget c₀=0, sill c=10, range a=6

```
γ(h) = 10·[3h/12 - h³/432]   for h ≤ 6
γ(h) = 10                      for h > 6
```

---

## Step 1 — Compute All Distances

Between samples:
```
h(s₁,s₂) = √[(4-0)²+(0-0)²] = √16      = 4.000
h(s₁,s₃) = √[(0-0)²+(4-0)²] = √16      = 4.000
h(s₂,s₃) = √[(4-0)²+(0-4)²] = √32      = 5.657
h(sᵢ,sᵢ) = 0
```

From samples to s₀=(2,2):
```
h(s₁,s₀) = √[(2-0)²+(2-0)²] = √8  = 2.828
h(s₂,s₀) = √[(2-4)²+(2-0)²] = √8  = 2.828
h(s₃,s₀) = √[(2-0)²+(2-4)²] = √8  = 2.828
```

All three samples are equidistant from s₀. This gives equal weights by symmetry.

---

## Step 2 — Compute Variogram Values

Using γ(h) = 10·[3h/12 - h³/432]:

```
γ(0)     = 0
γ(4.000) = 10·[12/12 - 64/432]   = 10·[1.000 - 0.148] = 8.519
γ(5.657) = 10·[16.97/12 - 181/432] = 10·[1.414 - 0.420] = 9.943
γ(2.828) = 10·[8.485/12 - 22.6/432] = 10·[0.707 - 0.052] = 6.549
```

---

## Step 3 — Build the Kriging Matrix

```
         s₁      s₂      s₃     1
s₁  [ 0.000   8.519   8.519   1 ] [ w₁ ]   [ 6.549 ]
s₂  [ 8.519   0.000   9.943   1 ] [ w₂ ] = [ 6.549 ]
s₃  [ 8.519   9.943   0.000   1 ] [ w₃ ]   [ 6.549 ]
 1  [ 1.000   1.000   1.000   0 ] [ ℓ  ]   [ 1.000 ]
```

---

## Step 4 — Solve

By symmetry (all γ(sᵢ,s₀) are equal, all off-diagonal Γᵢⱼ are not all equal but s₀ is symmetric):

```
w₁ = w₂ = w₃ = 1/3
```

Verify unbiasedness: 1/3 + 1/3 + 1/3 = 1 ✓

Back-substitute to find ℓ (from row 1):
```
0·(1/3) + 8.519·(1/3) + 8.519·(1/3) + ℓ = 6.549
(8.519 + 8.519)/3 + ℓ = 6.549
5.679 + ℓ = 6.549
ℓ = 0.870
```

---

## Step 5 — Prediction

```
Ẑ(s₀) = w₁·Z(s₁) + w₂·Z(s₂) + w₃·Z(s₃)
       = (1/3)·2 + (1/3)·6 + (1/3)·4
       = (2 + 6 + 4) / 3
       = 12 / 3
       = 4.0 g/t
```

---

## Step 6 — Kriging Variance

```
σ²_K = wᵀγ + ℓ
     = (1/3)·6.549 + (1/3)·6.549 + (1/3)·6.549 + 0.870
     = 6.549 + 0.870
     = 7.419 (g/t)²

σ_K  = √7.419 = 2.724 g/t
```

**Decomposition check:**
```
σ²_K = Var(Z) - Var(Ẑ)
7.419 = 10.0 - Var(Ẑ)
Var(Ẑ) = 2.581 (g/t)²
```

**95% Prediction Interval:**
```
Ẑ ± 1.96·σ_K = 4.0 ± 1.96·2.724
              = 4.0 ± 5.34
              = [-1.34, 9.34] g/t
```

---

## Step 7 — Kriging Gain

```
g(s₀) = [Var(Z) - σ²_K] / Var(Z) × 100%
       = [10.0 - 7.419] / 10.0 × 100%
       = 2.581 / 10.0 × 100%
       = 25.8%
```

Only 25.8% of uncertainty resolved — because s₀ is fairly far from all samples (distance 2.83, range 6).

---

## Summary

| Quantity | Value |
|---|---|
| Weights | w₁=w₂=w₃ = 1/3 (equal, by symmetry) |
| Lagrange multiplier ℓ | 0.870 |
| Prediction Ẑ(s₀) | **4.0 g/t** |
| Kriging variance σ²_K | **7.42 (g/t)²** |
| Kriging std dev σ_K | **2.72 g/t** |
| 95% interval | [-1.34, 9.34] g/t |
| Kriging gain | 25.8% |

---

## Key Insight

If s₀ were moved to (0.1, 0.1) — very close to s₁:
- h(s₁,s₀) ≈ 0.14 → γ ≈ 0.35 (very small)
- h(s₂,s₀) ≈ 3.99 → γ ≈ 8.50 (large)
- h(s₃,s₀) ≈ 3.99 → γ ≈ 8.50 (large)

Result: w₁ >> w₂ ≈ w₃ — most weight goes to the nearest sample.

**The rule: small variogram between sample and prediction point → high weight.**

---

