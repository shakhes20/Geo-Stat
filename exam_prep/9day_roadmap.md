# 9-Day Exam Study Road Map
### Geomodelling (Benndorf) + Statistical Analysis of Systems (Boogaart)

---

## Overview

| Exam | Format | Topics |
|---|---|---|
| Geomodelling (Benndorf) | Written, 90 min | Variography, Kriging, Simulation, SMU, JORC |
| SAS (Boogaart) | Oral, 25 min | Point Processes, Geostatistics, Marked PP |

---

## Day-by-Day Plan

### Day 1 — Foundations
**Morning (2h):** Variogram theory + prove γ(h)=C(0)−C(h) by hand  
**Afternoon (2h):** Stationarity vs Ergodicity — write out definitions, differences, what breaks them  
**Evening (1h):** Flashcard review of all variogram parameters  
**Goal:** Both foundational concepts solid. Can prove γ=C(0)−C(h) from scratch.

---

### Day 2 — Ordinary Kriging
**Morning (2h):** Derive the OK system from scratch — unbiasedness constraint, Lagrange, matrix form  
**Afternoon (2h):** Run `notebooks/02_ordinary_kriging.py` — understand every line  
**Evening (1h):** Verify: do weights sum to 1? What happens when s₀ moves close to one sample?  
**Goal:** Can write the full OK matrix system and explain every component.

---

### Day 3 — Universal Kriging
**Morning (2h):** OK vs UK — when does OK fail? Trend detection via variogram shape  
**Afternoon (2h):** Build the UK F matrix for a linear trend by hand  
**Evening (1h):** Oral practice: explain UK to yourself in 2 minutes  
**Goal:** Can distinguish OK and UK, build F matrix, explain negative weights.

---

### Day 4 — Preferential Sampling & Variogram Models
**Morning (2h):** Preferential sampling: the bias problem + Voronoi declustering by hand  
**Afternoon (2h):** Run `notebooks/04_declustering.py` + study Spherical/Exponential/Gaussian models  
**Evening (1h):** Weighted variogram concept — why declustering corrects γ(h) too  
**Goal:** Can compute declustered mean, know all three variogram model formulas.

---

### Day 5 — Point Processes
**Morning (2h):** All 5 PP types: Poisson, Inhomogeneous, Cox, Cluster, Hardcore — definitions + examples  
**Afternoon (2h):** K/L/g functions + simulation envelopes — run `notebooks/05_point_processes.py`  
**Evening (1h):** Oral practice: explain the difference between Cox and Cluster process  
**Goal:** Can describe all 5 process types, interpret L(h) plots.

---

### Day 6 — Marked Point Processes
**Morning (2h):** 4 mark models — independent marks, random field, independent processes, complex interaction  
**Afternoon (2h):** The grand connection: geostat = special case of marked PP  
**Evening (1h):** Cross-functions G_ij, K_ij — the ant colony example  
**Goal:** Can explain how geostatistics fits inside the point process framework.

---

### Day 7 — Advanced Topics
**Morning (2h):** Sequential Gaussian Simulation — 7 steps + purpose  
**Afternoon (2h):** Volume-variance relationship + SMU + grade-tonnage curves  
**Evening (1h):** JORC code — three resource categories, what determines each  
**Goal:** All advanced topics covered. Can explain SMU and why it affects recoverable reserves.

---

### Day 8 — Exam Simulation
**Morning (2h):** Full oral exam practice — all topics, 25 minutes timed  
  → Use `exam_prep/oral_exam_QA.md` — answer each question out loud  
**Afternoon (2h):** Written exam simulation — 90 minutes timed  
  → Use `exam_prep/written_exam_QA.md` — all 5 questions  
**Evening (1h):** Review weak spots identified in simulation  
**Goal:** Know exactly where the gaps are. Fix them tonight.

---

### Day 9 — Final Review
**Morning (2h):** Key formulas review — `cheatsheets/04_key_formulas.md`  
  → Decision trees — which Kriging? Which PP model? Decluster or not?  
**Afternoon (2h):** Light reading — main document `docs/GeoStat_ExamGuide_Complete.md`  
**Evening:** Sleep early.  
**Goal:** Confident, rested, ready.

---

## Daily Checklist

Each day, before finishing:
- [ ] Can I explain today's topic without notes in 2 minutes?
- [ ] Do I have at least one concrete numerical example?
- [ ] Can I connect today's topic to geostatistics or point processes?
- [ ] Have I written out the key formula from memory?

---

## Oral Exam Strategy (Boogaart — 25 min)

1. **Always: intuition first, then formula**  
   Bad: "K(h) = 1/λ · E[...]"  
   Good: "The K-function counts how many extra points appear within distance h of a typical point, normalised by intensity. For Poisson it equals πh². If we observe more — clustering."

2. **Always give an example**  
   Every answer should end with "...for example, in mining this would look like..."

3. **Connect to geostatistics**  
   Every point process topic can be connected. Make that connection explicit.

4. **The grand connection is your trump card**  
   If stuck, ground yourself: "Geostatistics is the special case of a marked point process where the mark is a spatially correlated field and Kriging is the optimal mark predictor."

---

## Written Exam Strategy (Benndorf — 90 min)

1. **Read all questions first (5 min)** — allocate time, do easier ones first
2. **Always write the full matrix system** — even if you can't fully solve it
3. **Check Σwᵢ = 1** — always verify this, easy mark
4. **Sketch the variogram** — before computing, draw what you expect
5. **State assumptions** — stationarity, isotropy, chosen model

Time allocation:
- Q1 Variogram: 20 min
- Q2 Kriging: 25 min
- Q3 Declustering: 15 min
- Q4 OK vs UK: 15 min
- Q5 Resource classification: 15 min

---

*Good luck! You have covered everything. Trust the preparation.*  
