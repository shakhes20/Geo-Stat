# Point Process Cheatsheet

---

## Definition
A point process is a random countable set of locations:
```
N = {s₁, s₂, ...} ⊂ ℝ²
```

## Intensity Function
```
λ(s) = lim E[N(ds)] / |ds|
```
Expected number of points per unit area at s.

---

## Five Process Types

| Process | g(h) | L(h) | Key property | Example |
|---|---|---|---|---|
| Poisson (CSR) | = 1 | = 0 | Complete independence | Random fractures |
| Inhomogeneous Poisson | = 1 | = 0 | λ(s) varies, still independent | Deposits near fault |
| Cox (doubly stochastic) | > 1 smooth | > 0 | λ(s) is random field | Deposit density field |
| Cluster (Matérn) | >> 1 for h<r | > 0 spike | Parent-child structure | Ore shoots from fault |
| Hardcore (SSI) | = 0 for h<r | < 0 | Minimum distance r | Drill grid |

---

## Structure Functions

### K-function
```
K(h) = E[extra points within h of typical point] / λ
Poisson: K(h) = πh²
```

### L-function (normalised)
```
L(h) = √(K(h)/π) - h
Poisson: L(h) = 0
Clustered: L(h) > 0
Regular: L(h) < 0
```

### Pair correlation g(h)
```
g(h) = K'(h) / (2πh)
Poisson: g(h) = 1
Clustered: g(h) > 1 for small h
Regular: g(h) < 1 for small h
```

---

## Simulation Envelopes (Model Testing)
1. Fit model, estimate λ
2. Simulate 999 realisations
3. Compute 2.5% and 97.5% quantiles of L(h)
4. Plot band around theoretical curve
5. Observed outside band → reject model

**Pointwise:** 5% at each h separately  
**Global (joint):** 5% chance of leaving anywhere — more conservative

---

## Marked Point Processes

Each point carries a value (mark):
```
{(s₁,m₁), (s₂,m₂), ..., (sₙ,mₙ)}
```

### Mark Variogram (continuous marks)
```
γₘ(h) = ½ E[(m(s) - m(s+h))²]
```
This IS the geostatistical variogram.

### Cross-functions (discrete marks)
```
G_AB(r): P(nearest B-neighbour of A-point is within r)
G_AB > Poisson → attraction between groups
G_AB < Poisson → repulsion between groups
```

---

## The Grand Connection
```
Geostatistics = Marked Point Process
  where:
  {sᵢ}     = point process (sample locations)
  {Z(sᵢ)} = marks (grade values)
  γ(h)     = mark variogram
  Kriging  = optimal mark predictor
  Pref. sampling = point process depends on marks
```

---

## Decision Tree
```
L(h) = 0  →  Poisson (CSR)
L(h) > 0  →  Cox or Cluster process
L(h) < 0  →  Hardcore process
λ varies   →  Inhomogeneous Poisson or Cox
```
