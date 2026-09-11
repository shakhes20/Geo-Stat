# Complete Geostatistics Study Guide
### TU Bergakademie Freiberg | MDRS Programme | 2025/2026

---

# CHAPTER 1 — FOUNDATIONS: STATIONARITY & ERGODICITY

## The Core Problem

In geostatistics you have **ONE realisation** of a spatial random field. You drilled one deposit, got one set of values. Yet statistics needs many observations to estimate mean, variance, and covariance reliably.

**How do you do statistics with just one dataset?**

Answer: two assumptions — **Stationarity** and **Ergodicity** — together make it possible.

---

## Stationarity

**Definition:** The statistical rules do not change with location.

Second-order (weak) stationarity requires:

1. **Constant mean:** `E[Z(s)] = μ` for all s
2. **Finite variance:** `Var(Z(s)) = σ² < ∞` for all s
3. **Covariance depends only on lag h:** `Cov(Z(s), Z(s+h)) = C(h)` for all s

**What stationarity does NOT mean:** the field is constant. Grades still vary — the rules governing that variation are just spatially uniform.

> **Example:** A gold deposit can have high grades in the east and low grades in the west and still be stationary, as long as the variogram shape is the same everywhere.

> ⚠️ If the mean drifts across the domain → non-stationary → use Universal Kriging.

---

## Ergodicity

**Definition:** Spatial averages equal statistical averages.

```
(1/|A|) ∫_A Z(s) ds  →  E[Z(s)] = μ   as |A| → ∞
```

**In plain English:** if you average Z(s) over a large enough area, you get the same result as averaging over infinitely many parallel realisations of the field.

> **River analogy:** Stationarity = the river has the same character everywhere along it. Ergodicity = measuring depth at enough points along THIS river gives the same answer as measuring thousands of different rivers.

---

## Stationarity vs Ergodicity — Side by Side

| Property | Stationarity | Ergodicity |
|---|---|---|
| What it says | Statistical rules are location-invariant | One realisation contains full information |
| What it enables | Estimating C(h) and γ(h) from data | Using spatial averages as estimates |
| What breaks it | Trends, non-constant mean | Strong long-range dependence |
| Consequence if violated | Variogram biased, Kriging wrong | Mean and variance estimates biased |

---

# CHAPTER 2 — THE VARIOGRAM

## Definition

```
γ(h) = (1/2) E[(Z(s) - Z(s+h))²]
```

The variogram measures the **average squared difference** between two locations separated by distance h.

- h = 0: γ(0) = 0 — same point, no difference
- h small: γ(h) small — nearby points are similar  
- h large: γ(h) → sill — far points are unrelated

---

## Key Proof: γ(h) = C(0) - C(h)

**Step 1 — Expand the square:**
```
γ(h) = (1/2) E[Z(x)² - 2Z(x)Z(x+h) + Z(x+h)²]
```

**Step 2 — Use E[Z²] = Var(Z) + m² under stationarity:**
```
E[Z(x)²] + E[Z(x+h)²] = 2·Var(Z) + 2m²
```

**Step 3 — Express middle term via covariance:**
```
E[Z(x)Z(x+h)] = C(h) + m²
```

**Step 4 — Combine and cancel m²:**
```
γ(h) = (1/2)[2·Var(Z) + 2m² - 2C(h) - 2m²]
     = C(0) - C(h)   ✓
```

> ★ This proof is exam-ready. The key move is expressing E[ZZ] in terms of C(h).

---

## Variogram Parameters

| Parameter | Symbol | Meaning |
|---|---|---|
| Nugget | c₀ | Variance at h→0 (measurement error + micro-variability) |
| Sill | c₀+c | Total variance = Var(Z(s)) |
| Range | a | Distance beyond which there is no correlation |

---

## Variogram Models

### Spherical
```
γ(h) = c₀ + c · [3h/(2a) - h³/(2a³)]   for h ≤ a
γ(h) = c₀ + c                             for h > a
```
Reaches sill exactly at range a. Most common in mining.

### Exponential
```
γ(h) = c₀ + c · [1 - exp(-h/a)]
```
Never fully reaches sill — asymptotic. Practical range ≈ 3a.

