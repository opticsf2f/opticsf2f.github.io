# Two waves: interference

## History: water waves

On water we can watch waves add up, so we start there: with two sources in a ripple tank, and with a nineteenth-century machine that added waves to predict the tides.

### Two sources in a ripple tank

The sum of two waves is easiest to see on water (Optics f2f, Section 3.1 and Fig. 3.1). Two dippers bob up and down together, each sending out circular waves. Where the two waves arrive in step, crest on crest, they add and the water moves strongly. Where they arrive out of step, crest on trough, they cancel and the water stays still. Cancellation happens where the distances to the two sources, $r_1$ and $r_2$, differ by a half-integer number of wavelengths,

$$
r_1 - r_2 = \left(m + \tfrac{1}{2}\right)\lambda\,,
$$

which are hyperbolae fanning out from between the sources.

<iframe src="ripple-tank.html" title="A simulated ripple tank with two oscillating sources: separation, wavelength and phase can be changed" style="width:100%; height:700px; border:0"></iframe>

**Try:** look along the lines of still water fanning out from between the sources, and turn on **Mark where the waves cancel** to check them against the formula. Increase the separation $d$: more lines appear, closer together. Bring the sources closer than one wavelength: only one pair of lines is left, and as $d$ falls to $\lambda/2$ they swing round towards the line through the sources and disappear. Set the phase difference to $180^\circ$: the line straight ahead becomes one of cancellation. Turn on **Time average**: this shows the mean of the squared height, with dark lines where the water stays still. For light, whose oscillations are far too fast to follow, this time average is all we can see.

**A dipole:** set $d = \lambda/2$ and the phase difference to $180^\circ$. Now no wave goes out straight ahead, along the line midway between the sources, and the waves are strongest along the line through them. Far away, at an angle $\varphi$ from the line straight ahead, the path difference is $d\sin\varphi$, and with the extra half cycle the intensity is

$$
I \propto \sin^2\!\left(\frac{\pi d}{\lambda}\sin\varphi\right) \simeq \left(\frac{\pi d}{\lambda}\right)^2\sin^2\varphi \qquad (d \ll \lambda)\,.
$$

Two equal sources in antiphase, close together, are a **dipole**, and $\sin^2\varphi$ is its figure-of-eight radiation pattern. Making $d$ smaller gives a purer dipole pattern, but weaker waves: the two sources nearly cancel everywhere. Note the twist compared with an oscillating electric dipole (Optics f2f, Appendix A): its pattern is zero *along* its own axis, because light is a transverse wave. In the plane of the water, our pair of dippers one above the other radiates just like an electric dipole oscillating from side to side. Increase $d$ to $\lambda$: the waves now cancel along the line through the sources as well, and the pattern has four lobes.

### Adding waves with phasors: a tide-predicting machine

Tides are the sum of waves with different periods, driven by the Moon and the Sun. In the nineteenth century, tides were predicted with mechanical computers that add such waves. William Thomson (Lord Kelvin) built a ten-component machine in 1874 (Optics f2f, Section 3.2 and Fig. 3.2).

Each component is a turning wheel: a **mechanical phasor**. A pin on the wheel, a distance $A$ from its centre, drives a slotted yoke, so the pulley above it moves up and down by $A\sin(\omega t + \phi)$, the vertical part of the phasor. One cord runs over all the pulleys, and a pen on its end draws their sum,

$$
y(t) \propto A_1\sin(\omega_1 t) + A_2\sin(\omega_2 t + \phi)\,.
$$

<iframe src="tide-machine.html" title="An animated two-component tide-predicting machine: two wheels drive pulleys, and a cord adds their motions" style="width:100%; height:700px; border:0"></iframe>

**Try:** **Alternating peaks** has wheel 2 turning twice as fast as wheel 1: the sum has large peaks alternating with small ones, as in tides with one strong and one weak high water a day. **Spring and neap** has two wheels turning at nearly the same speed: they drift in and out of step, and the sum **beats**, like spring and neap tides. **Calm sea** has two equal wheels turning together but half a turn apart: the pulleys always move in opposite directions and the pen does not move at all. This is destructive interference. Follow the stripes on the cord: as a pulley rises it takes up cord, which is pulled from the free end and lifts the pen, and as it falls it lets cord out again. The cord itself does the adding. In the phasor sum at the bottom left, the yellow phasor is added to the tip of the cyan one; the height of the white resultant is what the pen draws.

For water, the absolute phase of each component matters, because we see the water level itself. For light, we see only the time-averaged intensity, so only the relative phase of the waves matters.

## Standing waves

