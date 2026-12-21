# Many waves I: Fresnel and Fraunhofer

Light that passes through an aperture spreads out. Close to the aperture we see a sharp-edged shadow with fringes at its edges; far away, the shadow is gone and we see the Fraunhofer pattern that we met for slits and gratings in Chapter 3. In between is the world of **Fresnel diffraction** (Optics f2f, Chapter 5). In the paraxial approximation, the field at any point downstream is a sum of the waves from every point of the aperture, the **Fresnel diffraction integral** (Section 5.3).

## Circular apertures: Fresnel zones and the spot of Arago

The simplest aperture of all is a circular hole, of radius $R_\mathrm{a}$. Seen from a point on the axis a distance $z$ downstream, the hole can be divided into rings, the **Fresnel zones** (Section 5.4), chosen so that the light from neighbouring zones arrives half a cycle apart. The $m$th zone ends at radius (eqn (5.6))

$$
\rho_m = \sqrt{m\lambda z}\,,
$$

so the number of zones that the hole uncovers is the **Fresnel number** $N_\mathrm{F} = R_\mathrm{a}^2/\lambda z$. The zones all have the same area, and the light from neighbouring zones cancels. So when the hole uncovers an odd number of zones, the centre of the pattern is bright, and when it uncovers an even number, the centre is dark. Adding up the zones gives the intensity on the axis (Section 5.5, eqn (5.10)),

$$
I = 4I_0\sin^2\left(\frac{\pi R_\mathrm{a}^2}{2\lambda z}\right),
$$

four times the intensity falling on the hole when it uncovers exactly one zone.

<iframe src="circ-aperture.html" title="Fresnel diffraction by a circular hole or disc: the pattern across the beam at a chosen distance, the pattern along the beam, and the intensity on the axis" style="width:100%; height:820px; border:0"></iframe>

**Try:** press **3 zones**: the centre is bright, and across the beam there is a set of rings. Press **2 zones**: the centre is dark. Now press **Play** and travel away from the hole. Close to it you see a sharp shadow with fine rings at its edge; on the axis the light flickers on and off ever faster as you come closer to the hole, as the zones pass by one by one. Beyond $z = R_\mathrm{a}^2/\lambda$, a single zone, the rings fade and the pattern becomes the far-field pattern of the hole, the Airy pattern (Section 5.7 and Fig. 5.12). Then press **Disc**, an opaque disc of the same size. Inside the shadow, right in the centre, there is always a bright spot, exactly as bright as if the disc were not there: the **spot of Arago**. Poisson pointed out that Fresnel's theory predicts this spot, and took it as a sign that the theory must be wrong; in 1818, with the help of Arago, Fresnel showed that the spot is really there (Section 5.2 and Fig. 5.1). The light from all the zones outside the disc adds up to half that of the first zone alone, whatever the size of the disc (Section 5.5 and Fig. 5.10).

## Focusing with a lens or a zone plate

A thin lens focuses light by changing its phase: across the lens it imprints the quadratic phase $-\pi\rho^2/\lambda F$, which turns a plane wave into a spherical wave converging on the focus at distance $F$ (Section 2.16). Seen from the focus, the lens makes the light from every Fresnel zone arrive in phase.

Fresnel found a cruder way to do the same job. Instead of correcting the phase, simply block the light wherever it would arrive at the focus with the wrong phase: let it through where the lens would have changed its phase by less than a quarter of a cycle, give or take whole cycles, and stop it everywhere else. The result is a set of clear and opaque rings, a **Fresnel zone plate** (Section 5.4), with focal length $F = \rho_1^2/\lambda$ set by the size of its rings (eqn (5.8)).

<iframe src="zone-plate.html" title="A plane wave focused by a thin lens and by a Fresnel zone plate: the field and intensity across and along the beam, and the intensity on the axis" style="width:100%; height:900px; border:0"></iframe>

**Try:** at the focus, **Focus F**, both bring the light to a bright spot of the same size. Look at the elements on the left: the lens has rings of both signs (red and blue), while the zone plate keeps only the red ones. The zone plate is much less efficient: half of the light is blocked, and of the rest only a fraction goes to the focus, so the intensity there is $1/\pi^2 \approx 0.1$ of that of the lens. Where does the rest go? Press **F/3** and **F/5**: the zone plate has extra foci, at $F/3$, $F/5$, $\ldots$, as bright at their centres as the main focus but narrower, and some of the light leaves as a diverging wave. A lens has only one focus. Press **Play** to travel along the beam, and change the Fresnel number of the lens, $R_\mathrm{a}^2/\lambda F$, the number of half cycles that its phase goes through from the centre to the edge. Zone plates are used where there are no good lenses, such as for X-rays and for beams of atoms (Fig. 5.7), and their focal length depends on the wavelength, so they suffer from chromatic aberration.

## Slits and edges: the Fresnel integrals

