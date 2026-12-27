# A Two-Ball Billiard

*Pi by Counting*

**Paul Henkiel**

My Mathematica notebook · 2023 and 2024

- [Read the PDF](https://henkielp.github.io/pi-by-counting/notebooks/a-two-ball-billiard-2024/A%20two%20ball%20billiard%202024.pdf)
- [Download the original Mathematica notebook](https://henkielp.github.io/pi-by-counting/notebooks/a-two-ball-billiard-2024/A%20two%20ball%20billiard%202024.nb)
- [View the notebook source on GitHub](./A%20two%20ball%20billiard%202024.nb)

I exported the PDF on December 26, 2026. Mathematica printed dots in place of the input and output numbers. The cell numbers I refer to below are those in my original notebook.

I put this Mathematica notebook together because I wanted to understand how the two-ball billiard works.

If you want to download just one of my Mathematica notebooks on the billiard problem, [`A two ball billiard 2024.nb`](./A%20two%20ball%20billiard%202024.nb) is the one I’d recommend.

Have you tried the instruments in [*Pi by Counting*](https://henkielp.github.io/pi-by-counting/)? I think you’ll recognize where some of them came from.

As I recall, I started out wanting to know where the two balls were at the time of each collision. Well, if I know where they are and when they’re there, I can make a displacement versus time graph.

What would the velocity versus time graph look like?

One question led to another. Let me show you what I mean.

<details>
<summary>Where do I start if I want to try this in Mathematica?</summary>

On GitHub, open the notebook link above and use the download arrow on the file page. I’d keep the original and work on a copy.

I saved this notebook with Mathematica 12.1 for Windows. I worked on it on and off. Some input and output numbers occur more than once. You can follow along here just by looking at the saved graphs. I’ll have you jumping around in the notebook a little.

If you want to do a calculation, here’s a place to start. Look under *Fold back the coordinates* for `nMax` in `In[3]` and under *Collision times* for `collisionTime` in `In[25]`. Evaluate both definitions. Now try this in a new cell.

```mathematica
Table[collisionTime[1, 4, n], {n, 1, nMax[1, 4]}] // N
```

Compare your six answers with `Out[354]`. Change both 4’s to 10 and try it again.

To draw the unfolded trajectory, evaluate `nMax` first. The graph comes first on the page. You’ll find the definition of `nMax` farther down. Evaluate the definition of `x` under *Unfolded x coordinates* and the definition of `unfoldedTrajectory` in `In[2]`. Then try

```mathematica
unfoldedTrajectory[1, 4]
```

If you change the masses and redraw the velocity arrows, watch the last arrow. Look at my definition of `exitVector` in `In[18]`. See the 6 in `foldBack[m, M, 6]`? That works for the six collisions in my drawing. With 1 kg and 10 kg the last arrow points the wrong way. The calculated speeds are still correct.

</details>

## Where are the balls?

Put a 1 kg ball at rest one meter from a wall. Have a 4 kg ball approach it at one meter per second. I’ll call the mass of the little ball $m$ and the mass of the big ball $M$. Treat the balls as point masses on a frictionless track. All the collisions are elastic.

Start the clock when the two balls first collide. Count that collision and all the others, including the ones with the wall.

Take a look at my drawing under *Unfolded trajectory*. Follow the red line from right to left. How many times does it cross a blue line?

**Six.**

How did I get one point, $P$, out of two balls?

Multiply the big ball’s distance from the wall by $\sqrt M$ and the little ball’s distance from the wall by $\sqrt m$. Those are the horizontal and vertical coordinates of $P$. Each time the path would reflect, I unfold it. Now I have a straight line.

Suppose I fold it back. Where are the balls at the second collision?

Look at `foldBack[1, 4, 2]` in `In[68]`. I get 1.25 for the horizontal coordinate and a number very close to zero for the vertical coordinate.

The little ball is at the wall. Is the big ball 1.25 meters from the wall?

Wait a minute. At the first collision it was only one meter from the wall and it’s still going toward the wall!

I have to divide 1.25 by $\sqrt{4}$. The big ball is **0.625 meters** from the wall.

Now look at `foldBack[1, 4, 3]` in `In[64]`. I get about 0.9091 and 0.4545. Divide the first number by 2. Where are the two balls now?

They’re both about 0.4545 meters from the wall. They’ve just met again.

You can fold and unfold the path yourself in [The Unfolding](https://henkielp.github.io/pi-by-counting/#unfolding). Choose $1:4$.

## When does the little ball hit the wall?

Look at the table of $x$ coordinates in the 1 kg and 4 kg example. How far does $P$ travel from the first crossing to the second?

$$
x_1-x_2=2-0.75=1.25.
$$

Why did I subtract $x_2$ from $x_1$? The point is moving to the left. Its $x$ coordinate is decreasing.

Call the initial speed of the big ball $V$. In these coordinates the point travels at a speed of $\sqrt{M}V$. With $M=4$ and $V=1$, that gives me 2.

$$
t_2=\frac{1.25}{2}=0.625\text{ s}.
$$

I got 0.625 twice. One answer is in meters and the other is in seconds. What would happen to those two answers if I doubled the initial speed of the big ball?

<details>
<summary>Try it before you look at my answer.</summary>

Draw the unfolded path a second time. The two paths would lie right on top of one another. The angle between the blue lines depends on the mass ratio. Doubling the speed doesn’t change where the red line crosses them.

The big ball is still 0.625 meters from the wall at the second collision. It gets there in 0.3125 seconds.

In `collisionTime` I measured time in units of $L/V$, where $L$ is the initial distance of the little ball from the wall. In the original example that unit is one second. Double $V$ and it’s half a second.

</details>

<details>
<summary>One qualification about the number of collisions</summary>

Call the angle between successive blue lines $\alpha$. Its tangent is $\sqrt{m/M}$. In `nMax` I used the floor of $\pi/\alpha$. That works for the 1 kg and 4 kg balls. The last collision has to satisfy $n\alpha<\pi$. In general the count is

$$
n_{\max}=\left\lceil\frac{\pi}{\alpha}\right\rceil-1.
$$

Try two balls of equal mass. I get three collisions. A fourth ray would be parallel to the path of $P$. In that case my `nMax` gives one collision too many.

</details>

## What would a displacement versus time graph look like?

Go to `Out[151]`, *Displacements for the masses with m/M = 1/4*. I called this a displacement graph. What I plotted was each ball’s position measured from the wall. Both balls are one meter from the wall when I start the clock.

Follow the line for the little ball. Each time it gets down to zero, the little ball hits the wall. Each time the two lines meet, the balls collide.

Can you find all six collisions?

Now try [The Clacking Machine](https://henkielp.github.io/pi-by-counting/#blocks). Choose $1:4$ and press **Play**. Listen. Each one of those six places on the graph has a sound.

## What would the velocity versus time graph look like?

Go back to that first trip to the wall. What’s the slope of the little ball’s line?

$$
\frac{0\text{ m}-1\text{ m}}{0.625\text{ s}}=-1.6\text{ m/s}.
$$

What’s the slope just after it hits the wall?

Now look at `Out[28]`, my velocity graph for the little ball, and at the first three columns of `Out[125]`. I’ve taken the direction away from the wall to be positive.

| Velocity (m/s) | Before collision 1 | After collision 1 | After collision 2 |
| --- | ---: | ---: | ---: |
| Little ball | 0 | −1.6 | +1.6 |
| Big ball | −1 | −0.6 | −0.6 |

How much did the velocity of the little ball change when it hit the wall?

**3.2 m/s.**

How much did its speed change?

**It didn’t.**

At 0.625 seconds there’s a corner on the displacement graph and a jump on the velocity graph. If I plot the speed, I can go right past that collision and never know it happened.

<details>
<summary>Where can I see both graphs together?</summary>

Look under *Displacement and Velocity for the small mass with m=1kg and M=10kg*. In `Out[142]` in that section I plotted both on the same set of axes. Here I’ve changed the mass of the big ball to 10 kg.

Pick a straight section of the displacement graph. Is its slope positive or negative? Look at the sign of the velocity during that same time interval. One graph is in meters and the other is in meters per second.

Mathematica joined successive points with straight lines. The change in velocity at a collision in this problem is instantaneous.

</details>

## What would the speed versus time graph look like?

Leave the mass of the little ball at 1 kg. Increase the mass of the big ball to 10,000 kg.

Look at `Out[360]` and then at `Out[386]`. Here are the two lists I asked Mathematica to plot.

```mathematica
velocityTimeList[1.0, 10000]
Abs[velocityTimeList[1.0, 10000]]
```

I took the absolute value of the velocity. I also limited the second graph to the first two seconds.

Look at the shape of that second graph in the vicinity of one second.

Does it look familiar?

What did I put immediately below it?

[A link to the Cauchy distribution.](https://en.wikipedia.org/wiki/Cauchy_distribution)

Mathematica dates the link to October 24, 2023. Why did I put it there?

Here’s what I said in December 2026 when we were getting this notebook ready for GitHub.

> It looked to me to be a **Cauchy distribution**.

As it turns out, I was close.

What happens if I square the speed?

Wait a minute. I did square it.

Take a look at `In[117]`. What was I doing?

**I was checking conservation of energy.**

I’d already done that calculation for the 1 kg and 4 kg balls. I squared the speed of each ball to calculate its kinetic energy. Then I added the two energies. Here’s `Out[117]`.

```text
{2, 2, 2, 2, 2, 2, 2}
```

Why are there seven 2’s if I only had six collisions?

I calculated the total kinetic energy before the first collision and after each of the six collisions. I got 2 joules each time.

What would I have seen if I’d plotted just the kinetic energy of the little ball?

<details>
<summary>How fast can the little ball go?</summary>

Go back to the 10,000 kg ball moving at one meter per second. Suppose I could give the little ball all 5,000 joules of kinetic energy.

$$
\frac12(1)v^2=5000.
$$

That gives me 100 m/s. Does it get there?

**Almost.** The largest speed in the data for `Out[386]` is about 99.995813 m/s.

There are two things I’d correct just above that graph. Conservation of energy gives me an upper limit, $V\sqrt{M/m}$. Whether the little ball gets to that speed is another question. I also wrote the mass ratio upside down in the heading. It’s $M/m=10{,}000$.

</details>

## Where did the wall collisions go?

Look at `Out[21]` under *Velocity vectors*. There were six collisions. Why did I draw seven arrows?

Have you tried [The Velocity Circle](https://henkielp.github.io/pi-by-counting/#velocity)? Choose $1:4$.

Here’s something we worked out in 2026. Turn on **Speed** and **Envelope**. Step from the first collision to the second.

Watch where the blue step meets the dashed curve at 0.625 seconds.

That’s when the little ball hits the wall.

Try it again with the next wall collision. The speed of the little ball agrees with the value of the smooth curve at every wall collision.

What happens at one second? The curve gives me 2 m/s. Look at `Out[354]` and `Out[125]`. I’m between collisions 3 and 4. The little ball is moving at **1.92 m/s**.

The little ball’s speed stays constant between collisions. Its kinetic energy changes in steps. Go back to the first wall collision. Just before it, I get $\tfrac12(1)(-1.6)^2=1.28$ joules. Just after it, I get $\tfrac12(1)(+1.6)^2=1.28$ joules.

Now suppose I square the **smooth curve** that passes through the speeds at the wall.

There’s the shape I thought I recognized.

In physics I’d call it a Lorentzian. Extend the curve over the whole real line and scale it so the area under it is one. Now I have the Cauchy probability density.

Am I saying the collisions occur at random? No. I can tell you exactly when each one occurs.

Take a look at [The Flyby](https://henkielp.github.io/pi-by-counting/#flyby). The blue dots mark the wall collisions. The smooth curve can also cross a step between collisions. Look for the dots.

<details>
<summary>How do I get the smooth curve from the drawing?</summary>

Write $\varepsilon=m/M$. Measure time $t$ in units of $L/V$ and speed in units of $V$. Here $L$ is the initial distance of the little ball from the wall and $V$ is the initial speed of the big ball. In my original example those units are one second and one meter per second.

In my drawing the angle between successive reflection lines is $\alpha$, where $\tan\alpha=\sqrt{\varepsilon}$. The red line is at a height of $\sqrt{m}L$. Where does it cross the line at angle $n\alpha$?

$$
x_n=\sqrt{m}L\cot(n\alpha).
$$

The point $P$ travels a distance $x_1-x_n$ to get to the nth crossing. Divide by its speed, $\sqrt{M}V$, and express the time in units of $L/V$. I get the expression I used in `In[25]` under *Collision times*.

$$
t_n=1-\sqrt{\varepsilon}\cot(n\alpha).
$$

Look at the even-numbered collisions. Those are the ones with the wall. When I fold the path back, the magnitude of the vertical component of the velocity of $P$ at one of those collisions is $\sqrt{M}V|\sin(n\alpha)|$. Divide by $\sqrt m$ to get the speed of the little ball.

$$
\frac{|v_n|}{V}=\frac{|\sin(n\alpha)|}{\sqrt{\varepsilon}}.
$$

What happens if I put the time of that collision into the following function?

$$
f(t)=\frac{1}{\sqrt{\varepsilon+(t-1)^2}}.
$$

I get

$$
f(t_n)=\frac{1}{\sqrt{\varepsilon[1+\cot^2(n\alpha)]}}
=\frac{|\sin(n\alpha)|}{\sqrt{\varepsilon}}.
$$

Try the first wall collision for the 1 kg and 4 kg balls.

$$
f(0.625)=\frac{1}{\sqrt{1/4+(0.625-1)^2}}=1.6.
$$

There’s the speed we got from the slope of the displacement graph.

Multiply $f(t)^2$ by $\tfrac12 mV^2$ and I have a smooth curve through the kinetic energies of the little ball at the wall. Multiply $f(t)^2$ by $\sqrt{\varepsilon}/\pi$ and I get

$$
p(t)=\frac{1}{\pi}\frac{\sqrt{\varepsilon}}{(t-1)^2+\varepsilon}.
$$

That’s the [Cauchy probability density](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3663.htm) with location 1 and scale $\sqrt{\varepsilon}$.

</details>

<details>
<summary>How could I tell the two shapes apart? Measure their widths.</summary>

Suppose I give you two smooth curves with the same height at the peak. One was made from the speed curve and the other from its square. Which one is which?

Draw a horizontal line halfway up the peak. Measure the distance between the two places where the line cuts each curve. That’s the full width at half maximum.

For the speed curve, $f(t)=f(1)/2$ when $(t-1)^2=3\varepsilon$. For its square, $f(t)^2=f(1)^2/2$ when $(t-1)^2=\varepsilon$.

For the 1 kg and 10,000 kg balls, $\varepsilon=m/M=0.0001$ and $L/V=1$ second.

| Smooth curve | Full width in units of $L/V$ | Width in this example |
| --- | ---: | ---: |
| Speed | $2\sqrt{3\varepsilon}$ | 0.034641 s |
| Speed squared | $2\sqrt{\varepsilon}$ | 0.020000 s |

The wider one is the speed curve. It’s $\sqrt 3$ times as wide.

Here’s a way to try it in Mathematica. I’ve divided each curve by its peak value. The horizontal line is at half the height of either curve.

```mathematica
With[{s = 0.01},
 Plot[{s/Sqrt[s^2 + (t - 1)^2], s^2/(s^2 + (t - 1)^2), 1/2},
  {t, 0.96, 1.04}, PlotRange -> {0, 1.05},
  PlotStyle -> {Blue, RGBColor[0.76, 0, 0.2], Directive[Gray, Dashed]},
  AxesLabel -> {"Time (s)", "Fraction of peak"}]]
```

I added this experiment for the README in December 2026.

</details>

<details>
<summary>How well does the curve agree with the data in my notebook?</summary>

For the 1 kg and 10,000 kg balls I get 314 collisions. Every other one is a collision with the wall.

`Out[386]` shows only the first two seconds. How could we check all 157 wall collisions when the last one occurs at about 6.89 seconds?

The data are still there. I limited the part of the graph Mathematica displayed. The saved plot contains 1,026 pairs of times and speeds. The first 156 wall collisions fall within the two seconds shown. The last wall collision is collision 314. See `Out[400]`.

In December 2026 we took the times of the even-numbered collisions from `Out[403]` and compared the speeds in `Out[386]` at those times with the values of $f(t)$. All 157 agreed to within $10^{-12}$ m/s.

</details>

## How many collisions occur in two tenths of a second?

On November 27, 2024, I plotted the positions of both balls as functions of time. I marked the times of the collisions in red. Look at `Out[181]` and then at the close-up in `Out[183]`.

For the speed graph I used masses of 1 kg and 10,000 kg. For these two graphs I used 0.0001 kg and 1 kg. Did I change the collision times?

I divided **both** masses by 10,000. I left the distance and the initial speed alone. I got the same 314 collision times.

Look at the horizontal scale I chose for the close-up.

**0.9 to 1.1 seconds.**

If you’ve seen [*Are They Twins? Two Ways to Estimate π*](https://www.youtube.com/shorts/ropjx5xZCLo), you’ve seen that interval before.

How many of those red marks are there?

Try [The Collision Clock](https://henkielp.github.io/pi-by-counting/#count). Choose $1:10{,}000$ and set the band to $1\text{ s}\pm0.1\text{ s}$.

**295 of the 314 collisions.**

I used that interval in the 2024 graph. I don’t find the count of 295 written in this notebook. We counted the marks in the saved data while checking the notebook in December 2026.

<details>
<summary>How do I count the red marks in Mathematica?</summary>

With `nMax` and `collisionTime` defined, try

```mathematica
times = Table[collisionTime[0.0001, 1, n], {n, 1, nMax[0.0001, 1]}];
Length[Select[times, 0.9 <= # <= 1.1 &]]
```

Let’s check the two ends of the interval.

| Collision | Time (s) |
| ---: | ---: |
| 9 | 0.88918534 |
| 10 | 0.90033021 |
| 304 | 1.09799502 |
| 305 | 1.10875220 |

Start with collision 10. Stop with collision 304. How many did I count?

$$
304-10+1=\boxed{295}.
$$

The time scale in `Out[181]` ends at 5.1 seconds. The last collision occurs at about 6.89 seconds, well outside both pictures. All 314 times are in the data for the red marks.

</details>

<details>
<summary>Can I get the 295 from the same curve I just squared?</summary>

Here’s another way we checked the count while preparing this README.

Write $\varepsilon=m/M$ and use $L/V$ as the unit of time, one second in this example. The reflection lines in my drawing are separated by the angle $\alpha=\arctan\sqrt{\varepsilon}$. My expression for the time of collision $n$ is $t_n=1-\sqrt{\varepsilon}\cot(n\alpha)$.

Suppose I give you the time and ask you for the collision number. Solve for $n$. Let the answer vary continuously and call it $\nu(t)$.

$$
\nu(t)=\frac{\pi/2+\arctan((t-1)/\sqrt{\varepsilon})}{\alpha}.
$$

At the time of collision 10, I get 10. At the time of collision 11, I get 11. In between, I get a number between 10 and 11.

How fast is this number changing?

$$
\frac{d\nu}{dt}
=\frac{\sqrt{\varepsilon}}{\alpha}
  \frac{1}{\varepsilon+(t-1)^2}
=\frac{\pi}{\alpha}p(t).
$$

Here $p(t)$ is the Cauchy density with location 1 and scale $\sqrt{\varepsilon}$. There’s the Lorentzian again. You can compare the smooth collision rate with the actual counts in [The Flyby](https://henkielp.github.io/pi-by-counting/#flyby).

With $\varepsilon=0.0001$ I get

$$
\nu(0.9)=9.967197\ldots,\qquad
\nu(1.1)=304.202539\ldots
$$

Which whole numbers did I go through?

10, 11, 12, all the way up to 304.

**295.**

</details>

## What’s this got to do with the Mandelbrot set?

I learned about the Mandelbrot problem first, from Dr. Holly Krieger and Brady Haran in [*Pi and the Mandelbrot Set*](https://www.youtube.com/watch?v=d0vY0CKYhPY) and [*Pi and Mandelbrot (extra footage)*](https://www.youtube.com/watch?v=r8Ksuc7T-VQ) on Numberphile and Numberphile2.

Start with zero on your calculator. Square it and add 0.2501. Square the answer and add 0.2501. Keep going until you get a number greater than 2.

It takes 312 steps. How many of your answers were between 0.4 and 0.6?

**295.**

You can try both experiments in [the Exhibit](https://henkielp.github.io/pi-by-counting/#exhibit). Go to *Are They Twins?* and choose $\varepsilon=0.0001$ and a stopping value of 2.

An awful lot of the counting in the billiard problem takes place in the vicinity of one second. An awful lot of the counting on the calculator takes place in the vicinity of ½.

That brings me back to a question I had in February 2019. How do the two sets of numbers compare if I take them one at a time?

That’s what you can try in [The Bridge](https://henkielp.github.io/pi-by-counting/#bridge).

<details>
<summary>Why does The Flyby count 157 clacks where the Exhibit counts 295?</summary>

How wide did you make the band?

In the Exhibit I counted the collisions within 0.1 second of one second. In *The Bridge* and *The Flyby* the half-width is $\sqrt{\varepsilon}$ in units of $L/V$. Here that’s 0.01 second.

| Time interval | Collisions in the interval |
| --- | ---: |
| 0.9 to 1.1 seconds | 295 |
| 0.99 to 1.01 seconds | 157 |

That second interval is the full width at half maximum of the Lorentzian. Go to [The Flyby](https://henkielp.github.io/pi-by-counting/#flyby). Choose $1:10{,}000$ and look at **Full run in band**. Start with collision 79 and stop with collision 235. I get $235-79+1=157$. I’m counting both kinds of collisions in that band.

I also get 157 if I count just the wall collisions over the entire run.

What about the 157 I get when I press **Midpoint** in *The Bridge*? At $\varepsilon=0.0001$ I’m comparing the 157th collision with the 157th calculator step.

The equality of the two counts of 295 depends on the example and the intervals I chose. Try $\varepsilon=0.01$ in the Exhibit. I get 16 clacks and 15 calculator steps in the two bands.

</details>

## A historical note

By February 2019 I could tell you when the nth collision would occur. When I went back to the problem in 2023, I wanted to see what the balls were doing in between.

I’ve taken you through the questions in the order I remember asking them. I went back and forth in the notebook.

<details>
<summary>Why does the filename say 2024? When did I put in the Cauchy link?</summary>

The earliest cell date I found is September 23, 2023, in the chapter heading. The calculations of the unfolded coordinates go back to October 20.

In [our project notes](https://github.com/henkielp/pi-by-counting/blob/main/REFERENCES.md) we had dated my observation of the shape of the speed graph to November 27, 2024. Then we looked at Mathematica’s [`CellChangeTimes`](https://reference.wolfram.com/language/ref/CellChangeTimes.html).

Here’s what I found for **October 24, 2023**. I converted the times from GMT to Arizona time and left off fractions of a second. Each time is the last entry for the cell unless I’ve indicated otherwise.

| Arizona time (a.m.) | What’s in the notebook |
| --- | --- |
| 12:34:19 | `Out[117]`, the seven values of the total kinetic energy |
| 3:33:42 | `Out[360]`, the velocity graph |
| 4:58:48 | `Out[386]`, the speed graph |
| 5:12:03 | `In[390]`, the assignment to `smallMassSpeeds` |
| 5:18:41 | The heading above the speed graph |
| 5:24:56 to 5:25:11 | The recorded editing interval for `In[399]`, the hyperlink |
| 5:25:13 | `Out[399]`, the link to the Cauchy distribution |
| 5:30:42 | `Out[403]`, the collision times plotted against collision number |

Look at what I assigned to `smallMassSpeeds` in `In[390]`.

```mathematica
smallMassSpeeds = Abs[velocityTimeList[1.0, 10000]];
```

And here’s what I entered in `In[399]`.

```mathematica
Hyperlink["Cauchy distribution",
 "https://en.wikipedia.org/wiki/Cauchy_distribution"]
```

The last entries for the speed graph and the hyperlink output are about 26 minutes apart. In the saved notebook the link is immediately below the speed graph.

The first entries for the energy calculation in `In[117]` are from October 22. I had already squared the velocities of the two balls to check conservation of energy.

Mathematica kept a record of changes to the cells. It didn’t keep a copy of what was in each cell at every edit. For example, the cell with the collision-time graph, `Out[403]`, has entries both before and after the one for the hyperlink. The first entry for the particular displacement graph I asked you to look at, `Out[151]`, is October 25. The last one is November 27, 2024.

I can show you the speed graph and the link in cells dated October 24, 2023. Why I put the link there is my recollection. I can’t tell you from a timestamp when the resemblance first occurred to me. I don’t find a derivation of the Cauchy density in this notebook.

**November 2024.** I went back to the notebook on November 18 and 27. The last recorded cell change is at 1:09:10 p.m. on November 27 in `Out[183]`, the close-up from 0.9 to 1.1 seconds.

**July 2026.** Our project notes date the analysis of the shape of the speed curve and its agreement with the speeds at the wall to July 2026.

**December 2026.** We examined the original notebook, checked the saved data and worked out the examples for this README. That’s when I explained why I had put the link there.

</details>

<details>
<summary>Where did the billiard problem and the collision clock come from?</summary>

I learned of the billiard problem from Grant Sanderson’s 3Blue1Brown videos. At the beginning of this notebook I put a link to [*How colliding blocks act like a beam of light...to compute pi.*](https://www.youtube.com/watch?v=brU5yLm9DZM) and a link to Gregory Galperin’s [*Playing Pool with π*](https://rcd.ics.org.ru/RD2003v008n04ABEH000252/) (2003).

The black and white drawing of the two balls and the wall is Galperin’s Figure 1, page 377. It’s excluded from [my license for the educational materials](https://github.com/henkielp/pi-by-counting/blob/main/LICENSE-CC-BY.md).

I independently worked out my expression for the time of the nth collision in February 2019. I didn’t publish it then. See [*Collision Times.nb*](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/collision-times) and [the photographs of my notes taken on March 18, 2019](https://henkielp.github.io/pi-by-counting/#unfolding/photos). You’ll recognize the six crossings.

X. M. Aretxabaleta and colleagues published the expression for the collision time in equation (33) of [*The Dynamics of Digits*](https://www.mdpi.com/2227-7390/8/4/509) (2020). Their equations (38) through (41) give the angles and velocities. Their $\beta$ is my $\alpha$.

Here’s something interesting. Multiply the big ball’s distance from the wall by the speed of the little ball at each wall collision. I get the same answer every time.

Aretxabaleta and colleagues credit P. D. Weidman with this result. See equation (17) of *The Dynamics of Digits* and Weidman’s 2013 paper, [*On the Digits of π*](https://doi.org/10.1007/s00283-013-9393-5).

There’s another way to get the smooth speed curve from *The Dynamics of Digits*. Equations (22) and (24) give me $LV$ for that product in my notation. Equation (42) gives the big ball’s distance at those collisions. Divide $LV$ by that distance and you have the speed of the little ball. In my units that gives the same $f(t)$.

I’m describing how I came to ask the question about the shape of the graph. I make no claim of priority for the result.

</details>

[References and original records](https://github.com/henkielp/pi-by-counting/blob/main/REFERENCES.md)

---

I wrote the Mathematica notebook in 2023 and 2024. Claude (Anthropic) and ChatGPT (OpenAI) helped me develop *Pi by Counting* in 2026. ChatGPT helped me write this README and used Python to check the calculations and the data in the saved graphs.
