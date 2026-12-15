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


# 1 Light as a wave: a tilted plane wave as a surface plot, drawn as in interactive/plane-wave-surface.html
# (after Optics f2f, Fig. 2.5): height = Re E, red/blue with shading, cyan and yellow edges
from matplotlib.collections import PolyCollection
def ch01():
    LZ, LX, N, A = 4.0, 4.0, 90, .55
    az, el = -.62, .62
    t = np.radians(30); kx, kz = np.sin(t), np.cos(t)
    ca, sa, ce, se = np.cos(az), np.sin(az), np.cos(el), np.sin(el)
    def proj(z, x, h):
        z = z - LZ / 2; x = x - LX / 2
        p = z * ca - x * sa; q = z * sa + x * ca
        return p, h * ce + q * se, q * ce - h * se
    f = lambda z, x: np.cos(2 * np.pi * (x * kx + z * kz))
    zz, xx = np.meshgrid(np.linspace(0, LZ, N + 1), np.linspace(0, LX, N + 1))
    V = f(zz, xx); P, Q, D = proj(zz, xx, A * V)
    L = np.array([-.45, -.35, .82]); L /= np.linalg.norm(L)
    polys, cols, dep = [], [], []
    dd = LZ / N
    for j in range(N):
        for i in range(N):
            a, b, c, d = (j, i), (j, i + 1), (j + 1, i + 1), (j + 1, i)
            v = (V[a] + V[b] + V[c] + V[d]) / 4
            dz = A * (V[b] + V[c] - V[a] - V[d]) / (2 * dd); dx = A * (V[d] + V[c] - V[a] - V[b]) / (2 * dd)
            lam = max(0, (-dz * L[0] - dx * L[1] + L[2]) / np.sqrt(dz * dz + dx * dx + 1))
            sh = .45 + .55 * lam; m = abs(v); hi = (.3 + .7 * m) * sh; lo = 30 / 255 * sh
            cols.append((hi if v > 0 else lo, lo, hi if v < 0 else lo))
            polys.append([(P[k], Q[k]) for k in (a, b, c, d)])
            dep.append(D[j, i] + D[j + 1, i + 1])
    order = np.argsort(dep)[::-1]
    fig, ax = canvas()
    ax.add_collection(PolyCollection([polys[k] for k in order], facecolors=[cols[k] for k in order],
                                     edgecolors=[cols[k] for k in order], linewidths=.4))
    s = np.linspace(0, 1, 300)
    for zs, xs, col in ((0 * s, s * LX, CYAN), (s * LZ, 0 * s, YELLOW)):
        p, q, _ = proj(zs, xs, A * f(zs, xs))
        ax.plot(p, q, color="k", lw=6, solid_capstyle="round"); ax.plot(p, q, color=col, lw=3, solid_capstyle="round")
    ps = P.ravel(); qs = Q.ravel()
    pc, qc, sp, sq = (max(ps) + min(ps)) / 2, (max(qs) + min(qs)) / 2, max(ps) - min(ps), max(qs) - min(qs)
    s_ = max(sp / (W - 16), sq / (H - 16))
    ax.set_xlim(pc - s_ * W / 2, pc + s_ * W / 2); ax.set_ylim(qc - s_ * H / 2, qc + s_ * H / 2)
    save(fig, 1)
ch01()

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

# 5 Fresnel and Fraunhofer: light through a slit (intensity). A wide box, so nothing wraps round,
# and a short z range, from the near field (the slit's shadow) to the start of the far field.
N = 8192; x = np.linspace(-240, 240, N, endpoint=False); dx = x[1] - x[0]; kx = 2 * np.pi * np.fft.fftfreq(N, dx)
E0 = (np.abs(x) < 6).astype(complex); kz = np.sqrt((2 * np.pi) ** 2 - kx ** 2 + 0j); A0 = np.fft.fft(E0)
zs = np.linspace(0, 110, 480); keep = np.abs(x) < 110 * H / W / 2 * 1.0 + 0
keep = np.abs(x) < 17
I = np.array([np.abs(np.fft.ifft(A0 * np.exp(1j * kz * z)))[keep] ** 2 for z in zs]).T
fig, ax = canvas(); field(ax, np.clip(I / 1.6, 0, 1) ** .8, YEL, 0, 1); save(fig, 5)

