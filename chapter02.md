# One wave: plane or curved

## Plane and spherical waves

This chapter is about one wave at a time, and the two shapes it most often takes (Optics f2f, Section 2.2 and Fig. 2.1). A **plane wave** has flat wave fronts: in any plane at right angles to its direction of travel, the phase is the same everywhere. In the scalar approximation (eqn (2.10)),

$$
\mathcal{E} = E_0\,\mathrm{e}^{\mathrm{i}(k_x x + k_y y + k_z z)}\,.
$$

A **spherical wave** spreads out from a point source. Its wave fronts are spheres centred on the source, with a radius of curvature equal to the distance $r'$ from the source (eqn (2.33)),

$$
\mathcal{E} = \frac{E_\mathrm{s}}{\mathrm{i}kr'}\,\mathrm{e}^{\mathrm{i}(kr' - \omega t)}\,.
$$

The amplitude falls as $1/r'$, because the same power is spread over a sphere whose area grows as $r'^2$. Along the direction of travel the two waves change phase in the same way; across it, the plane wave's phase is uniform, while the spherical wave's phase changes with the distance $\rho$ from the axis, by about $k\rho^2/2r'$.

This is the yellow line in the figure: across the front of the spherical wave, the phase grows with the square of the distance from the axis,

$$
\mathcal{E} \propto \mathrm{e}^{\mathrm{i}k\rho^2/2r'}\,,
$$

which is why the oscillations get closer together further out. We call this a **quadratic phase**. It turns up again and again in optics: a lens imposes one (see *Paraxial optics and the geometry of a lens* below), and it is at the heart of Fresnel diffraction ([Chapter 5](chapter05.md)).

<iframe src="plane-spherical.html" title="Surface plots of a plane wave and a spherical wave, side by side, with the source distance adjustable" style="width:100%; height:820px; border:0"></iframe>

**Try:** drag the picture to turn it, and compare the yellow lines across the front edge: flat for the plane wave, curved for the spherical wave. Then move the source back. Far from its source, a spherical wave is very nearly a plane wave over any small region (Fig. 2.2).

We start with plane waves: how they travel into a medium and inside it, how they are reflected at a surface and by thin films, and how a medium whose refractive index depends on the colour separates white light. At the end of the chapter we put the two shapes together: a piece of glass shaped as a lens converts a plane wave into a spherical wave, and a spherical wave back into a plane wave.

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

## Reflection at a surface: Fresnel coefficients

At a surface, part of the light is reflected. Conservation of energy, and continuity of the field along the surface, give the share of the field that is reflected (Optics f2f, Section 2.9). It depends on the polarization: s (or $\perp$) when the field is perpendicular to the plane of incidence, p (or $\parallel$) when it lies in that plane. For light going from air into a medium of index $n$ (eqns (2.26) and (2.30)),

$$
\frac{E^\perp_\mathrm{r}}{E^\perp_\mathrm{i}} = \frac{\cos\theta_\mathrm{i}-n\cos\theta_\mathrm{t}}{\cos\theta_\mathrm{i}+n\cos\theta_\mathrm{t}}\,,\qquad
\frac{E^\parallel_\mathrm{r}}{E^\parallel_\mathrm{i}} = \frac{-n\cos\theta_\mathrm{i}+\cos\theta_\mathrm{t}}{n\cos\theta_\mathrm{i}+\cos\theta_\mathrm{t}}\,.
$$

The reflectivity is the square, $R = |E_\mathrm{r}/E_\mathrm{i}|^2$. At normal incidence, for either polarization, $R = [(1-n)/(1+n)]^2$ (eqn (2.32)): about 4% for glass.

## Thin films and anti-reflection coatings

A thin layer on a surface gives two reflections, one from each side of the layer, and the two reflected waves interfere (Optics f2f, Example 3.6 and Fig. 3.22). If the light that goes through the layer and back is delayed by half a wavelength, the two reflections arrive out of step and cancel. For a layer of index $n_1$ and thickness $\ell$ on a substrate of index $n_2$, the reflection vanishes when the layer is a quarter wave thick, $n_1\ell = \lambda/4$ (or $3\lambda/4$, $5\lambda/4$, …), and its index is

$$
n_1 = \sqrt{n_0 n_2}
$$

(eqn (3.44)), which makes the two reflections equally strong. This is an anti-reflection coating. The same interference gives the colours of soap bubbles and oil films on water, where the thickness that cancels the reflection depends on the wavelength.

<iframe src="thin-film.html" title="A wave reflected and transmitted by a thin layer on glass: the separate reflections and their sum, with the reflectivity against the layer thickness" style="width:100%; height:1150px; border:0"></iframe>

**Try:** change the layer thickness and watch the total reflected wave in the bottom panel come and go. For a layer index between those of air and the substrate, the two reflections add when the light's round trip in the layer is a whole number of wavelengths, and cancel when it is a half-integer. Press **Quarter wave** and then **$n_1 = \sqrt{n_2}$**: the reflection vanishes. With any other layer index a quarter-wave layer cannot remove the reflection, because the two reflections are not equally strong. Make the layer index larger than the substrate's: now the second reflection changes sign, and a quarter-wave layer makes the reflection stronger, as in the high-reflection coatings of laser mirrors. The layers are drawn a few wavelengths thick so that the waves in them are easy to see; real coatings are a quarter wave thick, about 0.1&nbsp;μm.

## Brewster's angle and total internal reflection

For p polarization, the reflection vanishes at Brewster's angle, $\tan\theta_\mathrm{B} = n$ (Optics f2f, Section 2.10). Going the other way, from glass into air, the law of refraction has no solution beyond the critical angle, $\sin\theta_\mathrm{c} = 1/n$: there is no transmitted ray, and all the light is reflected.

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

## Paraxial optics and the geometry of a lens

Most optical systems send light close to an axis, at small angles to it: the **paraxial** regime (Optics f2f, Sections 2.13 and 2.14, Fig. 2.13). Two approximations follow. If the transverse components of the wave vector are small, the axial component is (eqn (2.35))

$$
k_z = \left(k^2 - k_x^2 - k_y^2\right)^{1/2} \approx k - \frac{k_x^2 + k_y^2}{2k}\,,
$$

and if the transverse distances are small compared with the distance $z$ travelled, the distance from a point $(x', y', 0)$ to a point $(x, y, z)$ is (eqn (2.36))

$$
r' \approx z + \frac{(x - x')^2 + (y - y')^2}{2z}\,.
$$

This second one is the **Fresnel approximation**. Put into the spherical wave, eqn (2.33), it gives the **paraxial spherical wave** (eqn (2.41)), for a source at the origin,

$$
\mathcal{E} = \frac{E_\mathrm{s}}{\mathrm{i}kz}\,\mathrm{e}^{\mathrm{i}kz}\,\mathrm{e}^{\mathrm{i}k\rho^2/2z}\,:
$$

a plane wave travelling along $z$, multiplied by the quadratic phase we met above. The circular wave fronts have been replaced by parabolas. Unlike a spherical wave, a paraxial spherical wave has a direction of travel.

<iframe src="paraxial.html" title="A spherical wave from a point source, comparing the exact circular wave fronts with the paraxial parabolic ones" style="width:100%; height:720px; border:0"></iframe>

**Try:** near the axis the yellow parabolas lie on the white circles; further out they fall behind. The next term in the expansion of $r'$ is $-\rho^4/8z^3$, so the paraxial phase stays within a quarter wave of the exact one for $\rho < (2z^3)^{1/4}$ (shaded region). Move the plane further from the source: the region where the approximation works grows, but the angle it covers shrinks slowly. On the right, the phase across the plane: the cyan (exact) and yellow (paraxial) curves agree in the middle and drift apart at the edges.

**A lens.** A plano-convex lens is flat on one side and spherical, with radius of curvature $R_\mathrm{L}$, on the other (Section 2.16, Fig. 2.16). At a distance $\rho'$ from the axis its thickness is $t = (R_\mathrm{L}^2 - \rho'^2)^{1/2} - (R_\mathrm{L} - t_0)$ (eqn (2.42)), where $t_0$ is the thickness on the axis. A plane wave crossing the lens travels a distance $t$ in glass, where its phase grows as $nkt$, and $t_0 - t$ in air (eqn (2.43)). Near the axis $t \approx t_0 - \rho'^2/2R_\mathrm{L}$ (eqn (2.44)): close to the axis, a spherical surface and a parabolic one are the same. So the lens multiplies the field by

