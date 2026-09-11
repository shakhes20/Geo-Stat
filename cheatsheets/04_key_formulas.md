# 📋 Key Formulas — One Page Reference
### Geostatistics + Statistical Analysis of Systems | TU Freiberg 2026

---

## VARIOGRAM

```
Definition:      γ(h) = ½ E[(Z(s) - Z(s+h))²]
Cov relation:    γ(h) = C(0) - C(h)
Spherical:       γ(h) = c₀ + c[3h/2a - h³/2a³]   h ≤ a
                 γ(h) = c₀ + c                      h > a
Exponential:     γ(h) = c₀ + c[1 - exp(-h/a)]
Gaussian:        γ(h) = c₀ + c[1 - exp(-h²/a²)]
```

## ORDINARY KRIGING

```
Estimator:       Ẑ(s₀) = Σᵢ wᵢ Z(sᵢ)
Unbiasedness:    Σwᵢ = 1
System:          [Γ  1 ][w] = [γ  ]
                 [1ᵀ 0 ][ℓ]   [1  ]
Solution:        [w;ℓ] = [Γ 1; 1ᵀ 0]⁻¹ [γ;1]
Prediction:      Ẑ(s₀) = wᵀ z
Variance:        σ²_K = wᵀγ + ℓ = Var(Z) - Var(Ẑ)
Gain:            g(s) = [Var(Z) - σ²_K] / Var(Z) × 100%
Interval:        Ẑ ± 1.96·σ_K   (95%)
```

## UNIVERSAL KRIGING

```
Model:           Z(s) = m(s) + ε(s) = Σaₖfₖ(s) + ε(s)
System:          [Γ  F ][w] = [γ    ]
                 [Fᵀ 0 ][ℓ]   [f(s₀)]
Linear trend F:  F = [1 x₁ y₁; 1 x₂ y₂; ...; 1 xₙ yₙ]
Constraint:      Σwᵢfₖ(sᵢ) = fₖ(s₀)  for k=0,...,K
```

## DECLUSTERING

```
Voronoi weight:  wᵢ = Aᵢ / ΣAⱼ
Cell weight:     wᵢ = 1 / (nc × nᵢ)
Declus mean:     Z̄ = Σᵢ wᵢ Z(sᵢ)
```

## POINT PROCESSES

```
Intensity:       λ(s) = lim E[N(ds)] / |ds|
Poisson count:   N(A) ~ Poisson(λ·|A|)
K-function:      K(h) = E[extra pts within h of typical pt] / λ
Poisson K:       K(h) = πh²
L-function:      L(h) = √(K(h)/π) - h    [Poisson: L=0]
Pair corr:       g(h) = K'(h) / (2πh)    [Poisson: g=1]

g(h) > 1 at small h → CLUSTERING
g(h) < 1 at small h → REGULARITY
g(h) = 1 everywhere → POISSON (CSR)
```

## MARKED POINT PROCESSES

```
Mark variogram:  γₘ(h) = ½ E[(m(s) - m(s+h))²]
Cross-K:         K_AB(r) = E[# B-pts within r of typical A] / λ_B
G_AB > Poisson → attraction between groups
G_AB < Poisson → repulsion between groups
```

## PROOF: γ(h) = C(0) - C(h)

```
1. γ(h) = ½ E[(Z(x)-Z(x+h))²]
2.      = ½ E[Z(x)² - 2Z(x)Z(x+h) + Z(x+h)²]
3.      = ½ [2Var(Z) + 2m² - 2(C(h)+m²)]
4.      = Var(Z) - C(h) = C(0) - C(h)  ✓
```

## PROCESS TYPES QUICK REFERENCE

| Process | g(h) behaviour | K(h) | Example |
|---|---|---|---|
| Poisson | g=1 everywhere | πh² | Random fractures |
| Inhomogeneous Poisson | g=1 but λ varies | λ-dependent | Deposits near fault |
| Cox | g>1, smooth rise | >πh² | Deposit fields |
| Cluster (Matérn) | g>>1 for h<r | >>πh² | Ore shoots from fault |
| Hardcore | g=0 for h<r | <πh² | Drill grid |
| Gibbs | Flexible φ(s,t) | Flexible | General interaction |

## DECISION TREE

```
KRIGING CHOICE:
  Variogram reaches sill? YES → OK   NO → UK
  UK trend: linear → f={1,x,y}   quadratic → f={1,x,y,x²,xy,y²}

POINT PROCESS CHOICE:
  L(h)=0    → Poisson
  L(h)>0    → Cox or Cluster
  L(h)<0    → Hardcore
  λ varies  → Inhomogeneous/Cox

DECLUSTERING NEEDED?
  Samples cluster in high-grade? → YES → decluster
```

---