Two waves travelling in opposite directions, for example a wave and its reflection from a mirror, make a **standing wave** (Section 3.4):

$$
\cos(kx - \omega t) + \cos(kx + \omega t) = 2\cos kx\,\cos\omega t\,.
$$

The pattern no longer travels. At the nodes, half a wavelength apart, the field is always zero; in between, it oscillates up and down in place.

<iframe src="standing-wave.html" title="Two counter-propagating waves and their sum, a standing wave" style="width:100%; height:700px; border:0"></iframe>

**Try:** follow a crest of the cyan wave and of the yellow wave as they move apart; the white sum just rises and falls. Turn on the **Stroboscope** to see the envelope fill in, as in the snapshots of the Code Book. Now make the left-going wave weaker, as for a partial reflection: the nodes fill in and part of the wave travels, but the intensity still varies with a period of $\lambda/2$. We shall see this again in front of the high-reflection coating, below. Python code: [Code Book, Section 3.1](https://opticsf2f.github.io/Opticsf2f_CodeBook/StandingWave.html).

## Two waves

### Plane waves

The simplest interference is between two plane waves of the same wavelength crossing at an angle (Optics f2f, Section 3.3). Take one travelling at $+\theta$ to the $z$ axis and one at $-\theta$. Their sum is

$$
\mathcal{E} = E_0\left[\mathrm{e}^{\mathrm{i}k(x\sin\theta + z\cos\theta)} + \mathrm{e}^{\mathrm{i}k(-x\sin\theta + z\cos\theta)}\right] = 2E_0\cos(kx\sin\theta)\,\mathrm{e}^{\mathrm{i}kz\cos\theta}\,,
$$

a wave travelling along $z$ whose amplitude varies across it. The intensity, $4E_0^2\cos^2(kx\sin\theta)$, has straight fringes parallel to $z$, a distance $\lambda/(2\sin\theta)$ apart.

### Spherical waves

As in the ripple tank, the waves from two point sources a distance $2D$ apart overlap in the same way (Section 3.5). At a point $\boldsymbol{r}$, the two waves have travelled distances $r_1$ and $r_2$, and the intensity depends on the difference $r_1 - r_2$: the bright fringes lie on the hyperbolae $r_1 - r_2 = m\lambda$. Far from the sources they become straight lines fanning out at angles $\sin\theta = m\lambda/2D$. This is the basis of Young's double-slit experiment (Section 3.6).

<iframe src="two-waves.html" title="Two light waves, plane or curved: each wave, the summed field and the intensity fringes" style="width:100%; height:800px; border:0"></iframe>

**Try:** with **Plane waves**, look at **Wave 1** and **Wave 2** on their own, then their **Sum**: the field still travels along $z$, but between the bright bands it cancels. **Sum: intensity** shows the fringes that a camera would record. Make $\theta$ larger: the fringes get closer together. Now press **Curved waves** and show the intensity: the fringes are hyperbolae, and spread out with distance from the sources. Move the sources apart: more fringes appear, closer together. Bring them closer than one wavelength: only the central bright fringe is left. Python code: [Code Book, Sections 3.2](https://opticsf2f.github.io/Opticsf2f_CodeBook/PlaneWavesN.html) and [3.3](https://opticsf2f.github.io/Opticsf2f_CodeBook/CurvedWaves.html).

## Many waves: diffraction gratings

### Many slits and phasors

With more than two waves, new features appear (Optics f2f, Sections 3.8 and 3.9). Shine a plane wave on a screen with $N$ narrow slits, a distance $d$ apart, and look at the light far away. At a point $x$ on a distant screen, a distance $z$ away, the wave from each slit has travelled a slightly different distance: from one slit to the next the path changes by $dx/z$, so the phase changes by $\delta = kdx/z$. The field is a sum of $N$ phasors, one for each slit, each turned by $\delta$ from the last, and the intensity is (eqn (3.30))

$$
I = I_\mathrm{s}\,\frac{\sin^2(N\delta/2)}{\sin^2(\delta/2)}\,.
$$

<iframe src="multi-slit.html" title="The far-field intensity of N slits, with the phasor from each slit drawn from the centre and added head to tail" style="width:100%; height:900px; border:0"></iframe>

**Try:** start at the **Principal maximum**: all the phasors point the same way, so they add to $N$, and the intensity is $N^2$. Move along $x$: the phasors fan out, like the hands of a clock turning at different rates. At the **First zero** they are spread evenly round the circle, $\delta = 2\pi/N$, and add to nothing; head to tail, they close into a polygon. Between the zeros the phasors only partly cancel, giving the small **subsidiary maxima**: there are $N - 2$ of them between neighbouring principal maxima. Keep going to $x = \lambda z/d$, where $\delta = 2\pi$ and all the phasors line up again: the next principal maximum. Now increase $N$: the principal maxima stay where they are but get narrower, because the first zero, at $x = \lambda z/(Nd)$, moves in. This is why a grating with many lines separates nearby wavelengths so well. Then press **Start the quiz** in the purple banner above the figure: you are given a point on the pattern, and must pick its phasor diagram. Work out the phase step $\delta = 2\pi x$ from the position, in units of $\lambda z/d$, and look for the diagram whose arrows turn by that much from each one to the next. Be careful at the zeros: every zero has a closed diagram, but they close in different ways.

### A grating with coloured light

Each wavelength makes its own pattern: the bright orders are at $\sin\theta = m\lambda/d$, so red light is spread out more than blue (Section 3.9). Different colours do not interfere with each other, so for light of several colours we add the intensity patterns of the colours. With two slits the broad fringes of the different colours overlap, and away from the centre they wash out. With many slits each colour's line is narrow, a fraction $1/N$ of the spacing between orders, and the colours separate: the grating has become a spectrometer. In first order it can separate wavelengths that differ by $\Delta\lambda = \lambda/N$.

<iframe src="grating-colour.html" title="The far-field pattern of N slits lit by three colours or by white light" style="width:100%; height:820px; border:0"></iframe>

**Try:** with **Three colours** and $N = 2$, the fringes of the three colours drift apart away from the centre and blur into pastel shades. Press **$N = 10$**: each colour now has its own sharp line in every order. Switch to the **Continuous spectrum**: with two slits there is a white centre and a few coloured fringes; with ten, every order spreads out into a rainbow, and the second and third orders start to overlap. As the Code Book notes, the light is the same in both cases: whether we see fringes depends on the measurement as much as the source (Optics f2f, Chapter 8). Python code: [Code Book, Section 3.4](https://opticsf2f.github.io/Opticsf2f_CodeBook/Grating.html).

## Many reflections: the Fabry–Perot

In a grating the waves come from different places on the wavefront. We can also split a wave by its amplitude: a partly reflecting surface sends part of the light one way and part another, and none is thrown away. In a **Fabry–Perot** interferometer, also called an etalon or a cavity, light bounces back and forth between two parallel mirrors, each with intensity reflectivity $R$ (Optics f2f, Sections 3.10 and 3.11). Each time the light reaches the second mirror, a little leaks out. Compared with the light that went straight through, the light that has made one round trip is weaker by a factor $R$ and has picked up a round-trip phase $\varphi = 2nk\ell$. The transmitted field is a sum of phasors, each shrunk and turned from the last (eqn (3.36)):

$$
E_\mathrm{t} = E_0 T\left(1 + R\mathrm{e}^{\mathrm{i}\varphi} + R^2\mathrm{e}^{2\mathrm{i}\varphi} + \dots\right) = \frac{E_0 T}{1 - R\mathrm{e}^{\mathrm{i}\varphi}}\,,
$$

with $T = 1 - R$. Head to tail, the phasors make a spiral. The transmitted intensity is (eqn (3.37))

$$
\frac{I_\mathrm{t}}{I_0} = \frac{1}{1 + (4\mathcal{F}^2/\pi^2)\sin^2(\varphi/2)}\,, \qquad \mathcal{F} = \frac{\pi\sqrt{R}}{1 - R}\,,
$$

where $\mathcal{F}$ is the **finesse**. On resonance, when the round trip is a whole number of wavelengths, all the light gets through, however good the mirrors. The peaks repeat every $2\pi$ in $\varphi$, and their width is $1/\mathcal{F}$ of that spacing.

<iframe src="fabry-perot.html" title="A Fabry-Perot: the transmission against round-trip phase, and the phasors of successive round trips added head to tail" style="width:100%; height:900px; border:0"></iframe>

**Try:** press **On resonance**: the phasors all point the same way, and although each is small, there are many of them, and they add up to exactly 1. Now move the phase a little off resonance: the phasors curl round into a spiral, and the sum collapses. Press **Half way**: the phasors alternate in direction and nearly cancel. Compare **$R = 0.1$** and **$R = 0.8$**: with weak mirrors there are only a few phasors and the transmission varies gently, like the fringes of a thin film; with good mirrors there are many phasors, the spiral winds up after a tiny change of phase, and the peaks become sharp. This is why a Fabry–Perot can measure wavelengths, or hold a laser's frequency, so precisely. Press **Play** to sweep the phase, as by moving one mirror or tuning the wavelength.

## Thin films

### Anti-reflection coatings

A thin layer on a surface is a Fabry–Perot with weakly reflecting surfaces. To a good approximation it gives two reflections, one from each side of the layer, and the two reflected waves interfere (Optics f2f, Example 3.6 and Fig. 3.22). The reflection at each surface is given by the Fresnel coefficients of [Chapter 2](chapter02.md). If the light that goes through the layer and back is delayed by half a wavelength, the two reflections arrive out of step and cancel. For a layer of index $n_1$ and thickness $\ell$ on a substrate of index $n_2$, the reflection vanishes when the layer is a quarter wave thick, $n_1\ell = \lambda/4$ (or $3\lambda/4$, $5\lambda/4$, …), and its index is

$$
n_1 = \sqrt{n_0 n_2}
$$

(eqn (3.44)), which makes the two reflections equally strong. This is an anti-reflection coating. The same interference gives the colours of soap bubbles and oil films on water, where the thickness that cancels the reflection depends on the wavelength.

<iframe src="thin-film.html" title="A wave reflected and transmitted by a thin layer on glass: the separate reflections and their sum, with the reflectivity against the layer thickness" style="width:100%; height:1150px; border:0"></iframe>

**Try:** change the layer thickness and watch the total reflected wave in the bottom panel come and go. For a layer index between those of air and the substrate, the two reflections add when the light's round trip in the layer is a whole number of wavelengths, and cancel when it is a half-integer. Press **Quarter wave** and then **$n_1 = \sqrt{n_2}$**: the reflection vanishes. With any other layer index a quarter-wave layer cannot remove the reflection, because the two reflections are not equally strong. Make the layer index larger than the substrate's: now the second reflection changes sign, and a quarter-wave layer makes the reflection stronger. Many such layers make a mirror: see *High-reflection coatings*, below. The layers are drawn a few wavelengths thick so that the waves in them are easy to see; real coatings are a quarter wave thick, about 0.1&nbsp;μm.

### High-reflection coatings

A single layer reflects only a little: a quarter-wave layer of high index on glass reflects about a third of the light. To make a mirror we use many layers, alternating between a high index $n_\mathrm{h}$ and a low index $n_\mathrm{l}$, each a quarter of a wavelength thick at the design wavelength $\lambda_0$. Every surface reflects a little, and, as for the many slits above, the reflections arrive in step: the light that crosses a layer and comes back has gone an extra half wavelength, and the reflections at a low-to-high and a high-to-low surface have opposite signs, so the two half-turns of phase make a whole turn. With $N$ bilayers on glass of index $n_\mathrm{g}$, the reflectivity at $\lambda_0$ is

$$
R = \left(\frac{1 - Y}{1 + Y}\right)^2, \qquad Y = \left(\frac{n_\mathrm{h}}{n_\mathrm{l}}\right)^{2N} n_\mathrm{g}\,,
$$

which approaches 100% as $N$ grows. The same idea, a periodic stack of layers, is used in laser mirrors, in the polarizing beam-splitter of Optics f2f, Section 4.10, and in the iridescent colours of some butterfly wings and beetles.

<iframe src="hr-coating.html" title="The light wave entering a stack of quarter-wave layers on glass, with the reflectivity of the stack against wavelength" style="width:100%; height:900px; border:0"></iframe>

**Try:** press **$N = 2$**, **$N = 4$** and **$N = 8$**: the reflectivity at 500 nm goes from 72% to 96% to 99.94%. In front of the stack, the incident and reflected waves form a standing wave; the more the stack reflects, the deeper its nodes. Inside the stack the field dies away within a few layers, so little reaches the glass. Now change the wavelength: the layers are no longer a quarter wave thick, the reflections drift out of step, and outside a band of high reflection the stack lets most of the light through. More layers give sharper edges to the band; a larger difference between $n_\mathrm{h}$ and $n_\mathrm{l}$ makes it wider.

## Python code

The Python code for this chapter is in the [Code Book, Chapter 3](https://opticsf2f.github.io/Opticsf2f_CodeBook/Chapter3.html).

- [3.1 Standing wave](https://opticsf2f.github.io/Opticsf2f_CodeBook/StandingWave.html)
- [3.2 Plane wave interference](https://opticsf2f.github.io/Opticsf2f_CodeBook/PlaneWavesN.html)
- [3.3 Curved waves interference](https://opticsf2f.github.io/Opticsf2f_CodeBook/CurvedWaves.html)
- [3.4 Diffraction grating: $N$-slit interference](https://opticsf2f.github.io/Opticsf2f_CodeBook/Grating.html)
