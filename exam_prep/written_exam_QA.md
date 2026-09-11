# Written Exam Practice — Prof. Benndorf (Geomodelling)
### 90 Minutes | Geomodelling — Geostatistics for Natural Resource Evaluation

---

## QUESTION 1 — Variogram Theory (20 points)

### 1a. Define the variogram. What does it measure?

**Answer:**
```
γ(h) = ½ E[(Z(s) - Z(s+h))²]
```
The variogram measures the average squared difference between values at two locations separated by lag vector h. Small γ(h) means the two locations are similar; large γ(h) means they are unrelated.

### 1b. Prove that γ(h) = C(0) - C(h) under second-order stationarity.

**Answer:**
```
γ(h) = ½ E[(Z(x)-Z(x+h))²]
     = ½ E[Z(x)² - 2Z(x)Z(x+h) + Z(x+h)²]
     = ½ [E[Z(x)²] + E[Z(x+h)²] - 2E[Z(x)Z(x+h)]]

Under stationarity:
  E[Z²] = Var(Z) + m² = C(0) + m²
  E[Z(x)Z(x+h)] = C(h) + m²

Therefore:
  γ(h) = ½ [2C(0) + 2m² - 2C(h) - 2m²]
        = C(0) - C(h)   ✓
```

### 1c. Name the three parameters of a variogram model and explain each.

**Answer:**
- **Nugget (c₀):** variogram value as h→0. Represents measurement error + micro-scale variability below the sampling scale.
- **Sill (c₀+c):** the value γ(h) approaches at large h. Equals Var(Z(s)) — the total variance of the field.
- **Range (a):** the distance beyond which there is no further increase in γ(h) — i.e., no spatial correlation beyond this distance.

---

## QUESTION 2 — Ordinary Kriging (25 points)

**Setup:** Four drill holes with gold grades (g/t):

| Sample | x | y | Grade |
|---|---|---|---|
| s₁ | 0 | 0 | 3.0 |
| s₂ | 6 | 0 | 7.0 |
| s₃ | 0 | 6 | 5.0 |
| s₄ | 6 | 6 | 9.0 |

**Prediction point:** s₀ = (3, 3)

**Variogram:** Spherical, nugget=0, sill=8, range=8.

### 2a. Write out the Ordinary Kriging system in matrix form. Name all components.

**Answer:**
```
[Γ  1 ][w] = [γ  ]
[1ᵀ 0 ][ℓ]   [1  ]

Γ = 4×4 matrix of γ(sᵢ,sⱼ) between all sample pairs
γ = 4×1 vector of γ(sᵢ,s₀) from each sample to prediction point
w = 4×1 weight vector (unknown)
ℓ = Lagrange multiplier (unknown)
1 = column of ones (enforces Σwᵢ=1)
```

### 2b. Explain why the weights must sum to 1.

**Answer:**
The unbiasedness constraint E[Ẑ(s₀)-Z(s₀)]=0 requires:
```
Σwᵢ E[Z(sᵢ)] = E[Z(s₀)]
Σwᵢ · μ = μ   (under stationarity)
Σwᵢ = 1
```
If weights summed to more than 1, the estimator would systematically overestimate. Summing to exactly 1 ensures no systematic bias in any direction.

### 2c. By symmetry, what are the weights? Compute the prediction.

**Answer:**
s₀=(3,3) is equidistant from all four samples (distance = √18 = 4.24 each).
By symmetry: w₁=w₂=w₃=w₄=1/4.

```
Ẑ(s₀) = ¼(3.0) + ¼(7.0) + ¼(5.0) + ¼(9.0)
        = (3+7+5+9)/4 = 24/4 = 6.0 g/t
```

### 2d. What is the Kriging variance and what does it mean?

**Answer:**
```
σ²_K = wᵀγ + ℓ = Var(Z) - Var(Ẑ)
```
It represents the minimum achievable prediction error variance — the residual uncertainty after using all available information. It is independent of the actual grade values and depends only on the spatial configuration of sample points.

---

## QUESTION 3 — Preferential Sampling & Declustering (20 points)

**Setup:** A copper deposit. 10 samples: 2 in low-grade zone (grade≈1%), 8 in high-grade zone (grade≈5%).

### 3a. What is preferential sampling? Why does it bias the mean estimate?

**Answer:**
Preferential sampling occurs when the probability of sampling a location depends on the field value there — P(s sampled) ∝ Z(s). In practice, more holes are drilled in high-grade areas. The naive mean then overweights high grades proportional to how many holes were drilled, not to how much area the high-grade zone covers. This violates ergodicity.

### 3b. You compute a naive mean of 4.3%. The true area-weighted mean is 2.1%. What is the overestimation in percent? Why is this dangerous in mining?

**Answer:**
```
Overestimation = (4.3 - 2.1) / 2.1 × 100% = 105%
```
This is dangerous because resource estimates determine project financing, capital expenditure, and mine planning decisions. A 100% overestimation would mean declaring twice the actual metal — raising capital that cannot be recovered and potentially causing project failure.

### 3c. Explain Voronoi declustering. Write the weight formula.

**Answer:**
Each sample is assigned the Voronoi cell — the region of space closer to it than to any other sample. The weight is proportional to the cell area:
```
wᵢ = Aᵢ / Σⱼ Aⱼ
```
Samples in dense clusters have small Voronoi cells → low weight. Isolated samples have large cells → high weight. This corrects the overrepresentation of densely sampled areas.

---

## QUESTION 4 — OK vs UK (15 points)

### 4a. When should you use Universal Kriging instead of Ordinary Kriging?

**Answer:**
When there is a spatial trend in the data — the mean E[Z(s)] is not constant but changes with location. The diagnostic sign is a variogram that does not reach a sill but keeps rising with increasing lag. In this case OK is inappropriate because its stationarity assumption is violated.

### 4b. Write the UK model and the UK system. How does it differ from OK?

**Answer:**
```
Model: Z(s) = m(s) + ε(s) = Σaₖfₖ(s) + ε(s)

System: [Γ  F ][w] = [γ    ]
        [Fᵀ 0 ][ℓ]   [f(s₀)]
```
Differences from OK:
- The single constraint Σwᵢ=1 is replaced by K+1 constraints Σwᵢfₖ(sᵢ)=fₖ(s₀)
- The F matrix replaces the 1 vector
- The variogram is fitted to residuals ε(s), not to raw Z(s)
- Weights can be negative (needed for trend extrapolation)
- System is larger: (n+K+1)×(n+K+1) vs (n+1)×(n+1)

---

## QUESTION 5 — Resource Classification (10 points)

### 5a. Name the three JORC resource categories and distinguish them.

**Answer:**
- **Inferred Resource:** low geological confidence, limited sampling, high Kriging variance σ²_K. Geological continuity is inferred but not verified.
- **Indicated Resource:** sufficient sampling to assume continuity, moderate σ²_K. Reasonable basis for resource estimation.
- **Measured Resource:** high confidence, dense data, low σ²_K. Geological and grade continuity well established.

### 5b. What is an SMU? Why does it matter for recoverable reserves?

**Answer:**
SMU (Selective Mining Unit) = the smallest volume of material that can be selectively mined as either ore or waste. The variance of grade over an SMU is less than the point variance — larger volumes smooth out local variability. Grade-tonnage curves (showing how much tonnage exceeds a cut-off grade) must be computed at the SMU support, not the drill hole sample support. Using too small an SMU overestimates the ability to selectively mine and thus overestimates recoverable reserves.

---

*Work through each question without looking at answers first. Time yourself: 18 minutes per question.*
