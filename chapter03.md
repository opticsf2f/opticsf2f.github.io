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

**Try:** **Alternating peaks** has wheel 2 turning twice as fast as wheel 1: the sum has large peaks alternating with small ones, as in tides with one strong and one weak high water a day. **Spring and neap** has two wheels turning at nearly the same speed: they drift in and out of step, and the sum **beats**, like spring and neap tides. **Calm sea** has two equal wheels turning together but half a turn apart: the pulleys always move in opposite directions and the pen does not move at all. This is destructive interference. Follow the red stripes on the cord: as a pulley rises it takes up cord, which is pulled from the free end and lifts the pen, and as it falls it lets cord out again. The cord itself does the adding. In the phasor sum at the bottom left, the yellow phasor is added to the tip of the cyan one; the height of the white resultant is what the pen draws.

For water, the absolute phase of each component matters, because we see the water level itself. For light, we see only the time-averaged intensity, so only the relative phase of the waves matters.


## Python code

The Python code for this chapter is in the [Code Book, Chapter 3](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter3.html).
