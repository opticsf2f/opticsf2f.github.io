# One wave: plane or curved

## Refractive index: a plane wave in a medium

Inside a medium of refractive index $n$, the magnitude of the wave vector $k$ is replaced by $nk$ (Optics f2f, Section 2.6, eqns (2.17) and (2.18)):

$$
\mathcal{E} = E_0\,\mathrm{e}^{\mathrm{i}n\mathbf{k}\cdot\mathbf{r}}\,,
$$

so the crests inside the medium are a distance $\lambda/n$ apart. When a plane wave crosses into a medium, the phase must be continuous across the boundary (Section 2.7 and Fig. 2.7). Along the boundary, the crests on the two sides must match: their spacing there is $\lambda/\sin\theta_\mathrm{i}$ outside and $\lambda/(n\sin\theta_\mathrm{t})$ inside, which gives the law of refraction,

$$
\sin\theta_\mathrm{i} = n\sin\theta_\mathrm{t}\,.
$$

<iframe src="refraction.html" title="A plane wave in air entering a medium of refractive index n: the crests close up and the wave turns towards the normal" style="width:100%; height:700px; border:0"></iframe>

**Try:** press **θ<sub>i</sub> = 0** and raise $n$: the wave goes straight on, but its crests close up to $\lambda/n$. Then tilt the incoming wave. The cyan curve, the field along the boundary, is the same on both sides, so the crests meet at the boundary and the wave inside must turn towards the normal. Compare water, glass and diamond: the larger $n$, the more the wave turns.

## Reflection at a surface: Fresnel coefficients and Brewster's angle

At a surface, part of the light is reflected. Conservation of energy, and continuity of the field along the surface, give the share of the field that is reflected (Optics f2f, Section 2.9). It depends on the polarization: s (or $\perp$) when the field is perpendicular to the plane of incidence, p (or $\parallel$) when it lies in that plane. For light going from air into a medium of index $n$ (eqns (2.26) and (2.30)),

$$
\frac{E^\perp_\mathrm{r}}{E^\perp_\mathrm{i}} = \frac{\cos\theta_\mathrm{i}-n\cos\theta_\mathrm{t}}{\cos\theta_\mathrm{i}+n\cos\theta_\mathrm{t}}\,,\qquad
\frac{E^\parallel_\mathrm{r}}{E^\parallel_\mathrm{i}} = \frac{-n\cos\theta_\mathrm{i}+\cos\theta_\mathrm{t}}{n\cos\theta_\mathrm{i}+\cos\theta_\mathrm{t}}\,.
$$

The reflectivity is the square, $R = |E_\mathrm{r}/E_\mathrm{i}|^2$: about 4% for glass at normal incidence (eqn (2.32)). For p polarization, the reflection vanishes at Brewster's angle, $\tan\theta_\mathrm{B} = n$ (Section 2.10). Going the other way, from glass into air, the law of refraction has no solution beyond the critical angle, $\sin\theta_\mathrm{c} = 1/n$: there is no transmitted ray, and all the light is reflected.

<iframe src="fresnel.html" title="Rays from a point source reflecting and refracting at a glass surface, drawn as bright as the share of the power they carry, for s and p polarization" style="width:100%; height:900px; border:0"></iframe>

**Try:** with the source in glass, find the critical angle: beyond it, the rays no longer get out and the reflected rays are at full brightness. Switch to **p polarization** and look along the Brewster line: the reflected rays there disappear. Move the source into air: the reflections are weak, but for p polarization they still vanish at Brewster's angle, now $\tan\theta_\mathrm{B} = n$. Press **Play** to sweep the refractive index.

## A beam at a surface

Real light comes in beams, not infinite plane waves. A beam is a sum of plane waves travelling in slightly different directions, and at a flat surface each one refracts and reflects as in the last two sections. Adding them up gives the exact field of a beam at a surface: the reflected and refracted beams, and the interference between the incident and reflected beams where they overlap.

<iframe src="beam-surface.html" title="A light beam meeting a flat surface between air and glass: the exact reflected and refracted beams, computed as a sum of plane waves" style="width:100%; height:820px; border:0"></iframe>

**Try:** turn the **Reflected wave** off and on to see where the incident and reflected beams interfere. Raise the angle of incidence: the reflected beam grows stronger. Then press **From glass** and go past the critical angle, about $42^\circ$ for $n = 1.5$. The beam is totally reflected, but the field still reaches a little way into the air: an evanescent wave, which dies away within about a wavelength of the surface.

## Dispersion: a prism

The refractive index depends on the wavelength (Optics f2f, Section 2.8 and Fig. 2.8). For glass and water it is larger for blue light than for red, so blue light is refracted more. A prism, which refracts the light twice in the same sense, spreads the colours apart.

<iframe src="prism.html" title="A beam of red, green and blue light refracted by a glass prism, the colours separating after it" style="width:100%; height:860px; border:0"></iframe>

