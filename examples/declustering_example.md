# Declustering — Complete Walkthrough

---

## The Situation

A copper deposit. 8 drill holes. The company drilled more where surface geochemistry looked promising (high-grade zones).

| Sample | x | y | Grade (%) | Zone |
|---|---|---|---|---|
| s₁ | 1 | 1 | 2.1 | Low |
| s₂ | 1 | 5 | 1.9 | Low |
| s₃ | 6 | 1 | 7.8 | High |
| s₄ | 6 | 3 | 8.2 | High |
| s₅ | 6 | 5 | 7.5 | High |
| s₆ | 8 | 2 | 8.8 | High |
| s₇ | 8 | 4 | 8.1 | High |
| s₈ | 8 | 6 | 7.6 | High |

**Spatial layout:**
```
y
6  ●s₂         ●s₅   ●s₈
5
4              ●s₄   ●s₇
3
2              ●s₃   ●s₆
1  ●s₁
   ─────────────────────  x
   0    2    4    6    8

LOW zone (x<4): 2 samples, covers ~70% of deposit
HIGH zone (x≥4): 6 samples, covers ~30% of deposit
```

---

## Step 1 — Naive Mean (The Wrong Answer)

```
Z̄_naive = (2.1 + 1.9 + 7.8 + 8.2 + 7.5 + 8.8 + 8.1 + 7.6) / 8
         = 52.0 / 8
         = 6.50 %
```

---

## Step 2 — The True Mean

The low-grade zone covers 70% of the deposit (grade ≈ 2%).
The high-grade zone covers 30% (grade ≈ 8%).

```
Z̄_true = 0.70 × 2.0 + 0.30 × 8.0
        = 1.40 + 2.40
        = 3.80 %
```

**Overestimation:** (6.50 - 3.80) / 3.80 × 100% = **+71%**

---

## Step 3 — Voronoi Declustering

Each sample is assigned the area of its Voronoi cell (region closer to it than to any other sample):

| Sample | Voronoi Area (km²) | Zone |
|---|---|---|
| s₁ | 3.50 | Low |
| s₂ | 3.50 | Low |
| s₃ | 0.50 | High |
| s₄ | 0.50 | High |
| s₅ | 0.50 | High |
| s₆ | 0.50 | High |
| s₇ | 0.50 | High |
| s₈ | 0.50 | High |
| **Total** | **10.00** | |

**Weights:**
```
wᵢ = Aᵢ / Σ Aⱼ

w₁ = 3.50/10.00 = 0.350
w₂ = 3.50/10.00 = 0.350
w₃ = w₄ = w₅ = w₆ = w₇ = w₈ = 0.50/10.00 = 0.050

Sum = 0.350 + 0.350 + 6×0.050 = 0.700 + 0.300 = 1.000 ✓
```

**Declustered mean:**
```
Z̄_declus = 0.350×2.1 + 0.350×1.9
          + 0.050×7.8 + 0.050×8.2 + 0.050×7.5
          + 0.050×8.8 + 0.050×8.1 + 0.050×7.6

         = 0.735 + 0.665
         + 0.390 + 0.410 + 0.375
         + 0.440 + 0.405 + 0.380

         = 1.400 + 2.400
         = 3.80 %  ✓ Matches true mean exactly!
```

---

## Step 4 — Cell Declustering

Overlay a regular 5×4 km grid. Three occupied cells:

| Cell | Contains | Count nᵢ |
|---|---|---|
| A (left) | s₁, s₂ | 2 |
| B (right-bottom) | s₃, s₄, s₅ | 3 |
| C (right-top) | s₆, s₇, s₈ | 3 |

nc = 3 (occupied cells)

```
wᵢ = 1 / (nc × nᵢ)

w₁ = w₂ = 1/(3×2) = 0.167
w₃ = w₄ = w₅ = w₆ = w₇ = w₈ = 1/(3×3) = 0.111

Sum = 2×0.167 + 6×0.111 = 0.334 + 0.666 = 1.000 ✓
```

**Declustered mean:**
```
Z̄_cell = 0.167×2.1 + 0.167×1.9
        + 0.111×(7.8+8.2+7.5+8.8+8.1+7.6)

       = 0.351 + 0.317 + 0.111×48.0
       = 0.668 + 5.328
       = 3.80 %  ✓
```

---

## Summary

| Method | Mean (%) | vs True |
|---|---|---|
| Naive (equal weights) | **6.50** | +71% — WRONG |
| True area-weighted | **3.80** | — correct |
| Voronoi declustered | **3.80** | 0% error ✓ |
| Cell declustered | **3.80** | 0% error ✓ |

---

## Effect on the Variogram

Declustering also corrects the experimental variogram. Each pair (sᵢ,sⱼ) receives weight wᵢ×wⱼ:

```
Biased variogram:    pairs in high-grade cluster dominate short lags
                     → variogram appears steeper, higher sill

Corrected variogram: low combined weight for cluster pairs (0.05×0.05=0.0025)
                     high weight for isolated pairs (0.35×0.35=0.1225)
                     → more honest representation of full deposit
```

---

## Key Messages

1. **Preferential sampling = common in mining** — companies drill where grades look high
2. **Naive mean is always biased upward** in this situation
3. **Voronoi declustering = most accurate** (direct area representation)
4. **Cell declustering = simpler** but needs careful cell size choice
5. **Both mean AND variogram need correction** before Kriging

---

