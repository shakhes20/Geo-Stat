# 🗺️ Geostatistics & Statistical Analysis of Systems
### TU Bergakademie Freiberg — MDRS Programme — Winter Semester 2025/2026

> **Courses:** Geomodelling (Prof. Benndorf) + Statistical Analysis of Systems (Prof. Boogaart)  
> **Programme:** M.Sc. Mathematics for Data and Resource Science (MDRS)  
> **University:** TU Bergakademie Freiberg  

---

## 📚 What is this repository?

This repository contains everything I studied, derived, and worked through for two concurrent courses:

| Course | Examiner | Format | Topics |
|---|---|---|---|
| **Geomodelling** | Prof. Benndorf | Written, 90 min | Variography, Kriging, Simulation, SMU, JORC |
| **Statistical Analysis of Systems** | Prof. Boogaart | Oral, 25 min | Linear Geostat, Point Processes, Dynamical Systems |

It is organised so that:
- A **future-you** can quickly review any concept
- A **fellow student** can use it as a complete self-study guide
- A **newcomer** to geostatistics can follow the logical progression from scratch

---

## 🗂️ Repository Structure

```
geostat_repo/
│
├── README.md                          ← You are here
│
├── docs/
│   └── GeoStat_ExamGuide_Complete.md ← Full 9-chapter study guide (main document)
│
├── cheatsheets/
│   ├── 01_variogram_cheatsheet.md    ← Variogram formulas + models
│   ├── 02_kriging_cheatsheet.md      ← OK and UK systems + decision rules
│   ├── 03_point_process_cheatsheet.md← All PP types + K/L/g functions
│   └── 04_key_formulas.md            ← All exam-critical formulas in one page
│
├── notebooks/
│   ├── 01_variogram_demo.py          ← Variogram calculation + plotting
│   ├── 02_ordinary_kriging.py        ← Full OK numerical example in Python
│   ├── 03_universal_kriging.py       ← UK with linear trend example
│   ├── 04_declustering.py            ← Voronoi + cell declustering
│   └── 05_point_processes.py         ← Simulating Poisson, Cluster, Hardcore
│
├── lecture_notes/
│   ├── 01_foundations.md             ← Stationarity, Ergodicity
│   ├── 02_variogram_theory.md        ← Complete variogram theory
│   ├── 03_ordinary_kriging.md        ← OK derivation step by step
│   ├── 04_universal_kriging.md       ← UK theory + comparison
│   ├── 05_preferential_sampling.md   ← Bias problem + declustering
│   ├── 06_point_processes.md         ← All 5 PP types
│   └── 07_marked_point_processes.md  ← Marked PP + connection to geostat
│
├── exam_prep/
│   ├── 9day_roadmap.md               ← Day-by-day study schedule
│   ├── oral_exam_QA.md               ← Expected Q&A for Boogaart oral
│   ├── written_exam_QA.md            ← Practice questions for Benndorf written
│   └── decision_trees.md             ← When to use which method
│
└── examples/
    ├── numerical_kriging_example.md  ← Full hand-calculation example
    ├── declustering_example.md       ← Complete declustering walkthrough
    └── proof_gamma_cov.md            ← Proof: γ(h) = C(0) - C(h)
```

---

## 🚀 How to Use This Repo

### If you are a student starting from scratch:
1. Start with `lecture_notes/01_foundations.md`
2. Follow the numbered sequence through all lecture notes
3. Use the `cheatsheets/` folder for quick reference
4. Run the Python notebooks to see the math come alive
5. Use `exam_prep/` in the final week

### If you are reviewing before an exam:
1. Check `exam_prep/9day_roadmap.md` for a structured plan
2. Read `cheatsheets/04_key_formulas.md` for all critical formulas
3. Work through `examples/` for numerical practice
4. Do the Q&A in `exam_prep/oral_exam_QA.md` or `written_exam_QA.md`

### If you just need one formula:
- See `cheatsheets/04_key_formulas.md`

---

## 🧠 Core Concepts Covered

### Geostatistics
- [x] Stationarity and Ergodicity
- [x] Variogram theory — definition, proof γ(h)=C(0)−C(h), models
- [x] Ordinary Kriging — full derivation, matrix system, BLUE property
- [x] Universal Kriging — trend models, F matrix, comparison with OK
- [x] Preferential sampling — the bias problem
- [x] Declustering — Voronoi and cell methods
- [x] Sequential Gaussian Simulation
- [x] Block Kriging and SMU
- [x] JORC reporting standards

### Point Processes
- [x] Homogeneous Poisson Process (CSR baseline)
- [x] Inhomogeneous Poisson Process
- [x] Cox Process (doubly stochastic)
- [x] Cluster Processes (Poisson cluster, Matérn cluster)
- [x] Hardcore Processes (SSI, Strauss)
- [x] Gibbs Processes
- [x] K-function, L-function, pair correlation g(h)
- [x] Simulation envelopes for model testing
- [x] Marked Point Processes
- [x] Mark variogram
- [x] Connection between point processes and geostatistics

---

## 📖 Key References

| Book | Authors | Use for |
|---|---|---|
| *Geostatistics for Natural Resource Evaluation* | Goovaerts | Main geostat reference |
| *Applied Geostatistics* | Isaaks & Srivastava | Intuition building |
| *Mining Geostatistics* | Journel & Huijbregts | Classical theory |
| *Statistics for Spatial Data* | Cressie | Point processes + advanced |

---

## ⚡ Quick Formula Reference

```
Variogram:         γ(h) = ½ E[(Z(s) - Z(s+h))²]
Cov relation:      γ(h) = C(0) - C(h)

OK system:         [Γ  1 ][w] = [γ  ]
                   [1ᵀ 0 ][ℓ]   [1  ]

UK system:         [Γ  F ][w] = [γ    ]
                   [Fᵀ 0 ][ℓ]   [f(s₀)]

Kriging variance:  σ²_K = Var(Z) - Var(Ẑ)
Kriging gain:      g(s) = [Var(Z) - σ²_K] / Var(Z) × 100%

Declustering:      wᵢ = Aᵢ / ΣAⱼ  (Voronoi)

Poisson K:         K(h) = πh²
L-function:        L(h) = √(K(h)/π) - h  [= 0 for Poisson]
Pair correlation:  g(h) = K'(h) / (2πh)  [= 1 for Poisson]

Mark variogram:    γₘ(h) = ½ E[(m(s) - m(s+h))²]
```

---

## 🔗 The Grand Connection

> **Geostatistics is a special case of marked point processes.**
>
> - The sample locations {sᵢ} form a **point process**
> - The measured values {Z(sᵢ)} are the **marks**
> - The **variogram** is the mark variogram
> - **Kriging** is the optimal predictor of the mark at unobserved locations
> - **Preferential sampling** occurs when the point process generating locations is not independent of the mark values

This connection is the conceptual centrepiece of Prof. Boogaart's SAS course.

---

*Last updated: June 2026 | TU Bergakademie Freiberg*