$$
\mathrm{e}^{\mathrm{i}nkt_0}\,\mathrm{e}^{-\mathrm{i}(n-1)k\rho'^2/2R_\mathrm{L}} = \mathrm{e}^{\mathrm{i}nkt_0}\,\mathrm{e}^{-\mathrm{i}k\rho'^2/2f}\,,
\qquad f = \frac{R_\mathrm{L}}{n - 1}\,,
$$

(eqns (2.45) and (2.46)). The second factor is the quadratic phase of a paraxial spherical wave, but with the opposite sign: the wave leaving the lens converges on a focus a distance $f$ beyond it.

<iframe src="lens-geometry.html" title="A plane wave passing through a plano-convex lens, with the phase delay the lens adds plotted across it" style="width:100%; height:720px; border:0"></iframe>

**Try:** watch the crests inside the glass, where they are closer together, $\lambda/n$ apart. The wave on the axis crosses the most glass and falls furthest behind; at the edge of the lens it is hardly delayed at all. The plot on the right shows this delay. Nothing is advanced: the glass only delays the wave, least at the edge (Optics f2f, margin note 17). Make $R_\mathrm{L}$ smaller or $n$ larger: the lens gets stronger and $f$ shorter. The yellow dashed line is the parabolic surface with the same curvature on the axis: it parts from the real, spherical surface towards the edge of a strongly curved lens. That difference is the origin of spherical aberration, below.

