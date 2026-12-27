# Compare Collision Times with Mandelbrot Iterations

*Pi by Counting*

**Paul Henkiel**

My Mathematica notebook · February 12 and 24, 2019

- [Read the PDF](https://henkielp.github.io/pi-by-counting/notebooks/compare-collision-times/Compare%20Collision%20Times%20with%20Mandelbrot%20Iterations.pdf)
- [Download the original Mathematica notebook](https://henkielp.github.io/pi-by-counting/notebooks/compare-collision-times/Compare%20Collision%20Times%20with%20Mandelbrot%20Iterations.nb)
- [View the notebook source on GitHub](./Compare%20Collision%20Times%20with%20Mandelbrot%20Iterations.nb)

On December 26, 2026, I exported the PDF from a copy of my 2019 notebook.

I wanted to know if these two problems were counting to π in the same way. So I plotted the collision times and the Mandelbrot iterations together.

Then I subtracted them.

I learned of the Mandelbrot problem first, from Dr. Holly Krieger and Brady Haran in two Numberphile videos, [Pi and the Mandelbrot Set](https://www.youtube.com/watch?v=d0vY0CKYhPY) and [Pi and Mandelbrot (extra footage)](https://www.youtube.com/watch?v=r8Ksuc7T-VQ).

Then I saw Grant Sanderson’s 3Blue1Brown video [The most unexpected answer to a counting puzzle](https://www.youtube.com/watch?v=HEfHFsfGXjs). An awful lot of the counting on my calculator took place in the vicinity of 0.5. What could I look at in the billiard ball problem that behaved that way?

[Listen to the collisions](https://www.youtube.com/watch?v=jsYwFizhncE&t=48s) in Grant’s second video, *Why do colliding blocks compute pi?* When do most of them occur?

## What do I put alongside the first collision?

Let’s put a 1 kg ball at rest one meter from a wall. Have a 100 kg ball approach it at one meter per second. Assume point masses, a frictionless track and elastic collisions. Start the clock at the first collision. Count the hits on the wall, too.

Of the 31 collisions, 16 occur between 0.9 and 1.1 seconds. Let’s compare the time of each collision with a number on my calculator.

The ratio of the small mass to the large one is 0.01. Add that to 0.25. Now start with zero, square it and add 0.26. I get 0.26. Do it again and I get 0.3276.

Now I have two zeros. One is the time of the first collision. The other is the number I put into my calculator **before** I did the first calculation.

Which number do I put alongside the first collision, 0.26 or zero?

I tried both. Here’s how the two plots start.

| Collision | Time in seconds | Calculator, `In[18]` | Calculator, `In[19]` |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 0.26 | 0 |
| 2 | 0.505 | 0.3276 | 0.26 |

## Was it 312 or 314 iterations?

Make the big ball 10,000 times as massive as the small one. Now the mass ratio is 0.0001. I get 314 collisions. How many times do I have to square a number and add 0.2501?

That depends on when I stop.

| Iteration | Calculator value, rounded |
| ---: | ---: |
| 312 | 2.382092 |
| 313 | 5.924462 |
| 314 | 35.349350 |

In [*Are They Twins?*](https://www.youtube.com/shorts/ropjx5xZCLo) I stop as soon as I get a number greater than 2. In this notebook I keep going as long as the number is less than 6. See `In[16]`. For this example that takes two more iterations.

So I have 314 collision times and 314 calculator values. Put the zero back at the beginning of the calculator list. How many numbers do I have now?

315.

Look at `In[23]`. I dropped the last number, the very one that told me to stop. Then I subtracted each calculator value from the corresponding collision time in seconds.

## How close did I get to one half?

On February 11, 2019, I plotted a tangent approximation in each of two Mathematica notebooks. In *Collision Times.nb* I used mass ratios of 1 to 100 and 1 to 10,000. In *Pi IN THE MANDELBROT SET.nb* I added 0.000001 to 0.25.

So I used different values of $\varepsilon$. Now let’s use the same $\varepsilon$ for the mass ratio and for the amount added to 0.25.

Let $t_n$ be the time of collision $n$ in units of one second and $z_n$ the result of calculation $n$. For small $\varepsilon$, near the middle of the count, my approximations look like this.

$$
\begin{aligned}
t_n &\approx 1+\sqrt{\varepsilon}\tan\left(n\sqrt{\varepsilon}-\frac{\pi}{2}\right),\\
z_n &\approx \frac{1}{2}+\sqrt{\varepsilon}\tan\left(n\sqrt{\varepsilon}-\frac{\pi}{2}\right).
\end{aligned}
$$

Pick the same value of $n$ in both approximations. Subtract the second from the first. You don’t have to evaluate either tangent.

What’s left? Exactly ½.

What happens when I use the actual collision times and do the iterations?

Remember the two zeros? In my difference plot I paired the first collision with the zero I started with. In *The Bridge* I pair the first collision with the result of the first calculation.

Let’s pick a point in the middle of the plot. I’ll use collision 157. It occurs at 0.99999151 seconds. Here’s what I get both ways, rounded to eight decimal places.

| Which calculation? | Iteration | Calculator value | Difference |
| :--- | ---: | ---: | ---: |
| My 2019 plot, `Out[23]` | 156 | 0.50052917 | **0.49946234** |
| [The Bridge](https://henkielp.github.io/pi-by-counting/#bridge) | 157 | 0.50062945 | **0.49936206** |

Subtract the second answer from the first. The collision time drops out. What’s left?

**One step on the calculator.**

Do I get close to ½ everywhere in my plot? Go back to the first collision. Zero minus zero is zero.

In [*Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/#correspondence) I explain why the two sets of numbers come so close to being half a unit apart in the middle of the count.

## When did I do this?

On February 11, 2019, I was calculating collision times in *Collision Times.nb*. The following day I was comparing them with Mandelbrot iterations.

How do I know when I did this?

Mathematica keeps a record of when changes are made to individual cells. The times in [`CellChangeTimes`](https://reference.wolfram.com/language/ref/CellChangeTimes.html) are in GMT. The times I give here are Arizona time.

**February 11.** In *Collision Times.nb* I called one section *Collision times by beam of light method*. That’s where you’ll find my definition of `collisionTimes`, in `In[112]`. Where did the beam of light come from? Watch Grant Sanderson’s third video, [*How colliding blocks act like a beam of light...to compute pi.*](https://www.youtube.com/watch?v=brU5yLm9DZM).

**February 12.** The first recorded edit of the title *Compare Collision Times with Mandelbrot Iterations* began at 2:17 p.m. At 2:32 p.m. I was working on the heading *Plot of Collision Times and Mandelbrot Iterations*.

The plotting commands `In[18]`, `In[19]` and `In[20]` all have edits dated February 12. The cell containing my subtraction, `In[23]`, has six recorded editing intervals that afternoon and evening. The first began at 3:26:43 p.m. The first entry for `Out[23]` follows about 13 seconds later. The last recorded edit of `In[23]` ended at 6:55:42 p.m.

**February 24.** The cell defining `collisionTimes` in this notebook, `In[9]`, has one recorded editing interval, from 7:50:10 to 7:50:34 a.m. All four plots have entries the following minute, the last one at 7:51:53 a.m. for `Out[23]`.

Mathematica kept the editing times. It didn’t keep a copy of what I had written at each edit. I can tell you I was comparing the two problems on February 12. I can’t tell you from this file exactly how I had written `collisionTimes` that day.

But I can check the answers. Go back to the beam of light section in *Collision Times.nb*. Do the collision times in those February 11 plots agree with the ones saved in this notebook?

| Mass ratio | *Collision Times.nb* | This notebook | Times that agree |
| :--- | :--- | :--- | ---: |
| 1 to 100 | `Out[114]` | `Out[18]` and `Out[19]` | 31 of 31 in each plot |
| 1 to 10,000 | `Out[115]` | `Out[20]` | 314 of 314 |

Every one of them agrees to the full precision saved in the plots.

I’ve left the notebook as I found it, including the plotting error.

<details>
<summary>How to repeat the calculation and where I made a plotting error</summary>

This copy was saved with Mathematica 11.3 for Windows. The cell numbers refer to the saved notebook. If you want to repeat the calculation, work on a copy. Evaluate `In[9]` and `In[16]`, then `In[23]`.

Call the mass of the small ball $m$ and that of the large ball $M$. Let $\varepsilon=m/M$ and $\tan\alpha=\sqrt{\varepsilon}$, with $0 < \alpha < \pi/2$. My unit of time is the time the big ball would take to reach the wall from the point of the first collision if the small ball weren’t there. That’s one second. Here are the two calculations.

$$
t_n=1-\sqrt{\varepsilon}\cot(n\alpha),\qquad 1\le n<\frac{\pi}{\alpha}.
$$

$$
z_0=0,\qquad z_{n+1}=z_n^2+\frac{1}{4}+\varepsilon.
$$

My function `collisionTimes` adds up the intervals between collisions, starting at zero. The difference I plotted in `In[23]` is $t_n-z_{n-1}$. In *The Bridge* it’s $t_n-z_n$.

**How many collisions do I count?** In *Collision Times.nb* my February 11 definition used $\lfloor\pi/\alpha\rfloor$. On February 17 I tried the corrected rule in the same notebook. See `In[9]` through `In[12]` under *Collision times by beam of light method*. The definition saved in this comparison notebook uses that rule.

$$
n_{\max}=\left\lceil\frac{\pi}{\alpha}\right\rceil-1.
$$

Why bother? Try two balls of equal mass. Then $\alpha=\pi/4$. How many collisions do you get? The two balls collide. The ball nearest the wall hits the wall. The two balls collide again. Three. The floor gives four. Grant explains [why we have to leave out that last reflection](https://www.3blue1brown.com/lessons/clacks-via-light/). Both rules give the same answer for the two mass ratios I used here.

**Where did I make the plotting error?** Look at `DataRange` in `In[20]`. If I number 314 collision times starting at zero, the last one is 313. For 315 calculator values the last one is 314. I used 314 and 315. That stretches both plots slightly along the horizontal axis. The subtraction in `In[23]` uses the lists directly, so the differences are unaffected.

You can use the checksum below to see if your copy of the notebook is identical to mine. The checksum can’t tell you when I wrote it.

**SHA-256 checksum of the notebook**

```text
355b854d54eba24b4c1f9e30267590539c7cb56066d0a6c39202549111500c0c
```

</details>

## A historical note

[Gregory Galperin](https://doi.org/10.1070/RD2003v008n04ABEH000252) gave the billiard counting method.

Take a look at the second table in [Dave Boll’s April 24, 1991 post](https://groups.google.com/g/sci.math/c/jHYDf-Tm0-8?hl=en). He called the amount he added to 0.25 `dx`. I call it $\varepsilon$. How many iterations did he get for 0.0001?

**312.**

In 1992 David Petry used a tangent function to explain the count for points just to the right of ¼. [Gerald Edgar](https://people.math.osu.edu/edgar.2/piand.html) reproduced Petry’s argument and gave one of his own.

[Aaron Klebanoff](https://www.doc.ic.ac.uk/~jb/teaching/jmc/pi-in-mandelbrot.pdf) reports that the real-axis connection was known by 1980. In 2001 he proved that the number of iterations required to exceed 2, multiplied by $\sqrt{\varepsilon}$, approaches π as $\varepsilon$ approaches zero from above.

I worked out the collision clock independently in February 2019. I didn’t publish it then.

X. M. Aretxabaleta and colleagues gave the time of collision $n$ as a sum in [equation (14)](https://arxiv.org/pdf/1712.06698v1#page=8) of their [2017 preprint](https://arxiv.org/abs/1712.06698v1). In [equation (70)](https://arxiv.org/pdf/1712.06698v1#page=21) they used a tangent function to approximate the time near the middle of the count.

You’ll find the exact expression for the collision clock in [equation (33) of their February 8, 2020 preprint](https://arxiv.org/pdf/1712.06698v2#page=13). They published it that year in [*The Dynamics of Digits*](https://www.mdpi.com/2227-7390/8/4/509), also in equation (33).

Had anybody mentioned both problems together before 2019? Yes. See the [2010 exchange between Theo Johnson-Freyd and Michael Lugo](https://mathoverflow.net/a/10658). Johnson-Freyd described the billiard count. In a comment on that answer, Lugo described approaching $-3/4$ along a vertical line. In this notebook I approached $1/4$ from the right along the real axis and compared the iterations with the collision times one at a time.

[How I came to compare the two problems](https://github.com/henkielp/pi-by-counting/blob/v1.2/HISTORY.md) · [References and original records](https://github.com/henkielp/pi-by-counting/blob/v1.2/REFERENCES.md)

---

I wrote the Mathematica notebook in 2019. Claude (Anthropic) and ChatGPT (OpenAI) helped me develop *Pi by Counting* in 2026. ChatGPT helped me write this README and used Python to check the numbers against the saved plots.
