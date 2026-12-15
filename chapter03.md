# Two waves: interference

## Adding waves with phasors: a tide-predicting machine

Tides are the sum of waves with different periods, driven by the Moon and the Sun. In the nineteenth century, tides were predicted with mechanical computers that add such waves. William Thomson (Lord Kelvin) built a ten-component machine in 1874 (Optics f2f, Section 3.2 and Fig. 3.2).

Each component is a turning wheel: a **mechanical phasor**. A pin on the wheel, a distance $A$ from its centre, drives a slotted yoke, so the pulley above it moves up and down by $A\sin(\omega t + \phi)$, the vertical part of the phasor. One cord runs over all the pulleys, and a pen on its end draws their sum,

$$
y(t) \propto A_1\sin(\omega_1 t) + A_2\sin(\omega_2 t + \phi)\,.
$$

<iframe src="tide-machine.html" title="An animated two-component tide-predicting machine: two wheels drive pulleys, and a cord adds their motions" style="width:100%; height:700px; border:0"></iframe>

**Try:** **Alternating peaks** has wheel 2 turning twice as fast as wheel 1: the sum has large peaks alternating with small ones, as in tides with one strong and one weak high water a day. **Spring and neap** has two wheels turning at nearly the same speed: they drift in and out of step, and the sum **beats**, like spring and neap tides. **Calm sea** has two equal wheels turning together but half a turn apart: the pulleys always move in opposite directions and the pen does not move at all. This is destructive interference. In the phasor sum at the bottom left, the yellow phasor is added to the tip of the cyan one; the height of the white resultant is what the pen draws.

For water, the absolute phase of each component matters, because we see the water level itself. For light, we see only the time-averaged intensity, so only the relative phase of the waves matters.


## Python code

The Python code for this chapter is in the [Code Book, Chapter 3](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter3.html).
