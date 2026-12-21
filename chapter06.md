# Many waves II: Fourier

In Chapter 5 we added up the waves from every point of an aperture. In the far field, or in the focal plane of a lens, that sum is a **Fourier transform** (Optics f2f, Section 6.6). The Fraunhofer intensity pattern of an aperture $f(x', y')$ is (eqn (6.36))

$$
I = \frac{I_0}{\lambda^2 z^2}\left|\mathcal{F}\left[f(x', y')\right](u, v)\right|^2, \qquad u = \frac{x}{\lambda z}\,,\quad v = \frac{y}{\lambda z}\,.
$$

So everything we know about Fourier transforms (Appendix B of Optics f2f) tells us about diffraction patterns. Small features give large patterns, and large features small ones. Turning the aperture turns the pattern. Moving the aperture changes only the phase of the transform, so the intensity pattern does not move. And because the aperture is real, the pattern is unchanged if we turn it through $180^\circ$. A computer finds the transform in an instant with the fast Fourier transform, as in the figures below.

## Letters

Apertures in the shape of letters are a good way to explore these ideas: a letter is made of straight strokes, gaps and curves (Exercises 6.16–6.19).

<iframe src="fourier-2d.html?set=letters" title="An aperture in the shape of letters and its far-field diffraction pattern, the two-dimensional Fourier transform" style="width:100%; height:820px; border:0"></iframe>

**Try:** start with **I**: a tall, narrow slit spreads light sideways into a horizontal streak, the single-slit pattern of Chapter 5. **L** adds a second, horizontal stroke, and a second streak at right angles. **O** gives rings, like the Airy pattern of a circular hole. **H** and **E** have parallel strokes, and their light interferes to give fringes (Exercises 6.16 and 6.17). Make the letter smaller: the pattern gets bigger. Rotate it: the pattern rotates with it. Move it sideways: nothing changes. Finally, turn on **Swap the openings and the screen**. The pattern is the same, apart from a bright spot of undiffracted light at the very centre: this is **Babinet's principle** (Section 6.8). Type your own letters, or try to decode the words of Figs 6.18 and 6.19. Then press **Start the quiz** in the purple banner above the figure and match the pattern to its letter. You will never be offered both M and W: W is M turned through $180^\circ$, so the two give exactly the same pattern. Python code: [Code Book, Section 6.1](https://opticsf2f.github.io/Opticsf2f_CodeBook/Letters.html).

## Two slits at an angle

Two long, narrow slits are the simplest aperture with more than one part. Each slit on its own spreads the light into a streak at right angles to itself. Where the light from the two slits overlaps, it interferes.

<iframe src="fourier-2d.html?set=slits" title="Two slits at chosen angles and their far-field diffraction pattern" style="width:100%; height:820px; border:0"></iframe>

**Try:** with both slits vertical you have Young's double slit, as in Fig. 6.11: fringes inside the envelope of one slit (eqn (6.40)). Move the slits apart: the fringes get closer together. Make the slits narrower: the envelope gets wider. Now turn one slit: its streak turns with it, and the two streaks interfere only where they cross, near the centre. Then press **Start the quiz** in the purple banner above the figure and match the pattern to its aperture, as in the Code Book exercise. Remember that the pattern cannot tell an aperture from the same aperture turned through $180^\circ$. Python code: [Code Book, Section 6.2](https://opticsf2f.github.io/Opticsf2f_CodeBook/DSlitExercise.html).

## Arrays: the array theorem

Now take $N$ identical apertures in a regular row, a distance $d$ apart (Section 6.7). Each is a copy of the first, shifted, and in the Fourier transform a shift is just a phase factor. Adding the phase factors gives (eqn (6.43))

$$
I = \frac{I_0}{\lambda^2 z^2}\,\underbrace{\left|\mathcal{F}\left[f_1(x', y')\right]\right|^2}_{\text{one aperture}}\,\underbrace{\left[\frac{\sin(N\pi u d)}{\sin(\pi u d)}\right]^2}_{\text{the array}}\,,
$$

the **array theorem**: the pattern of one aperture, times the interference pattern of $N$ point sources, the many-slit pattern of Chapter 3. In two dimensions there is one such factor for each direction. This is how X-ray diffraction reveals the arrangement of atoms in a crystal.

<iframe src="fourier-2d.html?set=arrays" title="A regular array of apertures and its far-field diffraction pattern" style="width:100%; height:820px; border:0"></iframe>

**Try:** start with one circle and add more across: the Airy pattern of one circle is cut into fringes, with $N - 2$ subsidiary maxima between the principal maxima, as in Fig. 6.12. Change the shape: the fringes stay where they are, but the envelope changes. Add rows as well: now there are fringes in both directions, as in Fig. 6.13 for triangles. Increase the spacing: the fringes get closer together, but the envelope stays the same. Then press **Start the quiz** in the purple banner above the figure and match the pattern to its aperture. Python code: [Code Book, Section 6.3](https://opticsf2f.github.io/Opticsf2f_CodeBook/ArrayRandom12.html).

## Python code

The Python code for this chapter is in the [Code Book, Chapter 6](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter6.html).

- [6.1 2D FT of letters](https://opticsf2f.github.io/Opticsf2f_CodeBook/Letters.html)
- [6.2 2D FT of two slits: Exercise](https://opticsf2f.github.io/Opticsf2f_CodeBook/DSlitExercise.html)
- [6.3 2D FT of arrays: Exercise](https://opticsf2f.github.io/Opticsf2f_CodeBook/ArrayRandom12.html)
