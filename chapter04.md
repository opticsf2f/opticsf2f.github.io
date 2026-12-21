# Polarization

Light is a transverse wave: its electric field points across the direction of travel. The direction in which it points, and how that direction changes in time, is the **polarization** (Optics f2f, Chapter 4).

## Polarization states and the Poincaré sphere

Take light travelling along $z$. In the **linear basis** (Section 4.2), the field is a sum of components along $x$ and $y$, with amplitudes $E_1$ and $E_2$ and a phase difference $\delta$. If the two are in phase, the field just swings back and forth along a line: **linear** polarization. If they are equal and a quarter of a cycle apart, the field keeps its length and turns round: **circular** polarization. In general the tip of the field traces out an ellipse: **elliptical** polarization (Sections 4.3–4.5).

We can equally well build any state from a left- and a right-circular wave (the **circular basis**, Section 4.6). Two circular waves of equal strength turning in opposite directions add up to linear light, and the relative phase between them sets the direction of the line. If one is stronger than the other, the light is elliptical. Only two numbers matter, the relative strength and the relative phase of the two circular parts, and we can show them as a point on a sphere, the **Poincaré sphere** (Section 4.7 and eqn (4.12)):

$$
\boldsymbol{\mathcal{E}} = E_0\left[\mathrm{e}^{\mathrm{i}\psi}\cos\left(\tfrac{\pi}{4} - \chi\right)\hat{\boldsymbol{\epsilon}}_+ + \mathrm{e}^{-\mathrm{i}\psi}\sin\left(\tfrac{\pi}{4} - \chi\right)\hat{\boldsymbol{\epsilon}}_-\right]\mathrm{e}^{\mathrm{i}(kz - \omega t)}\,,
$$

with latitude $2\chi$ and longitude $2\psi$. Left-circular light is at the north pole, right-circular at the south pole, and linear polarization lies round the equator.

<iframe src="poincare.html" title="The left- and right-circular parts of a light wave and their sum, with the state shown on the Poincaré sphere" style="width:100%; height:900px; border:0"></iframe>

**Try:** press **L** and **R**: the field traces out a helix along the beam, and at a fixed place it turns round in a circle, anticlockwise for left-circular light as we look back at the source. Press **H**: the left and right parts are equally strong, and as they turn in opposite directions their sum swings back and forth along $x$. Now go round the equator to **+45°** and **V**: going a quarter of the way round the sphere turns the polarization by $45^\circ$, half way round by $90^\circ$. Linear states that are at right angles to each other are on opposite sides of the sphere, as are left and right. Move up from the equator: the line opens into an ellipse that turns anticlockwise, becoming a circle at the pole. Drag the point around the sphere to explore. Then press **Start the quiz** in the purple banner above the figure: you are given a point on the sphere, and must pick the field that goes with it. The latitude tells you the shape and which way the field turns; the longitude tells you the direction of the major axis. Python code: [Code Book, Section 4.2](https://opticsf2f.github.io/Opticsf2f_CodeBook/Pol_Poincare.html).

## Standing waves of polarized light

In Chapter 3 we added two waves travelling in opposite directions to make a standing wave. With polarized light there is more to it (Section 4.17). The intensity of two waves is

$$
|\boldsymbol{E}|^2 = |E_A|^2 + |E_B|^2 + 2\,\mathrm{Re}\left[E_A^* E_B\,\mathrm{e}^{\mathrm{i}(\boldsymbol{k}_B - \boldsymbol{k}_A)\cdot\boldsymbol{r}}\,\hat{\boldsymbol{\epsilon}}_A^*\cdot\hat{\boldsymbol{\epsilon}}_B\right]
$$

(eqn (4.20)). If the two polarizations are orthogonal, $\hat{\boldsymbol{\epsilon}}_A^*\cdot\hat{\boldsymbol{\epsilon}}_B = 0$, the interference term vanishes and the intensities just add. But that does not mean nothing happens: the two fields still add, and the polarization of the sum changes from place to place, a **polarization gradient**.

<iframe src="pol-standing.html" title="Standing waves made by two counter-propagating waves with parallel, orthogonal or circular polarizations" style="width:100%; height:900px; border:0"></iframe>

**Try:** start with **lin ∥ lin**: this is the standing wave of Chapter 3, with nodes every half wavelength. Now press **lin ⊥ lin**. The intensity is now the same everywhere, but the polarization changes every eighth of a wavelength, from linear at $45^\circ$ through circular to linear at $-45^\circ$ and circular the other way: compare the cyan and yellow fields in the bottom left as you move the position. With **circular, opposite rotation** the field is linear everywhere, with uniform intensity, but its direction twists round along the beam like a corkscrew. With **circular, same rotation**, the field is circular everywhere and the standing wave has nodes. Polarization gradients like these were the key to laser cooling of atoms below the Doppler limit. Python code: [Code Book, Section 4.1](https://opticsf2f.github.io/Opticsf2f_CodeBook/Pol_SW.html).

## Python code

The Python code for this chapter is in the [Code Book, Chapter 4](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter4.html).

- [4.1 Polarization standing waves](https://opticsf2f.github.io/Opticsf2f_CodeBook/Pol_SW.html)
- [4.2 Polarization in the circular basis: Poincaré sphere](https://opticsf2f.github.io/Opticsf2f_CodeBook/Pol_Poincare.html)