For a long slit, or any aperture made of straight edges, the Fresnel diffraction integral can be written in terms of two standard functions, the **Fresnel integrals** (Section 5.10, eqn (5.43)),

$$
C(\tilde{\xi}) = \int_0^{\tilde{\xi}}\cos\left(\frac{\pi}{2}u^2\right)\mathrm{d}u\,, \qquad S(\tilde{\xi}) = \int_0^{\tilde{\xi}}\sin\left(\frac{\pi}{2}u^2\right)\mathrm{d}u\,.
$$

If we measure lengths across the beam in units of $\sqrt{\lambda z/2}$, a slit from $x' = -a/2$ to $a/2$ gives the intensity (eqn (5.48))

$$
\frac{I}{I_0} = \frac{1}{2}\left\{\left[C(\tilde{\xi}_2) - C(\tilde{\xi}_1)\right]^2 + \left[S(\tilde{\xi}_2) - S(\tilde{\xi}_1)\right]^2\right\}\,,
$$

with $\tilde{\xi}_{1,2} = (\mp a/2 - x)/\sqrt{\lambda z/2}$. Each extra slit adds another pair of terms. The pattern depends on how the width of the slit compares with $\sqrt{\lambda z}$, which is measured by the **Fresnel number** $a^2/\lambda z$. When it is large we are in the near field and see the shadow of the slit; when it is small we are in the far field.

<iframe src="fresnel-slits.html" title="The light behind a slit, a double slit or an edge, worked out from the Fresnel integrals" style="width:100%; height:900px; border:0"></iframe>

**Try:** start with the **Single slit** and move the cross-section from left to right. Close to the slit, the light keeps the width of the slit, with fringes at the edges: this is the near field, as in the top of Newton's sketch in Fig. 5.1. Around $z = a^2/3\lambda$, a Fresnel number of about 3, the slit focuses the light: on the axis it is almost twice as bright as without the slit. Further on the pattern becomes the $\mathrm{sinc}^2$ of the far field and simply gets wider (compare Figs 5.25 and 5.26). Press **Double slit**: the light from each slit first spreads out on its own, and only where the two overlap do the cosine-squared fringes of Young's experiment appear (Fig. 5.27). With the **Edge**, the fringes keep the same shape but spread out as $\sqrt{z}$, and right at the edge of the geometric shadow the intensity is always a quarter of $I_0$ (eqn (5.49) and Fig. 5.28). Turn on **Show the edges of the geometric shadow** to compare with ray optics. Python code: [Code Book, Section 5.1](https://opticsf2f.github.io/Opticsf2f_CodeBook/FresnelSingleDoubleSlit.html).

## The Talbot effect

Now add many slits, a grating with period $d$ (Section 5.11). In the far field this is the grating of Chapter 3. But in the near field something remarkable happens: a distance

$$
z_\mathrm{T} = \frac{2d^2}{\lambda}
$$

downstream, the **Talbot length**, the light forms an image of the grating, without any lens. Half way there, at $z_\mathrm{T}/2$, the image reappears shifted by half a period, and at simple fractions of $z_\mathrm{T}$ there are images with smaller periods. Henry Fox Talbot, one of the pioneers of photography, saw this in 1836. Plotted in the $xz$ plane, the pattern is known as a **Talbot carpet**.

<iframe src="talbot.html" title="The Talbot carpet behind a grating, worked out by adding the Fresnel integrals of all the slits" style="width:100%; height:900px; border:0"></iframe>

**Try:** with **Narrow slits** ($d/a = 20$, as in Fig. 5.29), look for the self-image at $z_\mathrm{T}$, where the light is concentrated back into lines in line with the slits, and the shifted image at $z_\mathrm{T}/2$. In between, at $z_\mathrm{T}/4$, the period is halved. Use the cross-section to check. Now press **Ronchi grating**, with equal lines and spaces and only 16 slits lit (Fig. 5.30): the carpet repeats, but light from the edges of the grating gradually walks in, and after about three Talbot lengths the self-images fade. Change the number of slits: with only a few slits there is no carpet at all. Then press **Start the quiz** in the purple banner above the figure: you are told a distance, as a fraction of $z_\mathrm{T}$, and must pick the pattern across the beam there. Remember that the carpet is symmetric about $z_\mathrm{T}/2$. Python code: [Code Book, Section 5.2](https://opticsf2f.github.io/Opticsf2f_CodeBook/Talbot.html).

## Python code

The Python code for this chapter is in the [Code Book, Chapter 5](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter5.html).

- [5.1 Single/double slit diffraction using the Fresnel integrals](https://opticsf2f.github.io/Opticsf2f_CodeBook/FresnelSingleDoubleSlit.html)
- [5.2 Talbot carpet](https://opticsf2f.github.io/Opticsf2f_CodeBook/Talbot.html)
