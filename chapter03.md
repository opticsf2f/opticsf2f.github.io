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


## Many slits: a diffraction grating

Now light. Shine a plane wave on a screen with $N$ narrow slits, a distance $d$ apart, and look at the light far away (Optics f2f, Sections 3.8 and 3.9). At a point $x$ on a distant screen, a distance $z$ away, the wave from each slit has travelled a slightly different distance: from one slit to the next the path changes by $dx/z$, so the phase changes by $\delta = kdx/z$. The field is a sum of $N$ phasors, one for each slit, each turned by $\delta$ from the last, and the intensity is (eqn (3.30))

$$
I = I_\mathrm{s}\,\frac{\sin^2(N\delta/2)}{\sin^2(\delta/2)}\,.
$$

<iframe src="multi-slit.html" title="The far-field intensity of N slits, with the phasor from each slit drawn from the centre and added head to tail" style="width:100%; height:900px; border:0"></iframe>

**Try:** start at the **Principal maximum**: all the phasors point the same way, so they add to $N$, and the intensity is $N^2$. Move along $x$: the phasors fan out, like the hands of a clock turning at different rates. At the **First zero** they are spread evenly round the circle, $\delta = 2\pi/N$, and add to nothing; head to tail, they close into a polygon. Between the zeros the phasors only partly cancel, giving the small **subsidiary maxima**: there are $N - 2$ of them between neighbouring principal maxima. Keep going to $x = \lambda z/d$, where $\delta = 2\pi$ and all the phasors line up again: the next principal maximum. Now increase $N$: the principal maxima stay where they are but get narrower, because the first zero, at $x = \lambda z/(Nd)$, moves in. This is why a grating with many lines separates nearby wavelengths so well.

## Python code

The Python code for this chapter is in the [Code Book, Chapter 3](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter3.html).