### Gaussian
```
γ(h) = c₀ + c · [1 - exp(-h²/a²)]
```
Parabolic rise at origin — very smooth phenomena.

| Model | Reaches sill? | Behaviour at origin | Best for |
|---|---|---|---|
| Spherical | Yes, at h=a | Linear rise | Most geological data |
| Exponential | No (asymptotic) | Linear rise | Soil, environmental |
| Gaussian | No (asymptotic) | Parabolic | Smooth physical fields |

---

# CHAPTER 3 — ORDINARY KRIGING (OK)

## The Estimator

```
Ẑ(s₀) = Σᵢ wᵢ Z(sᵢ)
```

A weighted average of all known values. Weights wᵢ must be chosen optimally.

---

## Two Requirements

### Unbiasedness
```
E[Ẑ(s₀) - Z(s₀)] = 0   ⟹   Σwᵢ = 1
```

**Why Σwᵢ=1?** Substitute estimator → use E[Z(s)]=μ everywhere → cancel μ → weights must sum to 1. If they summed to 1.5 you would systematically overestimate.

### Minimum Variance
```
E[(Ẑ(s₀) - Z(s₀))²]  →  minimize
```
Among all linear unbiased estimators, pick the smallest prediction error. This is the **BLUE** property.

---

## The Kriging System (Matrix Form)

```
[ Γ   1 ] [ w ]   [ γ ]
[ 1ᵀ  0 ] [ ℓ ] = [ 1 ]
```

Where:
- **Γ** = n×n matrix: Γᵢⱼ = γ(sᵢ,sⱼ) — variogram between all sample pairs
- **γ** = n×1 vector: γᵢ = γ(sᵢ,s₀) — variogram from each sample to prediction point
- **w** = n×1 weights to solve for
- **ℓ** = Lagrange multiplier
- **1** = column vector of ones

**Solution:**
```
[w; ℓ] = [Γ 1; 1ᵀ 0]⁻¹ · [γ; 1]
```

---

## Prediction and Error

```
Ẑ(s₀) = wᵀ z
σ²_K(s₀) = wᵀ γ + ℓ
```

**Decomposition:**
```
σ²_K = Var(Z(s)) - Var(Ẑ(s))
     = initial ignorance - what we learned
```

> ⚠️ **Critical property:** σ²_K depends ONLY on sample locations, NOT on the actual values z. You can compute the error map BEFORE drilling.

---

## Complete Numerical Example

**Setup:** 3 drill holes, predict at s₀=(2,2).  
**Variogram:** Spherical, nugget=0, sill=10, range=6.

| Sample | Location | Grade (g/t) | Distance to s₀ | γ(h to s₀) |
|---|---|---|---|---|
| s₁ | (0,0) | 2 | 2.83 | 6.55 |
| s₂ | (4,0) | 6 | 2.83 | 6.55 |
| s₃ | (0,4) | 4 | 2.83 | 6.55 |

s₀ is equidistant from all → w₁=w₂=w₃=1/3 (by symmetry)

```
Ẑ(s₀) = (1/3)(2) + (1/3)(6) + (1/3)(4) = 4.0 g/t
σ²_K  = 6.55 + 0.87 = 7.42 (g/t)²  →  σ_K = 2.72 g/t
95% interval: 4.0 ± 2×2.72 = [-1.44, 9.44] g/t
```

> ★ Key insight: small γ(sᵢ,s₀) → high correlation → high weight.

---

## Kriging Gain

```
g(s) = [Var(Z) - σ²_K(s)] / Var(Z)  ×  100%
```
- g = 0%: no information gained (far from samples)
- g = 100%: value known exactly (at a sample point)

---

# CHAPTER 4 — UNIVERSAL KRIGING (UK)

## When Does OK Fail?

OK assumes E[Z(s)] = μ = constant. If data has a spatial trend, the variogram never reaches a sill. Predictions are biased away from the data.

> **Example:** Grades 1,3,5,7 at x=0,2,4,6. OK predicts ~5 at x=8. UK correctly predicts ~9.

---

## The UK Model

