# Light as a wave

## A plane wave at an angle: spatial frequency

A plane wave of wavelength $\lambda$ travelling in the $x$–$z$ plane, at an angle $\theta$ to the $z$ axis, has electric field

$$
E(x, z, t) = E_0 \cos\left(kx\sin\theta + kz\cos\theta - \omega t + \phi_0\right), \qquad k = \frac{2\pi}{\lambda}.
$$

The crests are straight lines, one wavelength apart, at right angles to the direction of travel. Now look along a line across the beam, the $x$ axis ($z = 0$). At one moment the field there is

$$
E(x, 0, 0) = E_0 \cos\left(2\pi u x + \phi_0\right), \qquad u = \frac{\sin\theta}{\lambda}.
$$

The field repeats every $1/|u| = \lambda/|\sin\theta|$ along $x$. The number of cycles per unit length, $u$, is the **spatial frequency**. A wave travelling straight along $z$ has $u = 0$: the field is the same all the way across. The more the wave is tilted, the faster the field varies across $x$, up to $u = 1/\lambda$ for a wave travelling along $x$ itself.

Along the $z$ axis ($x = 0$) the field also repeats, with spatial frequency

$$
w = \frac{\cos\theta}{\lambda},
$$

so the whole wave can be written $E = E_0\cos(2\pi u x + 2\pi w z - \omega t + \phi_0)$. Tilting the wave moves spatial frequency from $z$ to $x$, but the total is fixed:

$$
u^2 + w^2 = \frac{1}{\lambda^2}.
$$

Straight ahead, $w = 1/\lambda$ and $u = 0$; at $\theta = 45^\circ$, $u = w = 1/(\sqrt{2}\lambda)$.

This is the link between direction and pattern at the heart of Fourier optics: **each spatial frequency across a plane belongs to a plane wave travelling at one angle**. A pattern with fine detail contains high spatial frequencies, so it sends light out at large angles.

<iframe src="plane-wave-angle.html" title="A plane wave at an angle: its wavefronts, the real part of its field along the x and z axes, and the phasor at the origin" style="width:100%; height:640px; border:0"></iframe>

**Try:** set $\theta = 0$: the field along $x$ (cyan) is flat, and the field along $z$ (yellow) repeats every $\lambda$. Increase $\theta$ and watch the period along $x$ shrink while the period along $z$ grows; at $\theta = 30^\circ$ the period along $x$ is exactly $2\lambda$. Press **θ = 45°**: the two periods are equal, $\sqrt{2}\lambda$. Press **Play** to see the crests move: both patterns slide, but their periods stay the same.

**The phase.** The slider $\phi_0$ shifts the whole pattern without changing its spatial frequencies: it sets the value of the field at the origin. The small dial at the top right shows this as a **phasor**, an arrow at angle $\phi_0$ whose projection on the real axis is the field at the origin. Press **Play** and the arrow turns: the field at the origin is $E_0\cos(\phi_0 - \omega t)$. Phasors are introduced properly in {ref}`phasors`.

**The same wave as a surface.** Instead of colours, we can plot the real part of the field as the height of a surface over the $xz$ plane, as in Optics f2f, Fig. 2.5. The ridges are the crests. Along the edge at $z = 0$ the surface traces $E_0\cos(2\pi ux + \phi_0)$ (cyan), and along the edge at $x = 0$ it traces $E_0\cos(2\pi wz + \phi_0)$ (yellow).

<iframe src="plane-wave-surface.html" title="Surface plot of a plane wave at an angle: the height is the real part of the field over the xz plane" style="width:100%; height:640px; border:0"></iframe>

**Try:** drag the picture to turn it. Press **View from above** to get back the colour map of the first figure, and **View along *x*** to see the wave side on. Change $\theta$: at $\theta = 0$ the cyan edge is flat, and at $\theta = 45^\circ$ the two edges have the same period.

## Real fields and complex notation

The figure plots a **real** field: red where $E > 0$, blue where $E < 0$. A field you could measure is always real.

It is much easier to calculate with complex exponentials than with cosines, so we usually write

$$
E = \mathrm{Re}\left[\mathcal{E}\right], \qquad \mathcal{E} = \mathcal{E}_0\, \mathrm{e}^{\mathrm{i}(kx\sin\theta + kz\cos\theta - \omega t)}, \qquad \mathcal{E}_0 = E_0\,\mathrm{e}^{\mathrm{i}\phi_0}.
$$

The complex amplitude $\mathcal{E}_0$ carries the size and the phase of the wave together, and adding waves, shifting them or differentiating them is just algebra with exponentials. But $\mathcal{E}$ itself is not the field. Two rules:

