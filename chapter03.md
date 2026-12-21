# Two waves: interference

## Two sources in a ripple tank

The sum of two waves is easiest to see on water (Optics f2f, Section 3.1 and Fig. 3.1). Two dippers bob up and down together, each sending out circular waves. Where the two waves arrive in step, crest on crest, they add and the water moves strongly. Where they arrive out of step, crest on trough, they cancel and the water stays still. Cancellation happens where the distances to the two sources, $r_1$ and $r_2$, differ by a half-integer number of wavelengths,

$$
r_1 - r_2 = \left(m + \tfrac{1}{2}\right)\lambda\,,
$$

which are hyperbolae fanning out from between the sources.

<iframe src="ripple-tank.html" title="A simulated ripple tank with two oscillating sources: separation, wavelength and phase can be changed" style="width:100%; height:700px; border:0"></iframe>

**Try:** look along the lines of still water fanning out from between the sources, and turn on **Mark where the waves cancel** to check them against the formula. Increase the separation $d$: more lines appear, closer together. Bring the sources closer than one wavelength: only one pair of lines is left, and as $d$ falls to $\lambda/2$ they swing round towards the line through the sources and disappear. Set the phase difference to $180^\circ$: the line straight ahead becomes one of cancellation. Turn on **Time average**: this shows the mean of the squared height, with dark lines where the water stays still. For light, whose oscillations are far too fast to follow, this time average is all we can see.

## Adding waves with phasors: a tide-predicting machine

Tides are the sum of waves with different periods, driven by the Moon and the Sun. In the nineteenth century, tides were predicted with mechanical computers that add such waves. William Thomson (Lord Kelvin) built a ten-component machine in 1874 (Optics f2f, Section 3.2 and Fig. 3.2).

Each component is a turning wheel: a **mechanical phasor**. A pin on the wheel, a distance $A$ from its centre, drives a slotted yoke, so the pulley above it moves up and down by $A\sin(\omega t + \phi)$, the vertical part of the phasor. One cord runs over all the pulleys, and a pen on its end draws their sum,

$$
y(t) \propto A_1\sin(\omega_1 t) + A_2\sin(\omega_2 t + \phi)\,.
$$

<iframe src="tide-machine.html" title="An animated two-component tide-predicting machine: two wheels drive pulleys, and a cord adds their motions" style="width:100%; height:700px; border:0"></iframe>

**Try:** **Alternating peaks** has wheel 2 turning twice as fast as wheel 1: the sum has large peaks alternating with small ones, as in tides with one strong and one weak high water a day. **Spring and neap** has two wheels turning at nearly the same speed: they drift in and out of step, and the sum **beats**, like spring and neap tides. **Calm sea** has two equal wheels turning together but half a turn apart: the pulleys always move in opposite directions and the pen does not move at all. This is destructive interference. Follow the stripes on the cord: as a pulley rises it takes up cord, which is pulled from the free end and lifts the pen, and as it falls it lets cord out again. The cord itself does the adding. In the phasor sum at the bottom left, the yellow phasor is added to the tip of the cyan one; the height of the white resultant is what the pen draws.

For water, the absolute phase of each component matters, because we see the water level itself. For light, we see only the time-averaged intensity, so only the relative phase of the waves matters.


## Thin films and anti-reflection coatings

A thin layer on a surface gives two reflections, one from each side of the layer, and the two reflected waves interfere (Optics f2f, Example 3.6 and Fig. 3.22). The reflection at each surface is given by the Fresnel coefficients of [Chapter 2](chapter02.md). If the light that goes through the layer and back is delayed by half a wavelength, the two reflections arrive out of step and cancel. For a layer of index $n_1$ and thickness $\ell$ on a substrate of index $n_2$, the reflection vanishes when the layer is a quarter wave thick, $n_1\ell = \lambda/4$ (or $3\lambda/4$, $5\lambda/4$, …), and its index is

$$
n_1 = \sqrt{n_0 n_2}
$$

(eqn (3.44)), which makes the two reflections equally strong. This is an anti-reflection coating. The same interference gives the colours of soap bubbles and oil films on water, where the thickness that cancels the reflection depends on the wavelength.

<iframe src="thin-film.html" title="A wave reflected and transmitted by a thin layer on glass: the separate reflections and their sum, with the reflectivity against the layer thickness" style="width:100%; height:1150px; border:0"></iframe>

