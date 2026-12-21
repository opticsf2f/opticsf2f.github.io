# Many waves I: Fresnel and Fraunhofer

Light that passes through an aperture spreads out. Close to the aperture we see a sharp-edged shadow with fringes at its edges; far away, the shadow is gone and we see the Fraunhofer pattern that we met for slits and gratings in Chapter 3. In between is the world of **Fresnel diffraction** (Optics f2f, Chapter 5). In the paraxial approximation, the field at any point downstream is a sum of the waves from every point of the aperture, the **Fresnel diffraction integral** (Section 5.3).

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
