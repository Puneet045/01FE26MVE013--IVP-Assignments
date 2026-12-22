import numpy as np
import matplotlib.pyplot as plt

# Frequency values from 0 to pi in steps of pi/8 (9 values)
omegas = np.arange(0, np.pi + 1e-9, np.pi / 8)
N = 32  # Number of spatial samples

# ---------------------------------------------------------
# Part A: 1D Cosine Signal Plot
# ---------------------------------------------------------
n = np.arange(N)
plt.figure(figsize=(12, 8))
for idx, w1 in enumerate(omegas):
    x_1d = np.cos(w1 * n)
    plt.subplot(3, 3, idx + 1)
    plt.stem(n, x_1d)
    plt.title(f'1D: $\\omega_1 = {idx}\\pi/8$')
    plt.ylim([-1.2, 1.2])
    plt.grid(True, alpha=0.3)

plt.suptitle('1D Cosine Signals: $\\cos(\\omega_1 n)$', fontsize=14)
plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# Part B: 2D Cosine Signal Plot (9x9 Grid of all w1, w2 pairs)
# ---------------------------------------------------------
n1 = np.arange(N)
n2 = np.arange(N)
N2, N1 = np.meshgrid(n2, n1)

fig, axes = plt.subplots(len(omegas), len(omegas), figsize=(12, 12))
for i, w1 in enumerate(omegas):
    for j, w2 in enumerate(omegas):
        f_2d = np.cos(w1 * N1 + w2 * N2)
        axes[i, j].imshow(f_2d, cmap='gray', vmin=-1, vmax=1)
        axes[i, j].axis('off')
        if i == 0:
            axes[i, j].set_title(f'$\\omega_2={j}\\pi/8$', fontsize=8)
        if j == 0:
            axes[i, j].set_ylabel(f'$\\omega_1={i}\\pi/8$', fontsize=8)

plt.suptitle('2D Cosine Signals: $\\cos(\\omega_1 n_1 + \\omega_2 n_2)$', fontsize=14)
plt.tight_layout()
plt.show()