## Ideal and real lenses

We start with rays. Parallel rays traced exactly through a glass lens with a spherical surface, using the law of refraction at each surface, do not all meet at one point: those far from the axis are bent too much and cross it too soon. This is **spherical aberration**. An ideal thin lens sends every ray through its focus.

<iframe src="lens-rays.html" title="Parallel rays through a thick plano-convex lens with a spherical surface, and through an ideal thin lens" style="width:100%; height:820px; border:0"></iframe>

**Try:** press **Near the axis**: close to the axis the real lens behaves like the ideal one. Open up the aperture again and watch the bright envelope of the crossing rays (a caustic) form before the paraxial focus. Then **Turn the lens round**, flat face first: the aberration is much worse, and rays near the edge are totally internally reflected. A plano-convex lens should face its curved side towards the parallel light.

Now the waves.

Dropping the constant phase $\mathrm{e}^{\mathrm{i}nkt_0}$, an ideal thin lens multiplies the field by a phase that depends quadratically on the distance $\rho$ from the axis (Optics f2f, eqn (2.48)):

$$
E^{(L)} = E^{(0)}\,\mathrm{e}^{-\mathrm{i}k\rho^2/2f}\,.
$$

This turns a plane wave into a spherical wave converging on the focus at $z = f$, and a spherical wave diverging from $z = -f$ into a plane wave (Fig. 2.17). More generally it turns a wave diverging from a point at $z = -s_1$ into one converging on an image at $z = s_2$, with $1/s_1 + 1/s_2 = 1/f$ (Fig. 2.18).

A real lens is a piece of glass with spherical surfaces, and it is only ideal near the axis. In the figure, the white lines are the wave fronts the ideal thin lens would give, and the colour behind them is the wave computed through a real glass lens. The lens is biconvex, with both surfaces of radius $R$, so its thin-lens focal length is $f = R/[2(n - 1)] = R$ for $n = 1.5$. Making $R$ smaller makes the lens stronger, but also thicker and more strongly curved at its edges.

<iframe src="lens.html" title="Ideal and real lenses: focusing, collimation and imaging, with the ideal thin-lens wave fronts drawn over the wave through a real glass lens" style="width:100%; height:760px; border:0"></iframe>

**Try:** start with a weak lens (curvature slider to the left). In all three modes, **Focus**, **Collimate** and **Image**, the colours follow the white lines: the real lens behaves like the ideal one. Now increase the curvature. The real wave fronts after the lens stop being circles, and the light no longer meets at a single point. Turn on **Rays**: the rays near the edge of the lens are bent too much and cross the axis too early (spherical aberration). Rays near the axis cross a little beyond $f$, because the lens is no longer thin. In **Collimate**, the light leaving a strong lens is no longer a plane wave: its edges converge.

## The anaclastic lens

The spherical aberration of a real lens is not inevitable: it comes from using spherical surfaces. Around 984, Ibn Sahl worked out the shape of a lens that brings a plane wave to a perfect focus (Optics f2f, Section 2.15 and Fig. 2.15). Its first surface is an **ellipse**. A plane wave entering glass of index $n$ through an ellipse with eccentricity $e = 1/n$ becomes a spherical wave inside the glass, converging on the far focus of the ellipse. Its second surface is a **sphere** centred on that same focus. The converging wave meets this surface at right angles everywhere, so it leaves the glass without being bent again and comes to a focus in the air beyond.

The figure compares two lenses with the same focal length, $f = 30\lambda$, made of glass with $n = 1.6$. The top one is an ordinary plano-convex lens, with a spherical front surface of radius $f(n-1)$ and a flat back. The bottom one is the anaclastic lens: its front surface is an ellipse with semi-axes $a = fn/(n+1)$ along the axis and $b = f\sqrt{(n-1)/(n+1)}$ across it, and its back surface is a sphere centred on the focus. Rays, traced exactly with the law of refraction, are drawn over the computed wave.

<iframe src="anaclastic.html" title="The anaclastic lens compared with a plano-convex lens of the same focal length: waves and rays" style="width:100%; height:1100px; border:0"></iframe>

**Try:** follow the rays through the plano-convex lens: those near the edge are bent too much and cross the axis about $3\lambda$ before the focus (+), so the light is spread into a bright, curved caustic instead of a single spot. This is spherical aberration. Through the anaclastic lens every ray passes through the focus, and the wave fronts after the lens are circles centred on it. Make the beam narrower: the plano-convex lens improves quickly, because near the axis a sphere and an ellipse are almost the same. Turn on **Intensity** to compare the two foci.

## Python code

The Python code for this chapter is in the [Code Book, Chapter 2](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter2.html).