# 6 Fourier: the letter M and its Fourier transform (tools/captures/m-fourier.png, supplied by the author)
from PIL import Image  # noqa: E402
CAP = os.path.join(os.path.dirname(__file__), "captures")
im = Image.open(os.path.join(CAP, "m-fourier.png")).convert("RGB")
th = Image.new("RGB", (W, H), "black"); s = 234
for k, (c0, c1) in enumerate([(2, 388), (412, 797)]):
    th.paste(im.crop((c0, 7, c1, 392)).resize((s, s), Image.LANCZOS), (4 + k * (s + 4), (H - s) // 2))
th.save(os.path.join(OUT, "ch06.png"))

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

# 9 Imaging: a strand of DNA, perfect and as the microscope sees it (from the lecture figure dna-psf.html)
from PIL import Image  # noqa: E402
CAP = os.path.join(os.path.dirname(__file__), "captures")
im = Image.open(os.path.join(CAP, "dna-full.png")).convert("RGB")
left = im.crop((180, 150, 520, 620)); right = im.crop((1400, 150, 1740, 620))     # strand regions, 340 x 470
th = Image.new("RGB", (W, H), "black")
for k, part in enumerate((left, right)):
    part = part.resize((int(340 * H / 470), H), Image.LANCZOS); th.paste(part, (k * W // 2 + (W // 2 - part.width) // 2, 0))
th.save(os.path.join(OUT, "ch09.png"))

# 10 Spatial filtering: the stick man, its Fourier plane with a bar across it, and the filtered image
# (one column of the frame grid tools/captures/stick-frames.webp, from the stick-man figure)
im = Image.open(os.path.join(CAP, "stick-frames.webp")).convert("RGB")
th = Image.new("RGB", (W, H), "black"); s = 156
for k, (r0, r1) in enumerate([(4, 195), (206, 398), (409, 599)]):
    p = im.crop((804 + 3, r0 + 3, 996 - 3, r1 - 3)).resize((s, s), Image.LANCZOS)
    th.paste(p, (3 + k * (s + 6), (H - s) // 2))
th.save(os.path.join(OUT, "ch10.png"))

# 11 Beams and guides: a plano-convex lens focusing light, the field red/blue, with the rays traced through it
lam, n_g = 1.0, 1.9
N = 4096; dx = .03; x = (np.arange(N) - N / 2) * dx; kx = 2 * np.pi * np.fft.fftfreq(N, dx)
Rs, zv, h = 10.8, 1.0, 8.5                                   # sphere radius, vertex, half-aperture
zc = zv + Rs; zp = zc - np.sqrt(Rs ** 2 - h ** 2)            # the plane face
dz = .025; ZM = 30.0; steps = int(ZM / dz)
kzf = np.sqrt((2 * np.pi) ** 2 - kx ** 2 + 0j); P = np.exp(1j * kzf * dz) * (np.abs(kx) < 2 * np.pi)
xr = ZM * H / W / 2; keep = np.abs(x) < xr


def lens_run(Z0):
    """Propagate from z = Z0 to Z0 + ZM; return the field (every other step) and the on-axis |E|."""
    E = np.exp(-(x / 5.2) ** 2).astype(complex)       # gaussian, well inside the lens: no clipping, no side lobes
    frames, axis = [], []
    for s in range(steps):
        z = Z0 + (s + .5) * dz
        inside = (np.abs(x) < h) & (z < zp) & ((z - zc) ** 2 + x ** 2 < Rs ** 2)
        E = np.fft.ifft(np.fft.fft(E) * P) * np.exp(1j * 2 * np.pi * (n_g - 1) * dz * inside)
        axis.append(abs(E[N // 2]))
        if s % 2 == 0: frames.append(E[keep][::2])
    return np.array(frames).T, np.array(axis)


_, ax0 = lens_run(0.0); zf = (np.argmax(ax0) + .5) * dz     # where the focus is
Z0 = zf - ZM / 2                                            # start so that the focus is in the middle
F, _ = lens_run(Z0); amp = 1.0                              # scale to the input peak: the focus saturates
fig, ax = canvas()
ax.imshow(np.tanh(1.4 * np.real(F) / amp), cmap=RB, vmin=-1, vmax=1, origin="lower", aspect="auto", extent=[Z0, Z0 + ZM, -xr, xr], interpolation="bilinear")
zz = np.linspace(zv, zp, 200); xx = np.sqrt(np.clip(Rs ** 2 - (zz - zc) ** 2, 0, None))
ax.fill_between(zz, -np.minimum(xx, h), np.minimum(xx, h), color="white", alpha=.18, lw=0)
for y0 in np.linspace(-6.6, 6.6, 15):                       # rays: refract at the sphere, then at the plane
    zs_ = zc - np.sqrt(Rs ** 2 - y0 ** 2); nrm = np.array([zs_ - zc, y0]) / Rs; d = np.array([1.0, 0.0])
    c1 = -nrm @ d; r = 1 / n_g; d2 = r * d + (r * c1 - np.sqrt(1 - r ** 2 * (1 - c1 ** 2))) * nrm
    t = (zp - zs_) / d2[0]; yp = y0 + t * d2[1]
    s1 = n_g * d2[1]; d3 = np.array([np.sqrt(1 - s1 ** 2), s1]); t3 = (Z0 + ZM - zp) / d3[0]
    ax.plot([Z0, zs_, zp, Z0 + ZM], [y0, y0, yp, yp + t3 * d3[1]], color="white", lw=.8, alpha=.35)
ax.set_xlim(Z0, Z0 + ZM); ax.set_ylim(-xr, xr); save(fig, 11)
print("ch11 focus at z =", round(zf, 2), "window starts at", round(Z0, 2))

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