- **To draw or measure the field, take the real part.** Every plot of a field on this site, like the one above, shows $\mathrm{Re}[\mathcal{E}]$; the label on the axis says so.
- **Take the real part only at the end, and only of linear results.** Sums are safe: $\mathrm{Re}[\mathcal{E}_1] + \mathrm{Re}[\mathcal{E}_2] = \mathrm{Re}[\mathcal{E}_1 + \mathcal{E}_2]$. Products are not: $\mathrm{Re}[\mathcal{E}_1]\,\mathrm{Re}[\mathcal{E}_2] \neq \mathrm{Re}[\mathcal{E}_1\mathcal{E}_2]$. The intensity, for example, is the time average of $E^2$, which is $\tfrac{1}{2}|\mathcal{E}|^2$, not $\mathrm{Re}[\mathcal{E}^2]$.

(phasors)=
## Phasors

A complex number is an arrow in the complex plane. For a wave travelling along $z$,

$$
\frac{\mathcal{E}}{\mathcal{E}_0} = \mathrm{e}^{\mathrm{i}(kz - \omega t)},
$$

so at one point, say $z = 0$, the field is the arrow $\mathrm{e}^{-\mathrm{i}\omega t}$: length 1, turning **clockwise** once every period $T = \lambda/c$. This arrow is a **phasor**. For yellow light, $\lambda = 580$&nbsp;nm, it turns once every 1.93&nbsp;fs, about $5 \times 10^{14}$ times a second.

The phasor has two shadows. Its projection on the real axis is the field we measure, $\mathrm{Re}[\mathcal{E}]/\mathcal{E}_0 = \cos(kz - \omega t)$. Its projection on the imaginary axis is $\mathrm{Im}[\mathcal{E}]/\mathcal{E}_0 = \sin(kz - \omega t)$: the same wave, a quarter of a period behind. The figure draws both against $z$, with the real part turned on its side, below the phasor, so each projection lines up with the tip of the arrow.

<iframe src="phasor.html" title="A phasor turning in the complex plane, and the real and imaginary parts of the wave" style="width:100%; height:640px; border:0"></iframe>

**Try:** press **Play**. The phasor turns clockwise, and both waves move towards $+z$. Stop at $\omega t = 90^\circ$: the phasor points straight down, so the real part at $z = 0$ is zero and the imaginary part is $-1$. Moving along $z$ at a fixed time turns the phasor the other way, anticlockwise, by $kz$: one full turn per wavelength.

Phasors make adding waves a matter of adding arrows: the length of the sum gives the amplitude, and its angle gives the phase. We use them for interference in Chapter 3, and for adding many waves in Chapters 5 and 6.

## When is the field a scalar?

The electric field is a vector, but most of this site treats it as a single number, $E$. This **scalar approximation** works when the light travels close to one direction, say $z$, and is polarized across it, along $x$.

The field of a light wave is always at right angles to its direction of travel: in free space $\nabla \cdot \mathbf{E} = 0$, so for each plane wave $\mathbf{k} \cdot \mathbf{E} = 0$. A plane wave travelling at an angle $\theta$ to $z$ in the $x$–$z$ plane, polarized in that plane, therefore has

$$
\frac{E_z}{E_x} = -\tan\theta .
$$

When a lens focuses a beam, the light near the edge converges on the axis at an angle, and the field there tilts. The figure shows this: a beam polarized along $x$ is focused by a lens, and the lower panel shows the component $E_z$ that appears, on the same scale as $E_x$. Each plane wave in the beam is given its own $E_z = -(k_x/k_z)E_x$.

<iframe src="scalar-focus.html" title="A gaussian beam focused by a lens: the transverse field E_x and the longitudinal field E_z" style="width:100%; height:760px; border:0"></iframe>

**Try:** with the widest beam, $w_0 = 10\lambda$, the lens focuses strongly and $E_z$ reaches about 14% of $E_x$, or 2% in intensity, $I_z/I_x = (E_z/E_x)^2$; turn up the **$E_z$ brightness** to see its pattern: it is zero on the axis, and has opposite signs above and below. Make the beam narrower: the focus is weaker and $E_z$ falls, to about 7% at $w_0 = 3\lambda$. Make it very narrow, $w_0 = 1\lambda$, and $E_z$ grows again: a beam only a wavelength wide spreads out at large angles all by itself.

The ratio $|E_z|/|E_x|$ is roughly the angle, in radians, at which the light crosses the axis. For the gentle angles of most optical systems it is small and a scalar field is enough. For tight focusing, as in a microscope objective or an optical tweezer, it is not, and we need the full vector field (Chapter 12).

## Python code

The Python code for this chapter is in the [Code Book, Chapter 1](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter1.html), including the [phasor figure](https://opticsf2f.github.io/Opticsf2f_CodeBook/Phasors.html).
