"""
Point Process Simulation Demo
==============================

Simulates and compares:
  1. Homogeneous Poisson Process (CSR)
  2. Matérn Cluster Process
  3. Simple Sequential Inhibition (Hardcore)

Also computes approximate K/L functions for each.

Run with: python 05_point_processes.py
"""

import numpy as np

np.random.seed(42)

# ─────────────────────────────────────────────────────────────────────────────
# 1. HOMOGENEOUS POISSON PROCESS
# ─────────────────────────────────────────────────────────────────────────────

def simulate_poisson(intensity, window=(10, 10)):
    """Simulate a homogeneous Poisson process in a rectangular window."""
    area = window[0] * window[1]
    n_expected = intensity * area
    n_points = np.random.poisson(n_expected)
    x = np.random.uniform(0, window[0], n_points)
    y = np.random.uniform(0, window[1], n_points)
    return np.column_stack([x, y])

# ─────────────────────────────────────────────────────────────────────────────
# 2. MATÉRN CLUSTER PROCESS
# ─────────────────────────────────────────────────────────────────────────────

def simulate_matern_cluster(lambda_parent, lambda_child, radius, window=(10, 10)):
    """
    Matérn cluster process.
    - lambda_parent: intensity of parent process
    - lambda_child:  mean number of children per parent
    - radius:        cluster radius (children uniformly distributed within)
    """
    # Expanded window to avoid edge effects
    expand = radius
    w_exp = (window[0] + 2*expand, window[1] + 2*expand)

    # Generate parents in expanded window
    parents = simulate_poisson(lambda_parent, w_exp)

    children = []
    for p in parents:
        n_children = np.random.poisson(lambda_child)
        # Random distance and angle within radius
        r = radius * np.sqrt(np.random.uniform(0, 1, n_children))
        theta = np.random.uniform(0, 2*np.pi, n_children)
        cx = p[0] + r * np.cos(theta)
        cy = p[1] + r * np.sin(theta)
        for x, y in zip(cx, cy):
            # Keep only children inside original window
            if 0 <= x <= window[0] and 0 <= y <= window[1]:
                children.append([x, y])

    return np.array(children) if children else np.empty((0, 2))

# ─────────────────────────────────────────────────────────────────────────────
# 3. SIMPLE SEQUENTIAL INHIBITION (Hardcore)
# ─────────────────────────────────────────────────────────────────────────────

def simulate_ssi(n_target, hardcore_dist, window=(10, 10), max_attempts=100000):
    """
    Simple Sequential Inhibition.
    Place points one by one, reject if closer than hardcore_dist to any existing point.
    """
    points = []
    attempts = 0
    while len(points) < n_target and attempts < max_attempts:
        x = np.random.uniform(0, window[0])
        y = np.random.uniform(0, window[1])
        candidate = np.array([x, y])
        if len(points) == 0:
            points.append(candidate)
        else:
            pts = np.array(points)
            dists = np.sqrt(np.sum((pts - candidate)**2, axis=1))
            if np.min(dists) >= hardcore_dist:
                points.append(candidate)
        attempts += 1
    return np.array(points)

# ─────────────────────────────────────────────────────────────────────────────
# 4. ESTIMATE K-FUNCTION
# ─────────────────────────────────────────────────────────────────────────────

def estimate_K(points, h_values, window=(10, 10)):
    """Estimate Ripley's K-function (without edge correction for simplicity)."""
    n = len(points)
    area = window[0] * window[1]
    lambda_hat = n / area
    K_values = []
    for h in h_values:
        count = 0
        for i in range(n):
            dists = np.sqrt(np.sum((points - points[i])**2, axis=1))
            count += np.sum((dists > 0) & (dists <= h))
        K_h = count / (n * lambda_hat)
        K_values.append(K_h)
    return np.array(K_values)

# ─────────────────────────────────────────────────────────────────────────────
# SIMULATE ALL THREE
# ─────────────────────────────────────────────────────────────────────────────

window = (10, 10)

print("=" * 60)
print("POINT PROCESS SIMULATION")
print("=" * 60)

# Poisson
pp_poisson = simulate_poisson(intensity=5.0, window=window)
print(f"\n1. Poisson Process")
print(f"   Expected points: {5.0*100:.0f},  Simulated: {len(pp_poisson)}")
print(f"   Complete independence — no spatial structure")

# Matérn Cluster
pp_cluster = simulate_matern_cluster(
    lambda_parent=2, lambda_child=5, radius=1.5, window=window)
print(f"\n2. Matérn Cluster Process")
print(f"   Parents: intensity=2,  Children/parent: ~5,  Radius=1.5")
print(f"   Simulated total children: {len(pp_cluster)}")
print(f"   Points cluster in groups around invisible parents")

# Hardcore (SSI)
pp_hardcore = simulate_ssi(n_target=40, hardcore_dist=0.8, window=window)
print(f"\n3. Hardcore Process (SSI)")
print(f"   Target: 40 points,  Hardcore distance: 0.8")
print(f"   Simulated: {len(pp_hardcore)} points")
print(f"   No two points closer than 0.8 units")

# ─────────────────────────────────────────────────────────────────────────────
# K AND L FUNCTIONS
# ─────────────────────────────────────────────────────────────────────────────

print("\n" + "─" * 60)
print("K-FUNCTION AND L-FUNCTION ESTIMATES")
print("─" * 60)

h_vals = np.array([0.5, 1.0, 1.5, 2.0, 2.5])
K_poisson_theoretical = np.pi * h_vals**2
L_poisson_theoretical = np.zeros_like(h_vals)  # should be 0

K_sim_poisson  = estimate_K(pp_poisson,  h_vals, window)
K_sim_cluster  = estimate_K(pp_cluster,  h_vals, window) if len(pp_cluster) > 5 else K_poisson_theoretical
K_sim_hardcore = estimate_K(pp_hardcore, h_vals, window) if len(pp_hardcore) > 5 else K_poisson_theoretical

L_poisson  = np.sqrt(K_sim_poisson  / np.pi) - h_vals
L_cluster  = np.sqrt(K_sim_cluster  / np.pi) - h_vals
L_hardcore = np.sqrt(K_sim_hardcore / np.pi) - h_vals

print(f"\n{'h':>6} {'K_Poisson(theory)':>20} {'L_Poisson_sim':>16} {'L_Cluster_sim':>16} {'L_Hardcore_sim':>16}")
print("-" * 80)
for i, h in enumerate(h_vals):
    print(f"{h:>6.1f} {K_poisson_theoretical[i]:>20.4f} {L_poisson[i]:>16.4f} {L_cluster[i]:>16.4f} {L_hardcore[i]:>16.4f}")

print(f"""
INTERPRETATION:
  L(h) ≈ 0       → Poisson (CSR) — no spatial structure
  L(h) > 0       → CLUSTERING (Matérn cluster process)
  L(h) < 0       → REGULARITY (Hardcore process)

KEY INSIGHT for exam:
  The L-function is the point process equivalent of the
  normalised covariance function in geostatistics.
  g(h) > 1 ↔ positive spatial correlation of locations
  g(h) < 1 ↔ negative spatial correlation of locations
""")

print("=" * 60)
print("Connection to Geostatistics:")
print("  If each simulated point carried a grade value,")
print("  this would be a MARKED POINT PROCESS.")
print("  The grade values would be the MARKS.")
print("  The variogram of grades = MARK VARIOGRAM.")
print("  Kriging = optimal predictor of marks at unobserved locations.")
print("=" * 60)