**Try:** set the dispersion to zero: the three colours stay together and the beam leaving the prism is white. Increase the dispersion: blue is turned through a larger angle than red, and the colours fan out. The code for this figure follows the CodeBook notebooks [PrismRefraction](https://opticsf2f.github.io/Opticsf2f_CodeBook/PrismRefraction.html) and [Disp](https://opticsf2f.github.io/Opticsf2f_CodeBook/Disp.html).

## The rainbow

Dispersion in raindrops gives the rainbow. Sunlight enters a drop, reflects once off the back, and comes out again, heading back towards the side the Sun is on. Rays that enter at different heights leave at different angles. The angle has a maximum, about $42^\circ$ from the point directly opposite the Sun, and many rays leave close to it. We see a bright ring at that angle. Because blue light has a slightly larger refractive index, its maximum angle is smaller, about $41^\circ$, so red is on the outside of the bow.

<iframe src="raindrop.html" title="Rays of red, green and blue light entering a raindrop, reflecting once inside and leaving near the rainbow angle" style="width:100%; height:900px; border:0"></iframe>

**Try:** move the highlighted ray from the centre of the drop up towards its edge, and watch the angle at which it leaves on the plot. It rises to about $42^\circ$ and falls again, and near the top of the curve many rays leave at almost the same angle. Press **Exaggerated dispersion** to see the colours separate. Turn on **Other paths**: the light reflected at the front of the drop and the light that passes straight through spread over all angles and form no bow.

## Ideal and real lenses

An ideal thin lens multiplies the field by a phase that depends quadratically on the distance $\rho$ from the axis (Optics f2f, eqn (2.48)):

$$
E^{(L)} = E^{(0)}\,\mathrm{e}^{-\mathrm{i}k\rho^2/2f}\,.
$$

This turns a plane wave into a spherical wave converging on the focus at $z = f$, and a spherical wave diverging from $z = -f$ into a plane wave (Fig. 2.17). More generally it turns a wave diverging from a point at $z = -s_1$ into one converging on an image at $z = s_2$, with $1/s_1 + 1/s_2 = 1/f$ (Fig. 2.18).

A real lens is a piece of glass with spherical surfaces, and it is only ideal near the axis. In the figure, the white lines are the wave fronts the ideal thin lens would give, and the colour behind them is the wave computed through a real glass lens. The lens is biconvex, with both surfaces of radius $R$, so its thin-lens focal length is $f = R/[2(n - 1)] = R$ for $n = 1.5$. Making $R$ smaller makes the lens stronger, but also thicker and more strongly curved at its edges.

<iframe src="lens.html" title="Ideal and real lenses: focusing, collimation and imaging, with the ideal thin-lens wave fronts drawn over the wave through a real glass lens" style="width:100%; height:760px; border:0"></iframe>

**Try:** start with a weak lens (curvature slider to the left). In all three modes, **Focus**, **Collimate** and **Image**, the colours follow the white lines: the real lens behaves like the ideal one. Now increase the curvature. The real wave fronts after the lens stop being circles, and the light no longer meets at a single point. Turn on **Rays**: the rays near the edge of the lens are bent too much and cross the axis too early (spherical aberration). Rays near the axis cross a little beyond $f$, because the lens is no longer thin. In **Collimate**, the light leaving a strong lens is no longer a plane wave: its edges converge.

## The anaclastic lens

The spherical aberration of a real lens is not inevitable: it comes from using spherical surfaces. Around 984, Ibn Sahl worked out the shape of a lens that brings a plane wave to a perfect focus (Optics f2f, Section 2.15 and Fig. 2.15). Its first surface is an **ellipse**. A plane wave entering glass of index $n$ through an ellipse with eccentricity $e = 1/n$ becomes a spherical wave inside the glass, converging on the far focus of the ellipse. Its second surface is a **sphere** centred on that same focus. The converging wave meets this surface at right angles everywhere, so it leaves the glass without being bent again and comes to a focus in the air beyond.

The figure computes the wave through the lens. The first surface is a conic of radius $R$ at its vertex,

$$
z = \frac{\rho^2/R}{1 + \sqrt{1 - (1 + K)\rho^2/R^2}}\,,
$$

where $\rho$ is the distance from the axis and $K$ is the conic constant: $K = 0$ is a sphere, $-1 < K < 0$ an ellipse with eccentricity $e = \sqrt{-K}$, and $K = -1$ a parabola. The anaclastic lens has $K = -1/n^2$, which is $-0.44$ for glass with $n = 1.5$. The + marks its focus.

<iframe src="anaclastic.html" title="The anaclastic lens: a plane wave focused by a lens whose first surface can be changed from a sphere to an ellipse to a parabola" style="width:100%; height:700px; border:0"></iframe>

**Try:** start with the ellipse and turn on **Rays**: every ray passes through the focus, and the wave fronts after the lens are circles centred on it. Press **Sphere**: the rays near the edge are bent too much and cross the axis about $12\lambda$ before the focus, and the light spreads into a bright, curved caustic instead of a single spot. Press **Parabola**: now the edge rays are bent too little and cross beyond the focus. Make the beam narrower: the error shrinks quickly, because near the axis all three shapes are almost the same. Turn on **Intensity** to see where the light is brightest.

## Python code

The Python code for this chapter is in the [Code Book, Chapter 2](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter2.html).
