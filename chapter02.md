# One wave: plane or curved

## The anaclastic lens

Around 984, Ibn Sahl worked out the shape of a lens that brings a plane wave to a perfect focus (Optics f2f, Section 2.15 and Fig. 2.15). Its first surface is an **ellipse**. A plane wave entering glass of index $n$ through an ellipse with eccentricity $e = 1/n$ becomes a spherical wave inside the glass, converging on the far focus of the ellipse. Its second surface is a **sphere** centred on that same focus. The converging wave meets this surface at right angles everywhere, so it leaves the glass without being bent again and comes to a focus in the air beyond.

The figure computes the wave through the lens. The first surface is a conic of radius $R$ at its vertex,

$$
z = \frac{\rho^2/R}{1 + \sqrt{1 - (1 + K)\rho^2/R^2}}\,,
$$

where $\rho$ is the distance from the axis and $K$ is the conic constant: $K = 0$ is a sphere, $-1 < K < 0$ an ellipse with eccentricity $e = \sqrt{-K}$, and $K = -1$ a parabola. The anaclastic lens has $K = -1/n^2$, which is $-0.44$ for glass with $n = 1.5$. The + marks its focus.

<iframe src="anaclastic.html" title="The anaclastic lens: a plane wave focused by a lens whose first surface can be changed from a sphere to an ellipse to a parabola" style="width:100%; height:700px; border:0"></iframe>

**Try:** start with the ellipse and turn on **Rays**: every ray passes through the focus, and the wave fronts after the lens are circles centred on it. Press **Sphere**: the rays near the edge are bent too much and cross the axis about $5\lambda$ before the focus, and the light spreads into a bright, curved caustic instead of a single spot. Press **Parabola**: now the edge rays are bent too little and cross beyond the focus. Make the beam narrower: the error shrinks quickly, because near the axis all three shapes are almost the same. Turn on **Intensity** to see where the light is brightest.

## Python code

The Python code for this chapter is in the [Code Book, Chapter 2](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter2.html).
