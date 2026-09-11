"""
Ordinary Kriging — Complete Numerical Example in Python
=======================================================

This script walks through the complete OK calculation:
  1. Define sample data
  2. Choose a variogram model
  3. Build the Kriging matrix system
  4. Solve for weights
  5. Make prediction + compute error

Run with: python 02_ordinary_kriging.py
"""

import numpy as np

# ─────────────────────────────────────────────────────────────────────────────
# 1. SAMPLE DATA
# ─────────────────────────────────────────────────────────────────────────────

# Sample locations: (x, y)
locations = np.array([
    [0.0, 0.0],   # s1
    [4.0, 0.0],   # s2
    [0.0, 4.0],   # s3
])

# Observed grades (g/t)
grades = np.array([2.0, 6.0, 4.0])

# Prediction point
s0 = np.array([2.0, 2.0])

n = len(grades)
print("=" * 60)
print("ORDINARY KRIGING — Step by Step")
print("=" * 60)
print(f"\nSample locations and grades:")
for i, (loc, z) in enumerate(zip(locations, grades)):
    print(f"  s{i+1} = {loc}  →  Z = {z} g/t")
print(f"\nPrediction point: s0 = {s0}")

# ─────────────────────────────────────────────────────────────────────────────
# 2. VARIOGRAM MODEL — Spherical
# ─────────────────────────────────────────────────────────────────────────────

nugget = 0.0
sill   = 10.0
range_ = 6.0

def spherical_variogram(h, nugget, sill, range_):
    """Spherical variogram model."""
    h = np.atleast_1d(h)
    gamma = np.where(
        h == 0, 0,
        np.where(
            h <= range_,
            nugget + sill * (1.5 * h/range_ - 0.5 * (h/range_)**3),
            nugget + sill
        )
    )
    return gamma

def euclidean_distance(a, b):
    return np.sqrt(np.sum((a - b)**2))

print(f"\nVariogram model: Spherical")
print(f"  Nugget = {nugget}, Sill = {sill}, Range = {range_}")

# ─────────────────────────────────────────────────────────────────────────────
# 3. COMPUTE VARIOGRAM VALUES
# ─────────────────────────────────────────────────────────────────────────────

print("\n" + "─" * 60)
print("STEP 1 — Compute distances and variogram values")

# Matrix Γ — between all sample pairs
Gamma = np.zeros((n, n))
print("\nGamma matrix (variogram between samples):")
for i in range(n):
    for j in range(n):
        h = euclidean_distance(locations[i], locations[j])
        Gamma[i, j] = spherical_variogram(h, nugget, sill, range_)
        if i <= j:
            print(f"  γ(s{i+1}, s{j+1}): h={h:.3f}  →  γ={Gamma[i,j]:.4f}")

# Vector γ — from each sample to prediction point
gamma_vec = np.zeros(n)
print("\nGamma vector (variogram from samples to s0):")
for i in range(n):
    h = euclidean_distance(locations[i], s0)
    gamma_vec[i] = spherical_variogram(h, nugget, sill, range_)
    print(f"  γ(s{i+1}, s0): h={h:.3f}  →  γ={gamma_vec[i]:.4f}")

# ─────────────────────────────────────────────────────────────────────────────
# 4. BUILD AND SOLVE THE KRIGING SYSTEM
# ─────────────────────────────────────────────────────────────────────────────

print("\n" + "─" * 60)
print("STEP 2 — Build the augmented Kriging system [Γ 1; 1ᵀ 0][w;ℓ] = [γ;1]")

# Augmented matrix: (n+1) × (n+1)
A = np.zeros((n+1, n+1))
A[:n, :n] = Gamma          # top-left: Γ
A[:n,  n] = 1.0            # right column: 1
A[ n, :n] = 1.0            # bottom row: 1
A[ n,  n] = 0.0            # bottom-right: 0

# Right-hand side: [γ; 1]
b = np.zeros(n+1)
b[:n] = gamma_vec
b[ n] = 1.0

print("\nAugmented matrix A:")
print(np.round(A, 4))
print("\nRight-hand side b:")
print(np.round(b, 4))

# Solve the system
solution = np.linalg.solve(A, b)
weights = solution[:n]
lagrange = solution[n]

print("\n" + "─" * 60)
print("STEP 3 — Solution")
print(f"\nWeights:")
for i, w in enumerate(weights):
    print(f"  w{i+1} = {w:.6f}")
print(f"\nSum of weights: {np.sum(weights):.6f}  (should be 1.0)")
print(f"Lagrange multiplier ℓ = {lagrange:.6f}")

# ─────────────────────────────────────────────────────────────────────────────
# 5. PREDICTION AND ERROR
# ─────────────────────────────────────────────────────────────────────────────

print("\n" + "─" * 60)
print("STEP 4 — Prediction and Kriging variance")

prediction = np.dot(weights, grades)
kriging_var = np.dot(weights, gamma_vec) + lagrange
kriging_std = np.sqrt(kriging_var)

print(f"\nPrediction: Ẑ(s0) = {prediction:.4f} g/t")
print(f"Kriging variance: σ²_K = {kriging_var:.4f} (g/t)²")
print(f"Kriging std dev: σ_K = {kriging_std:.4f} g/t")
print(f"95% prediction interval: [{prediction - 1.96*kriging_std:.4f}, {prediction + 1.96*kriging_std:.4f}] g/t")

var_z = sill  # for nugget=0 spherical model, Var(Z) = sill
kriging_gain = (var_z - kriging_var) / var_z * 100
print(f"\nKriging gain g(s0) = {kriging_gain:.2f}%")
print(f"  (0% = no information gained, 100% = known exactly)")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(f"  Prediction at s0={s0}: {prediction:.2f} g/t")
print(f"  Kriging std dev: ±{kriging_std:.2f} g/t")
print(f"  Kriging gain: {kriging_gain:.1f}%")
print(f"  Weights (sum={np.sum(weights):.4f}): {np.round(weights, 4)}")
print("\nKey insight: weights are equal (1/3 each) because")
print("s0 is equidistant from all three samples.")
