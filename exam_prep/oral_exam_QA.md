# Oral Exam Q&A — Prof. Boogaart (SAS)
### 25 Minutes | Statistical Analysis of Systems

---

## How to use this file
Read the question. Close your eyes. Answer out loud. Then read the model answer. Practice until fluent.

---

## Q1: What is a point process?

**Model answer:**
A point process is a random countable set of locations in space — `N = {s₁, s₂, ...} ⊂ ℝ²`. Unlike geostatistics where measurement locations are fixed by the experimenter, in a point process the locations themselves are random outcomes. The fundamental descriptor is the intensity function λ(s) — the expected number of points per unit area at location s. Examples: earthquake epicentres, mineral deposit occurrences, fracture locations in drill core.

---

## Q2: What is the difference between a Poisson, Cox, and Cluster process?

**Model answer:**
- **Poisson:** complete independence — N(A) ~ Poisson(λ|A|). Knowing where one point fell tells you nothing about the next. This is the null model — complete spatial randomness (CSR).
- **Cox (doubly stochastic):** the intensity λ(s) is itself a random field. Two levels of randomness — first the field λ(s) is generated (with its own spatial structure, e.g. a variogram), then points are generated conditionally as Poisson given λ(s). This produces apparent clustering driven by latent spatial structure.
- **Cluster (Matérn, Poisson cluster):** explicit parent-child structure. Invisible parent points each generate a cluster of visible children nearby. Points attract each other because they share a common parent, not because of direct interaction.

Key diagnostic: all three give g(h) > 1 at small h. The Cox process has smooth g(h); cluster processes can have a distinctive shape determined by the cluster radius.

---

## Q3: What is the pair correlation function g(h)? How is it related to K(h)?

**Model answer:**
The K-function K(h) is the expected number of additional points within distance h of a typical point, normalised by intensity λ. The pair correlation function g(h) is derived from K(h) by differentiation:

```
g(h) = K'(h) / (2πh)
```

For a Poisson process K(h) = πh² so g(h) = 1 everywhere. The interpretation:
- g(h) = 1: at distance h, points are as frequent as under Poisson — no interaction
- g(h) > 1: points at distance h are more frequent than Poisson — clustering at scale h
- g(h) < 1: points at distance h are less frequent than Poisson — regularity/inhibition at scale h

g(h) is the point process analogue of the normalised covariance function in geostatistics.

---

## Q4: How are point processes related to geostatistics?

**Model answer:**
Geostatistics is a special case of marked point processes.

In a marked point process, each random location sᵢ carries a mark mᵢ — a value attached to that location. If the marks form a second-order stationary random field Z(s) with a valid variogram, we recover exactly the geostatistical model.

Specifically:
- The sample locations {sᵢ} are a point process
- The measured values {Z(sᵢ)} are the marks
- The variogram γ(h) is the mark variogram γₘ(h) = ½E[(m(s)-m(s+h))²]
- Kriging is the BLUE predictor of the mark at unobserved locations
- Preferential sampling occurs when the point process generating locations is NOT independent of the mark field

---

## Q5: What is preferential sampling? Why is it a problem for geostatistics?

**Model answer:**
Preferential sampling occurs when the probability of a location being sampled depends on the value of the field at that location: P(s sampled) ∝ Z(s). This typically happens in mining when explorers drill more in high-grade zones.

The consequence is that high-grade areas are overrepresented in the dataset. The naive sample mean overestimates the true spatial mean. The variogram is also distorted — short-lag pairs are dominated by high-grade sample pairs, making the field appear more variable or more continuous than it truly is.

This violates ergodicity — the spatial average over samples no longer converges to the statistical mean of the full field.

The fix is declustering — assigning weights to samples proportional to the area they represent (Voronoi cells), so that densely sampled areas receive proportionally lower total weight.

---

## Q6: What is stationarity? What is ergodicity? How do they differ?

**Model answer:**
**Stationarity** is a property of the spatial random field model. It says the statistical rules — mean, variance, covariance — do not change with location. Formally, second-order stationarity requires: constant mean E[Z(s)]=μ, finite variance, and covariance depending only on the lag h: Cov(Z(s),Z(s+h)) = C(h) for all s. Stationarity allows the variogram to exist and to be estimated by pooling sample pairs separated by lag h regardless of their absolute location.

**Ergodicity** is an additional assumption saying that spatial averages over one realisation equal statistical averages over an ensemble of realisations. It justifies using your one dataset to estimate the theoretical variogram.

**The difference:** stationarity says "the rules are the same everywhere." Ergodicity says "one realisation is enough to learn those rules." Both are needed: stationarity alone doesn't prevent your one realisation from being systematically atypical.

---

## Q7: What is a hardcore process? Give a geostatistical application.

**Model answer:**
A hardcore process is a point process where no two points can be closer than a minimum distance r — the hardcore distance. The pair correlation g(h) = 0 for h < r. For h slightly above r there is often a compensatory bump (g > 1) because points are forced apart and tend to accumulate just outside the exclusion zone.

Geostatistical application: a systematic drill hole grid. The company specifies a minimum drill spacing (e.g. 50m) — no two holes can be closer than this. The resulting sample pattern follows a hardcore-type point process. This is actually the most efficient sampling design for geostatistical estimation because it avoids redundant nearby samples and maximises spatial coverage.

---

## Q8: What is the mark variogram and how is it used?

**Model answer:**
The mark variogram is defined as:
```
γₘ(h) = ½ E[(m(s) - m(s+h))²]
```
where m(s) is the mark (value) at location s. This is formally identical to the geostatistical variogram — it measures how similar mark values are at locations separated by distance h.

In practice it is computed from the observed mark differences at pairs of points separated by approximately h, just like the experimental variogram in geostatistics. It is used to determine whether marks are spatially correlated (structured variogram reaching a sill) or independent (pure nugget). If spatially correlated, Kriging of the marks is appropriate.

---

*Practice each question until you can answer in under 2 minutes with clear structure: intuition → formula → example.*
