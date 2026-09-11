# Kriging Cheatsheet — OK and UK

---

## Ordinary Kriging (OK)

**Model:** E[Z(s)] = μ (constant unknown mean)

**Estimator:**
```
Ẑ(s₀) = Σᵢ wᵢ Z(sᵢ)
```

**System:**
```
[Γ  1 ][w] = [γ  ]
[1ᵀ 0 ][ℓ]   [1  ]
```

**Γᵢⱼ** = γ(sᵢ,sⱼ)  ← variogram between sample pairs  
**γᵢ**  = γ(sᵢ,s₀)  ← variogram from sample to prediction  
**ℓ**   = Lagrange multiplier  

**Constraint:** Σwᵢ = 1 (unbiasedness)

**Prediction + variance:**
```
Ẑ(s₀)  = wᵀ z
σ²_K    = wᵀ γ + ℓ = Var(Z) - Var(Ẑ)
95% PI  = Ẑ ± 1.96·σ_K
Gain    = [Var(Z) - σ²_K] / Var(Z) × 100%
```

---

## Universal Kriging (UK)

**Model:** E[Z(s)] = Σaₖ fₖ(s) (trend)  
**Residual:** ε(s) = Z(s) - m(s) is stationary

**Basis functions:**
```
No trend  → f₀ = 1                         (= OK)
Linear    → f₀=1, f₁=x, f₂=y
Quadratic → f₀=1, f₁=x, f₂=y, f₃=x², f₄=xy, f₅=y²
```

**F matrix (n × K+1):**
```
F = [f₀(s₁) f₁(s₁) ... fₖ(s₁)]
    [f₀(s₂) f₁(s₂) ... fₖ(s₂)]
    [  ...                    ]
    [f₀(sₙ) f₁(sₙ) ... fₖ(sₙ)]
```

**System:**
```
[Γ  F ][w] = [γ    ]
[Fᵀ 0 ][ℓ]   [f(s₀)]
```

**Constraints:** Σwᵢ fₖ(sᵢ) = fₖ(s₀) for all k

---

## OK vs UK — Quick Reference

| Feature | OK | UK |
|---|---|---|
| Mean | Constant μ | Trend m(s) |
| Use when | Variogram has sill | Variogram keeps rising |
| Constraint | Σwᵢ=1 | K+1 constraints |
| Matrix | (n+1)²  | (n+K+1)² |
| Weights | Positive | Can be negative |
| Variogram | Of Z(s) | Of residuals ε(s) |

---

## Decision Tree
```
Variogram reaches sill?
  YES  →  Ordinary Kriging
  NO   →  trend exists  →  Universal Kriging
              |
              ├── linear drift  →  F = [1, x, y]
              └── curved drift  →  F = [1, x, y, x², xy, y²]
```

## Key Properties
- BLUE: Best Linear Unbiased Estimator
- σ²_K independent of actual data values z
- σ²_K = 0 at sample locations (exact interpolation)
- UK weights can be negative — needed for trend extrapolation
- OK is special case of UK with K=0
