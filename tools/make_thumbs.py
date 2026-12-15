"""Thumbnails for the contents page: one small picture per chapter, in the site's figure colours
(fields red/blue on black, one-colour light yellow on black, extra curves cyan and yellow).

Run from the site folder:  .venv/bin/python tools/make_thumbs.py
Writes _static/thumbs/chNN.png (480 x 300 px).
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

OUT = os.path.join(os.path.dirname(__file__), "..", "_static", "thumbs")
os.makedirs(OUT, exist_ok=True)
W, H = 480, 300
RB = LinearSegmentedColormap.from_list("rb", [(0, (0, 0, 1)), (.5, (0, 0, 0)), (1, (1, 0, 0))])
YEL = LinearSegmentedColormap.from_list("y", [(0, (0, 0, 0)), (1, (1, .88, 0))])
CYAN, YELLOW = "#00FFFF", "#FFE000"


def canvas():
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor="k")
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_facecolor("k"); ax.axis("off")
    return fig, ax


def save(fig, n):
    fig.savefig(os.path.join(OUT, f"ch{n:02d}.png"), facecolor="k"); plt.close(fig)


def grid(xr=8, n=480):
    x = np.linspace(-xr, xr, n); y = np.linspace(-xr * H / W, xr * H / W, int(n * H / W))
    return np.meshgrid(x, y)


def field(ax, f, cmap=RB, vmin=-1, vmax=1, ext=None):
    ax.imshow(f, cmap=cmap, vmin=vmin, vmax=vmax, origin="lower", aspect="auto", extent=ext, interpolation="bilinear")


# 1 Light as a wave: a tilted plane wave, with the field along x and z
fig, ax = canvas(); Z, X = grid(3)
t = np.radians(30); field(ax, np.cos(2 * np.pi * (X * np.sin(t) + Z * np.cos(t))), ext=[-3, 3, -1.875, 1.875])
z = np.linspace(-3, 3, 400); ax.plot(z, .45 * np.cos(2 * np.pi * z * np.cos(t)), color=YELLOW, lw=3)
x = np.linspace(-1.875, 1.875, 400); ax.plot(.45 * np.cos(2 * np.pi * x * np.sin(t)), x, color=CYAN, lw=3)
ax.set_xlim(-3, 3); ax.set_ylim(-1.875, 1.875); save(fig, 1)

# 2 One wave: plane or curved: circular waves from a point
fig, ax = canvas(); Z, X = grid(8); R = np.hypot(Z + 9, X)
field(ax, np.cos(2 * np.pi * R) / np.sqrt(R / 4)); save(fig, 2)

# 3 Two waves: interference of two point sources
fig, ax = canvas(); Z, X = grid(8); d = 1.5
f = sum(np.cos(2 * np.pi * np.hypot(Z + 9, X - s)) / np.sqrt(np.hypot(Z + 9, X - s) / 4) for s in (-d, d)) / 2
field(ax, f); save(fig, 3)

# 4 Polarization: ellipses traced by the field, from linear through elliptical to circular
fig, ax = canvas(); ph = np.linspace(0, 2 * np.pi, 300)
for i, dl in enumerate(np.linspace(0, np.pi, 5)):
    cx = -6.4 + 3.2 * i
    ax.plot(cx + 1.2 * np.cos(ph), 1.2 * np.cos(ph - dl), color=CYAN if i % 2 == 0 else YELLOW, lw=3)
ax.set_xlim(-8, 8); ax.set_ylim(-5, 5); ax.set_aspect("equal"); save(fig, 4)

# 5 Fresnel and Fraunhofer: light through a slit, propagated with the angular spectrum (intensity)
N = 2048; x = np.linspace(-60, 60, N); dx = x[1] - x[0]; kx = 2 * np.pi * np.fft.fftfreq(N, dx)
E0 = (np.abs(x) < 6).astype(complex); kz = np.sqrt((2 * np.pi) ** 2 - kx ** 2 + 0j)
zs = np.linspace(0, 400, 480); I = np.array([np.abs(np.fft.ifft(np.fft.fft(E0) * np.exp(1j * kz * z))) ** 2 for z in zs]).T
keep = np.abs(x) < 24; fig, ax = canvas(); field(ax, I[keep] / I[keep].max() * 1.6, YEL, 0, 1); save(fig, 5)

# 6 Fourier: the far field of a square aperture, |sinc|^2 in two dimensions, on a log scale
fig, ax = canvas(); U, V = grid(4)
I = (np.sinc(U) * np.sinc(V)) ** 2; field(ax, np.clip(1 + np.log10(I + 1e-6) / 4, 0, 1), YEL, 0, 1); save(fig, 6)

# 7 Time domain: a chirped pulse, its carrier red/blue and its envelope yellow
fig, ax = canvas(); tt = np.linspace(-8, 8, 2000); env = np.exp(-tt ** 2 / 8)
ax.fill_between(tt, -2, 2, color="k")
for a in (1, -1): ax.plot(tt, a * env, color=YELLOW, lw=2.5)
c = env * np.cos(2 * np.pi * (1.2 * tt + .12 * tt ** 2))
from matplotlib.collections import LineCollection  # noqa: E402
seg = np.stack([np.column_stack([tt[:-1], c[:-1]]), np.column_stack([tt[1:], c[1:]])], axis=1)
lc = LineCollection(seg, cmap=LinearSegmentedColormap.from_list("rb2", [(0, (0, .35, 1)), (.5, (.6, .6, .6)), (1, (1, .15, .15))]), lw=2.2)
lc.set_array((c[:-1] + c[1:]) / 2); lc.set_clim(-1, 1); ax.add_collection(lc)
ax.set_xlim(-8, 8); ax.set_ylim(-1.3, 1.3); save(fig, 7)

# 8 Coherence: laser speckle
rng = np.random.default_rng(3); n = 512
P = np.zeros((n, n), complex); yy, xx = np.mgrid[-n // 2:n // 2, -n // 2:n // 2]
P[np.hypot(xx, yy) < 40] = np.exp(2j * np.pi * rng.random((n, n)))[np.hypot(xx, yy) < 40]
S = np.abs(np.fft.fft2(np.fft.ifftshift(P))) ** 2; S = S[:int(n * H / W), :]
fig, ax = canvas(); field(ax, S / S.mean() / 3, YEL, 0, 1); save(fig, 8)

# 9 Imaging: two point images (Airy patterns) at the resolution limit
from scipy.special import j1  # noqa: E402
fig, ax = canvas(); Z, X = grid(8)
airy = lambda r: (2 * j1(np.pi * r + 1e-9) / (np.pi * r + 1e-9)) ** 2
I = airy(np.hypot(Z + 1.22 / 2 * 3, X) / 1.5 * 1) + airy(np.hypot(Z - 1.22 / 2 * 3, X) / 1.5)
field(ax, np.clip(I, 0, 1) ** .6, YEL, 0, 1); save(fig, 9)

# 10 Spatial filtering: a grating's diffraction orders, and the image they rebuild
fig, ax = canvas(); Z, X = grid(8)
spots = sum(np.exp(-((Z - 2.2 * m) ** 2 + (X - 2.2) ** 2) / .25) * min(1, 3 * np.sinc(m / 2) ** 2) for m in range(-3, 4))
img = (np.cos(2 * np.pi * Z / 2.4) > 0) * (X < -.6) * (X > -4.2) * 1.0
field(ax, np.clip(spots * 1.2 + .8 * img, 0, 1), YEL, 0, 1); save(fig, 10)

# 11 Beams and guides: a gaussian beam through its focus (intensity)
fig, ax = canvas(); Z, X = grid(8); zR = 3.0; w = .9 * np.sqrt(1 + (Z / zR) ** 2)
field(ax, (.9 / w) ** 2 * np.exp(-2 * X ** 2 / w ** 2) * 1.2, YEL, 0, 1); save(fig, 11)

# 12 Vector light fields: radial polarization, a ring of light with the field pointing outwards
fig, ax = canvas(); Z, X = grid(5); r2 = Z ** 2 + X ** 2
field(ax, r2 * np.exp(-r2 / 2.2) / (2.2 / np.e) * 1.1, YEL, 0, 1, ext=[-5, 5, -3.125, 3.125])
for a in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    r0 = 1.48; ax.annotate("", xy=((r0 + .9) * np.cos(a), (r0 + .9) * np.sin(a)), xytext=(r0 * np.cos(a), r0 * np.sin(a)),
                           arrowprops=dict(arrowstyle="-|>", color=CYAN, lw=2))
ax.set_xlim(-5, 5); ax.set_ylim(-3.125, 3.125); save(fig, 12)

# 13 Light and matter: absorption and dispersion near a resonance
fig, ax = canvas(); d = np.linspace(-8, 8, 600)
ax.plot(d, 1 / (1 + d ** 2), color=YELLOW, lw=3.5); ax.plot(d, -d / (1 + d ** 2), color=CYAN, lw=3.5)
ax.axhline(0, color="w", lw=.8, alpha=.5); ax.set_xlim(-8, 8); ax.set_ylim(-.75, 1.15); save(fig, 13)
print("ok")
