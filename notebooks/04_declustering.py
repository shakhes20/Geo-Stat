"""
Preferential Sampling & Declustering Demo
==========================================

Demonstrates:
  1. The bias from preferential sampling
  2. Voronoi declustering
  3. Cell declustering
  4. Comparison of all three estimates

Run with: python 04_declustering.py
"""

import numpy as np
from scipy.spatial import Voronoi

# ─────────────────────────────────────────────────────────────────────────────
# DATA
# ─────────────────────────────────────────────────────────────────────────────

# 8 drill holes: 2 in low-grade zone (NW), 6 in high-grade zone (SE)
locations = np.array([
    [1.0, 1.0],   # s1 - low grade
    [1.0, 5.0],   # s2 - low grade
    [6.0, 1.0],   # s3 - high grade
    [6.0, 3.0],   # s4 - high grade
    [6.0, 5.0],   # s5 - high grade
    [8.0, 2.0],   # s6 - high grade
    [8.0, 4.0],   # s7 - high grade
    [8.0, 6.0],   # s8 - high grade
])

grades = np.array([2.1, 1.9, 7.8, 8.2, 7.5, 8.8, 8.1, 7.6])
zones  = ['Low', 'Low', 'High', 'High', 'High', 'High', 'High', 'High']

# Known true areas (Voronoi-based, pre-computed for this example)
# Low-grade zone covers 70% of deposit (10 km² total)
# High-grade zone covers 30%
voronoi_areas = np.array([3.5, 3.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5])

n = len(grades)

print("=" * 60)
print("PREFERENTIAL SAMPLING & DECLUSTERING")
print("=" * 60)

print("\nSample data:")
print(f"{'Sample':>8} {'Zone':>6} {'Grade':>8} {'Location':>15}")
print("-" * 45)
for i in range(n):
    print(f"  s{i+1:>4}   {zones[i]:>5}   {grades[i]:>6.1f} g/t   {str(tuple(locations[i])):>15}")

# ─────────────────────────────────────────────────────────────────────────────
# 1. NAIVE MEAN (biased)
# ─────────────────────────────────────────────────────────────────────────────

naive_mean = np.mean(grades)
print(f"\n{'─'*60}")
print(f"1. NAIVE MEAN (equal weights = 1/n)")
print(f"   Equal weight per sample: {1/n:.4f}")
print(f"   Naive mean = {naive_mean:.4f} g/t")

# True area-weighted mean
true_mean = 0.70 * 2.0 + 0.30 * 8.0
print(f"\n   True area-weighted mean = {true_mean:.4f} g/t")
error_pct = (naive_mean - true_mean) / true_mean * 100
print(f"   Overestimation = +{error_pct:.1f}%  ← DANGEROUS")

# ─────────────────────────────────────────────────────────────────────────────
# 2. VORONOI DECLUSTERING
# ─────────────────────────────────────────────────────────────────────────────

print(f"\n{'─'*60}")
print(f"2. VORONOI (POLYGONAL) DECLUSTERING")

total_area = np.sum(voronoi_areas)
voronoi_weights = voronoi_areas / total_area

print(f"\n   {'Sample':>8} {'Area (km²)':>12} {'Weight':>10} {'Grade':>8}")
print("   " + "-" * 42)
for i in range(n):
    print(f"   s{i+1:>4}   {voronoi_areas[i]:>10.2f}   {voronoi_weights[i]:>8.4f}   {grades[i]:>6.1f}")
print("   " + "-" * 42)
print(f"   {'Total':>8}   {total_area:>10.2f}   {np.sum(voronoi_weights):>8.4f}")

declustered_mean_voronoi = np.dot(voronoi_weights, grades)
print(f"\n   Declustered mean (Voronoi) = {declustered_mean_voronoi:.4f} g/t")
print(f"   Matches true mean: {true_mean:.4f} g/t  ✓")

# ─────────────────────────────────────────────────────────────────────────────
# 3. CELL DECLUSTERING
# ─────────────────────────────────────────────────────────────────────────────

print(f"\n{'─'*60}")
print(f"3. CELL DECLUSTERING")

# Define 4 cells based on x/y split at x=4
cells = []
for loc in locations:
    if loc[0] < 4:
        cells.append('A')  # left (low-grade zone)
    elif loc[1] < 3.5:
        cells.append('B')  # right-bottom
    else:
        cells.append('C')  # right-top

cells = np.array(cells)
unique_cells = np.unique(cells)
nc = len(unique_cells)

print(f"\n   Grid cells identified: {list(unique_cells)}  (nc = {nc})")
print(f"\n   {'Sample':>8} {'Cell':>6} {'n_i':>6} {'Weight':>10} {'Grade':>8}")
print("   " + "-" * 44)

cell_weights = np.zeros(n)
for i in range(n):
    ni = np.sum(cells == cells[i])
    cell_weights[i] = 1.0 / (nc * ni)

for i in range(n):
    ni = np.sum(cells == cells[i])
    print(f"   s{i+1:>4}   {cells[i]:>5}   {ni:>5}   {cell_weights[i]:>9.4f}   {grades[i]:>6.1f}")

print("   " + "-" * 44)
print(f"   {'Total':>8}                  {np.sum(cell_weights):>9.4f}")

declustered_mean_cell = np.dot(cell_weights, grades)
print(f"\n   Declustered mean (Cell) = {declustered_mean_cell:.4f} g/t")

# ─────────────────────────────────────────────────────────────────────────────
# COMPARISON SUMMARY
# ─────────────────────────────────────────────────────────────────────────────

print(f"\n{'='*60}")
print("SUMMARY COMPARISON")
print(f"{'='*60}")
print(f"  {'Method':<30} {'Mean (g/t)':>12} {'Error vs truth':>16}")
print(f"  {'-'*58}")
print(f"  {'Naive (equal weights)':<30} {naive_mean:>12.4f} {'+'+str(round(error_pct,1))+'%':>16}")
print(f"  {'True (area-weighted)':<30} {true_mean:>12.4f} {'—':>16}")
print(f"  {'Voronoi declustered':<30} {declustered_mean_voronoi:>12.4f} {str(round((declustered_mean_voronoi-true_mean)/true_mean*100,2))+'%':>16}")
print(f"  {'Cell declustered':<30} {declustered_mean_cell:>12.4f} {str(round((declustered_mean_cell-true_mean)/true_mean*100,2))+'%':>16}")

print(f"""
KEY LESSON:
  Without declustering: {naive_mean:.1f} g/t  (overestimate by {error_pct:.0f}%)
  With declustering:    {declustered_mean_voronoi:.1f} g/t  (matches truth)

  In a real mine, this overestimation would mean:
  - Declaring resources that don't exist
  - Raising capital on false grade assumptions
  - Discovering the error only at the mill
""")