```
Z(s) = m(s) + ε(s)
```
- **m(s)** = deterministic trend = Σ aₖ fₖ(s)
- **ε(s)** = stationary residual with variogram γ(h)
- **aₖ** = unknown coefficients estimated as part of the system

---

## Choosing Basis Functions

| What you see | Model | Basis functions |
|---|---|---|
| No trend | Ordinary Kriging | f₀ = 1 |
| Linear drift | UK linear | f₀=1, f₁=x, f₂=y |
| Curved trend | UK quadratic | f₀=1, f₁=x, f₂=y, f₃=x², f₄=xy, f₅=y² |

---

## The UK System

```
[ Γ   F ] [ w ]   [ γ     ]
[ Fᵀ  0 ] [ ℓ ] = [ f(s₀) ]
```

F = n×(K+1) matrix of basis functions at all sample locations:
```
F = [1  x₁  y₁]
    [1  x₂  y₂]   (linear trend)
    [1  xₙ  yₙ]
```

---

## OK vs UK Comparison

| Feature | Ordinary Kriging | Universal Kriging |
|---|---|---|
| Mean assumption | E[Z(s)] = μ constant | E[Z(s)] = Σaₖfₖ(s) trend |
| When to use | No visible trend | Clear drift in data |
| Constraint | Σwᵢ = 1 | Σwᵢfₖ(sᵢ) = fₖ(s₀) for all k |
| Matrix size | (n+1)×(n+1) | (n+K+1)×(n+K+1) |
| Variogram of | Z(s) directly | Residuals ε(s) |
| Weights | Always positive | Can be negative |
| Reduces to OK when | — | K=0, f₀=1 |

> ★ UK weights can be NEGATIVE — needed for extrapolation along a trend. Not a bug.

---

# CHAPTER 5 — PREFERENTIAL SAMPLING & DECLUSTERING

## The Problem

In mining, more holes are drilled where high grades are expected. High-grade areas are overrepresented. A naive average is heavily biased upward.

```
P(s is sampled) ∝ Z(s)   →   sampling depends on value
```

This violates ergodicity.

> **Example:** 8 drill holes — 2 in low-grade zone (70% of area, grade≈2 g/t), 6 in high-grade zone (30% of area, grade≈8 g/t).  
> Naive mean = 6.5 g/t. True area-weighted mean = 3.8 g/t. **Error = +71%.**

---

## Voronoi (Polygonal) Declustering

Each sample gets the area of its Voronoi cell. Weight = cell area / total area.

```
wᵢ = Aᵢ / Σⱼ Aⱼ
Declustered mean: Z̄ = Σᵢ wᵢ Z(sᵢ)
```

- Dense clusters → small cell → low weight
- Isolated samples → large cell → high weight

**Result in the example:**
```
w(low-grade) = 3.5/10 = 0.35 each
w(high-grade) = 0.5/10 = 0.05 each
Declustered mean = 0.35×2.1 + 0.35×1.9 + 6×0.05×8 = 3.80 g/t ✓
```

---

## Cell Declustering

Overlay a regular grid. Weight per sample:
```
wᵢ = 1 / (nc × nᵢ)
```
where nc = occupied cells, nᵢ = samples in same cell as i.

---

## Effect on the Variogram

Declustering also corrects the variogram. Each pair (sᵢ,sⱼ) gets weight wᵢ×wⱼ. Clustered pairs get very low combined weight. The corrected variogram represents the full deposit, not just the drilled zones.

---

# CHAPTER 6 — POINT PROCESSES

## Definition

In geostatistics, measurement locations are fixed. In a point process, **the locations themselves are random**.

```
N = {s₁, s₂, s₃, ...} ⊂ ℝ²   (random countable set of points)
```

## Intensity Function

```
λ(s) = lim_{|ds|→0} E[N(ds)] / |ds|
```
Expected number of points per unit area at location s.

---

## The Five Process Types

### 1. Homogeneous Poisson (CSR — Baseline)

```
N(A) ~ Poisson(λ·|A|)
```
Complete independence. Null model. K(h)=πh², g(h)=1, L(h)=0.

> Example: Random background fractures. Baseline against which all others are tested.

### 2. Inhomogeneous Poisson

λ(s) varies with location but points remain independent. Clustering is due to environment, not attraction.

