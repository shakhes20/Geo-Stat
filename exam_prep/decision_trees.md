# Decision Trees — When to Use What

---

## 1. Which Kriging Method?

```
Look at your raw data
        ↓
Is there a visible spatial trend?
(grades increasing in one direction?)
        ↓
YES ─────────────────────────────→ Universal Kriging (UK)
        ↓                                   ↓
NO      ↓                         What kind of trend?
        ↓                         Linear → F = {1, x, y}
Compute experimental variogram    Curved → F = {1, x, y, x², xy, y²}
        ↓
Does variogram reach a sill?
        ↓
YES → Ordinary Kriging (OK)
NO  → Variogram keeps rising → TREND → Universal Kriging
```

---

## 2. Which Point Process Model?

```
Compute L(h) from your point pattern
        ↓
L(h) ≈ 0 everywhere → POISSON (CSR)
        ↓
L(h) > 0 at small h → CLUSTERING
        ↓
    Is λ(s) spatially varying?
    YES → Cox Process (λ is random field)
    NO  → Cluster Process (Matérn, Poisson cluster)
        ↓
L(h) < 0 at small h → REGULARITY
        ↓
    Strict minimum distance? → Hardcore (SSI)
    Soft repulsion?          → Strauss Process
```

---

## 3. Is Declustering Needed?

```
Look at your sample locations
        ↓
Are samples clustered in high-value areas?
(more holes where grades are high?)
        ↓
YES ─────────────────────────────→ DECLUSTER
        ↓                                   ↓
NO      ↓                         Method choice:
        ↓                         - Voronoi: wᵢ = Aᵢ/ΣAⱼ (most accurate)
Compute K(h) of sample locations  - Cell: wᵢ = 1/(nc·nᵢ)  (simpler)
        ↓
K(h) > πh²? → clustering → DECLUSTER
K(h) ≈ πh²? → OK, no declustering needed
```

---

## 4. What Does the Variogram Shape Tell You?

```
Variogram shape               Interpretation
─────────────────────────────────────────────
Reaches clear sill          → Stationary field, OK appropriate
Never reaches sill           → Trend present → UK
Large nugget (jump at 0)     → Noisy data / micro-variability
No nugget (starts at 0)      → Smooth, well-measured field
Short range                  → Spatial correlation dies quickly
Long range                   → Spatial correlation persists far
Anisotropy (direction diff.) → Range varies with direction
```

---

## 5. What Does g(h) Tell You?

```
g(h) shape                   Interpretation
─────────────────────────────────────────────
g(h) = 1 everywhere          → Poisson (CSR)
g(h) >> 1 for small h        → Strong clustering at short range
g(h) > 1 with smooth rise    → Cox process (random intensity field)
g(h) >> 1 then drops to ~1   → Cluster process (radius = peak location)
g(h) = 0 for h < r           → Hard-core distance r
g(h) < 1 for h < r           → Soft inhibition at short distances
```

---

## 6. Resource Classification Quick Guide

```
Kriging error σ_K high  →  Inferred Resource  (low confidence)
Kriging error σ_K medium →  Indicated Resource  (medium confidence)
Kriging error σ_K low   →  Measured Resource   (high confidence)
+ Modifying factors     →  Mineral Reserve
```

---

## 7. Stationarity vs Ergodicity — When Does it Matter?

```
Question: can I pool variogram pairs across the domain?
  YES (same variogram everywhere) → Stationarity holds → proceed
  NO (variogram changes spatially) → Non-stationary → use UK or domain splitting

Question: does my sample mean converge to the true mean?
  YES (large enough area, no preference) → Ergodicity holds
  NO (preferential sampling / small area) → Decluster first
```

---

*These decision trees cover 90% of exam scenarios.*  