**Try:** change the layer thickness and watch the total reflected wave in the bottom panel come and go. For a layer index between those of air and the substrate, the two reflections add when the light's round trip in the layer is a whole number of wavelengths, and cancel when it is a half-integer. Press **Quarter wave** and then **$n_1 = \sqrt{n_2}$**: the reflection vanishes. With any other layer index a quarter-wave layer cannot remove the reflection, because the two reflections are not equally strong. Make the layer index larger than the substrate's: now the second reflection changes sign, and a quarter-wave layer makes the reflection stronger. Many such layers make a mirror: see *High-reflection coatings* below. The layers are drawn a few wavelengths thick so that the waves in them are easy to see; real coatings are a quarter wave thick, about 0.1&nbsp;μm.

## Many slits: a diffraction grating

Now light. Shine a plane wave on a screen with $N$ narrow slits, a distance $d$ apart, and look at the light far away (Optics f2f, Sections 3.8 and 3.9). At a point $x$ on a distant screen, a distance $z$ away, the wave from each slit has travelled a slightly different distance: from one slit to the next the path changes by $dx/z$, so the phase changes by $\delta = kdx/z$. The field is a sum of $N$ phasors, one for each slit, each turned by $\delta$ from the last, and the intensity is (eqn (3.30))

$$
I = I_\mathrm{s}\,\frac{\sin^2(N\delta/2)}{\sin^2(\delta/2)}\,.
$$

<iframe src="multi-slit.html" title="The far-field intensity of N slits, with the phasor from each slit drawn from the centre and added head to tail" style="width:100%; height:900px; border:0"></iframe>

**Try:** start at the **Principal maximum**: all the phasors point the same way, so they add to $N$, and the intensity is $N^2$. Move along $x$: the phasors fan out, like the hands of a clock turning at different rates. At the **First zero** they are spread evenly round the circle, $\delta = 2\pi/N$, and add to nothing; head to tail, they close into a polygon. Between the zeros the phasors only partly cancel, giving the small **subsidiary maxima**: there are $N - 2$ of them between neighbouring principal maxima. Keep going to $x = \lambda z/d$, where $\delta = 2\pi$ and all the phasors line up again: the next principal maximum. Now increase $N$: the principal maxima stay where they are but get narrower, because the first zero, at $x = \lambda z/(Nd)$, moves in. This is why a grating with many lines separates nearby wavelengths so well.

## High-reflection coatings

A single layer reflects only a little: a quarter-wave layer of high index on glass reflects about a third of the light. To make a mirror we use many layers, alternating between a high index $n_\mathrm{h}$ and a low index $n_\mathrm{l}$, each a quarter of a wavelength thick at the design wavelength $\lambda_0$. Every surface reflects a little, and, as for the many slits above, the reflections arrive in step: the light that crosses a layer and comes back has gone an extra half wavelength, and the reflections at a low-to-high and a high-to-low surface have opposite signs, so the two half-turns of phase make a whole turn. With $N$ bilayers on glass of index $n_\mathrm{g}$, the reflectivity at $\lambda_0$ is

$$
R = \left(\frac{1 - Y}{1 + Y}\right)^2, \qquad Y = \left(\frac{n_\mathrm{h}}{n_\mathrm{l}}\right)^{2N} n_\mathrm{g}\,,
$$

which approaches 100% as $N$ grows. The same idea, a periodic stack of layers, is used in laser mirrors, in the polarizing beam-splitter of Optics f2f, Section 4.10, and in the iridescent colours of some butterfly wings and beetles.

<iframe src="hr-coating.html" title="The light wave entering a stack of quarter-wave layers on glass, with the reflectivity of the stack against wavelength" style="width:100%; height:900px; border:0"></iframe>

**Try:** press **$N = 2$**, **$N = 4$** and **$N = 8$**: the reflectivity at 500 nm goes from 72% to 96% to 99.94%. In front of the stack, the incident and reflected waves form a standing wave; the more the stack reflects, the deeper its nodes. Inside the stack the field dies away within a few layers, so little reaches the glass. Now change the wavelength: the layers are no longer a quarter wave thick, the reflections drift out of step, and outside a band of high reflection the stack lets most of the light through. More layers give sharper edges to the band; a larger difference between $n_\mathrm{h}$ and $n_\mathrm{l}$ makes it wider.

## Python code

The Python code for this chapter is in the [Code Book, Chapter 3](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter3.html).