> Example: More ore deposits near faults.

### 3. Cox Process (Doubly Stochastic)

λ(s) is itself a random field. Two levels of randomness:
1. Generate the random field λ(s)
2. Conditional on λ(s), generate Poisson points

λ(s) is modelled exactly like Z(s) in geostatistics — with a variogram, mean, range. **You can Krige λ(s).**

> Example: Ore deposit density driven by unknown geological field.

### 4. Cluster Processes (Attraction)

Parents generate visible children:
- **Poisson cluster:** parents Poisson(λₑ), children ~ N(0,σ²) around parent
- **Matérn cluster:** children uniform within radius r of parent

```
g(h) >> 1 for small h
```

> Example: Fault (parent) → ore shoots (children) nearby.

### 5. Hardcore Processes (Repulsion)

No two points closer than minimum distance r.
- **Hard-core:** g(h) = 0 for h < r
- **SSI (Sequential Spatial Inhibition):** place points one by one, reject if too close
- **Strauss:** Metropolis-Hastings based simulation

```
g(h) = 0 for h < r,  slightly > 1 for h just above r
```

> Example: Systematic drill grid. Trees competing for root space.

### 6. Gibbs Process (General Interaction)

```
dP_G(X)/dP_Po(X) ∝ exp(Σ_{s∈X} Σ_{t∈X} φ(s,t))
```

φ(s,t) = interaction potential. Negative = repulsion. Positive = attraction. Most flexible model.

---

## Structure Functions: K, L, g

| Function | Poisson value | Clustered | Regular |
|---|---|---|---|
| K(h) | πh² | > πh² | < πh² |
| L(h) = √(K(h)/π) - h | 0 | > 0 | < 0 |
| g(h) = K'(h)/(2πh) | 1 | > 1 (small h) | < 1 (small h) |

---

## Simulation Envelopes (Model Testing)

1. Fit model, estimate λ
2. Simulate 999 realisations
3. Compute 2.5% and 97.5% quantiles of L(h) at each h
4. Plot grey band + observed L(h)
5. Observed outside band → reject model

- **Pointwise:** 5% chance of leaving at each h separately
- **Global (joint):** 5% chance of leaving anywhere — more conservative

---

# CHAPTER 7 — MARKED POINT PROCESSES

## Definition

Each point carries a value (the mark):
```
{(s₁,m₁), (s₂,m₂), ..., (sₙ,mₙ)}
```

Marks can be continuous (grade, diameter) or discrete (species, rock type).

**This IS a geostatistical dataset** — locations are a point process, values are the marks.

---

## Four Mark Models

| Model | What it says | Geostat equivalent |
|---|---|---|
| Independent marks | Mark independent of location | Pure nugget variogram |
| Random field model | Mark reflects spatial property | FULL GEOSTATISTICAL MODEL |
| Independent processes | Groups come from separate processes | Different geological populations |
| Complex interaction | Process depends on marks | Preferential sampling |

---

## Mark Variogram (Continuous Marks)

```
γₘ(h) = (1/2) E[(m(s) - m(s+h))²]
```

This IS the ordinary variogram — computed from marks at random sample locations.

---

## Cross-Functions for Discrete Marks

When marks are categories (species A and B):

```
G_AB(r) = P(nearest B-neighbour of typical A-point is within r)
K_AB(r) = (1/λ_B) E[number of B-points within r of typical A-point]
```

| Result | Interpretation |
|---|---|
| G_AB > Poisson | Groups attract each other |
| G_AB < Poisson | Groups avoid each other (competition) |
| G_AA > Poisson | Within-group clustering |

> **Ant example:** G_AA > Poisson (Cataglyphis cluster), G_AB < Poisson (species avoid each other), G_BB > Poisson (Messor cluster). → Within-species clustering, between-species competition.

---

## The Grand Connection

> **Geostatistics is a special case of marked point processes.**

- Sample locations {sᵢ} = **point process**
- Measured values {Z(sᵢ)} = **marks**
- **Variogram** = mark variogram
- **Kriging** = optimal predictor of the mark at unobserved locations
- **Preferential sampling** = point process is NOT independent of the marks

---

# CHAPTER 8 — ADVANCED TOPICS

## Sequential Gaussian Simulation (SGS)

Instead of one best prediction, generate many equally probable realisations:

1. Transform data to standard normal
2. Visit each grid node in random order
3. Krige the node (get mean and variance)
4. Draw random value from N(Kriging mean, Kriging variance)
5. Add drawn value to conditioning data
6. Repeat for all nodes
7. Back-transform to original units

Use for: uncertainty quantification, risk assessment, grade-tonnage curves with uncertainty bands.

---

## SMU and Volume-Variance

**SMU** = Selective Mining Unit = smallest volume that can be selectively mined.

```
Var(block) < Var(point)   — variance decreases with support size
```

Grade-tonnage curves must be computed at the SMU support, not the sample support.

> ⚠️ Overestimating the ability to selectively mine leads to overestimating recoverable reserves.

---

## JORC Code (Resource Classification)

| Category | Confidence | Requirement |
|---|---|---|
| Inferred Resource | Low | Limited sampling, high σ_K |
| Indicated Resource | Medium | Sufficient data, moderate σ_K |
| Measured Resource | High | Dense data, low σ_K |

Resources become Reserves only after applying modifying factors (mining, processing, economic).

---

# CHAPTER 9 — EXAM STRATEGY

## Boogaart Oral — 25 Minutes

Expected questions:
- Define a point process. Give examples.
- Difference between Poisson, Cox, Cluster, Hardcore processes?
- What is the K-function? Pair correlation g(h)?
- How are point processes related to geostatistics?
- What is a marked point process? Mark variogram?
- What is preferential sampling? How does it affect geostatistical inference?
- Stationarity vs ergodicity — how do they differ?

**Tips:**
- Always give intuition first, then formula
- Use concrete examples — ore deposits, drill holes, ant colonies
- Connect every topic to geostatistics
- The grand connection (geostat = special case of marked PP) is a high-scoring answer

---

## Benndorf Written — 90 Minutes

Likely question structure:
- Q1: Variogram calculation and interpretation
- Q2: Kriging system setup and solution
- Q3: Preferential sampling / declustering
- Q4: Model evaluation / cross-validation
- Q5: SMU / resource classification

**Tips:**
- Always write the full matrix system — show all components
- Verify weights sum to 1 — easy mark
- Sketch the variogram before computing
- For declustering: show naive mean, then corrected mean, show the difference
- State assumptions explicitly: stationarity, isotropy, model choice

---

## All Key Formulas

| Formula | What it is |
|---|---|
| γ(h) = C(0) - C(h) | Variogram-covariance relation |
| γ(h) = ½ E[(Z(s)-Z(s+h))²] | Variogram definition |
| [Γ 1; 1ᵀ 0][w;ℓ] = [γ;1] | OK system |
| [Γ F; Fᵀ 0][w;ℓ] = [γ;f(s₀)] | UK system |
| σ²_K = Var(Z) - Var(Ẑ) | Kriging variance decomposition |
| g(s) = [Var(Z)-σ²_K]/Var(Z) | Kriging gain |
| wᵢ = Aᵢ/ΣAⱼ | Voronoi declustering |
| K(h) = πh² | Poisson K-function |
| L(h) = √(K(h)/π) - h | L-function |
| g(h) = K'(h)/(2πh) | Pair correlation |
| γₘ(h) = ½E[(m(s)-m(s+h))²] | Mark variogram |

---

## Decision Trees

### Which Kriging?
```
Variogram reaches a sill?
  YES → Ordinary Kriging
  NO  → trend present → Universal Kriging
         Linear trend → UK: f={1,x,y}
         Curved trend → UK: f={1,x,y,x²,xy,y²}
```

### Which point process?
```
L(h) = 0 everywhere → Poisson (CSR)
L(h) > 0 at small h → clustering → Cox or Cluster
L(h) < 0 at small h → regularity → Hardcore
λ(s) varies in space → Inhomogeneous or Cox
```

### Is declustering needed?
```
Drill holes clustered in high-grade areas? YES → decluster
Naive mean >> geological expectation?     YES → decluster
K(h) of sample locations shows clustering? YES → decluster
```

---

