# Pi by Counting

*The Story of the Twins*

**Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI)**

Version 1.4 · [The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb) · [Six Mathematica notebooks](#my-mathematica-notebooks) · [Thirteen photographs of my notes](./photos/2019-03/)

## Introduction

Estimate the value of π by counting.

There are two particular problems that I know of where the value of π can be estimated by counting the number of times something happens.

One is a billiard ball problem. Count the number of elastic collisions a small ball makes as it bounces back and forth between a wall and a larger ball. The other is a problem you can do on a calculator. Start with zero. Square it and add a number slightly larger than 0.25. Repeat the calculation, counting the number of times you have to do it before the result is greater than 2.

Dr. Holly Krieger and Brady Haran introduced me to the first twin, the one that lives just outside the Mandelbrot set. I learned how to estimate π by counting iterations from their two Numberphile videos, [Pi and the Mandelbrot Set](https://www.youtube.com/watch?v=d0vY0CKYhPY) and [Pi and Mandelbrot (extra footage)](https://www.youtube.com/watch?v=r8Ksuc7T-VQ).

Then I saw Grant Sanderson’s excellent 3Blue1Brown video [The most unexpected answer to a counting puzzle](https://www.youtube.com/watch?v=HEfHFsfGXjs).

**The question I had was, are these two problems counting to π in the same way?**

The answer is they are not, but the two are very similar. Let’s see how similar.

[**Are They Twins?** (YouTube Short, 2:13)](https://www.youtube.com/shorts/ropjx5xZCLo) · [**Start the Exhibit**](https://henkielp.github.io/pi-by-counting/#exhibit) · [All ten instruments](https://henkielp.github.io/pi-by-counting/)

The Short and the Exhibit show how much alike the two problems are. In [*Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/#correspondence) I explain why.

You can start with either problem. If you want to follow my line of reasoning, start with the Mandelbrot set. To run the experiments offline, download [index.html](./index.html) and open it in your browser.

## Pi from the Mandelbrot set

Let’s use 0.2501. The first few calculations are

$$
\begin{aligned}
z_0 &= 0, \\
z_1 &= 0^2 + 0.2501 = 0.2501, \\
z_2 &= 0.2501^2 + 0.2501 = 0.31265001.
\end{aligned}
$$

How many times do I have to square the previous number and add 0.2501 before I get a number greater than 2?

**312 times.**

Incidentally, take a look at [Dave Boll’s second table, April 24, 1991](https://groups.google.com/g/sci.math/c/jHYDf-Tm0-8?hl=en). Find the 0.0001 he added to 0.25. There’s the 312.

Where’s the π? Subtract 0.25 from 0.2501 and take the square root. You get 0.01. Multiply the count by 0.01 and you get 3.12.

Now watch the numbers as they go by. It doesn’t take very long to get close to 0.5. It takes a good many iterations to get past it. This is where most of the counting takes place.

## Pi from a billiard point of view

I wanted to find a quantity in the billiard ball problem that had similar attributes to the iteration function from the Mandelbrot set. Specifically, something that had a lot of the counting happening at a particular point.

One choice was the collision times for the small ball.

[Listen to the collisions](https://www.youtube.com/watch?v=jsYwFizhncE&t=48s). Almost all of them occur in a short burst of time. When does that happen?

Let’s put the small ball one meter from the wall and have the big ball approach it at one meter per second. The small ball is initially at rest. Treat the balls as point masses and neglect friction. Start the clock at the first collision. If the small ball weren’t there, how long would it take the big ball to get from that point to the wall?

One second.

Now make the big ball 10,000 times as massive as the small one. We get **314 collisions**, counting both the ball hitting the wall and the two balls hitting each other. Multiply 314 by 0.01 and you get 3.14.

But what interested me was when those 314 collisions occurred. Most of them were very close to one second.

In the Exhibit I use blocks. The calculation is the same.

## How the collision times match up with the Mandelbrot iterations

Where did I get the 10,000? The amount I added to 0.25 was 0.0001. I used that same number for the ratio of the small mass to the large mass.

$$
\varepsilon = 0.2501 - 0.25 = \frac{m}{M} = \frac{1}{10{,}000}.
$$

How many of the 314 collisions occur between 0.9 and 1.1 seconds? How many of the 312 calculations give me a number between 0.4 and 0.6? Include both endpoints.

**295 in each case.**

Let’s go about halfway through the count. When does the 157th collision occur? What number do I get the 157th time I do the calculation?

| What I compared | Value |
| :--- | ---: |
| Time of collision 157, in seconds | 0.99999151 |
| Value of iteration 157 | 0.50062945 |
| Difference between the two numbers | **0.49936206** |

Is it just at 157 that the difference is so close to one half?

Open [**The Bridge**](https://henkielp.github.io/pi-by-counting/#bridge). Choose $\varepsilon = 0.0001$, leave the bound at 2, select **By count** and press **Midpoint**. Now move the slider in either direction. See how far you can go before the difference departs appreciably from one half.

<details>
<summary>Where does the one half come from?</summary>

In February 2019 I worked out an expression for the time of collision $n$. Let $L$ be the initial distance of the small ball from the wall and $V$ the initial speed of the big ball. With the first collision at time zero,

$$
t_n=\frac{L}{V}\left[1-\sqrt{\varepsilon}\cot(n\alpha)\right],
\qquad \alpha=\arctan\sqrt{\varepsilon}.
$$

Measure time in units of $L/V$. In our example this is one second. For small $\varepsilon$, look at the two approximations in the middle of the run.

$$
\begin{aligned}
\frac{t_n}{L/V} &\approx 1-\sqrt{\varepsilon}\cot(n\sqrt{\varepsilon}), \\
z_n &\approx \frac12-\sqrt{\varepsilon}\cot(n\sqrt{\varepsilon}).
\end{aligned}
$$

Subtract the second expression from the first. The cotangent terms cancel. What’s left is one half.

The two approximations differ by exactly one half. The collision times and the iterated values only come close to doing so. You can see where the approximation breaks down at the beginning and end of the run.

I have since learned that [David Petry](https://groups.google.com/g/sci.math/c/Y_1R1DMUddo?hl=en) used a tangent function in 1992 to explain the appearance of π in the Mandelbrot problem. In [equation (70) of their 2017 preprint](https://arxiv.org/pdf/1712.06698v1#page=21), Aretxabaleta and colleagues used a tangent function to approximate the collision times near the middle of the run.

Why am I writing cotangents? In my notebooks I wrote the two approximations using tangents. You can go from one form to the other using $\tan(x-\pi/2)=-\cot x$.

What interested me was what would happen if I subtracted one set of numbers from the other.

</details>

## Why 312 and 314?

I chose to stop counting when the result first exceeded 2. What would happen if I continued the calculation?

| Iteration | Value, rounded |
| ---: | ---: |
| 311 | 1.460134 |
| 312 | 2.382092 |
| 313 | 5.924462 |
| 314 | 35.349350 |

If I stop when the number first exceeds 6, I get 314. In 2019 I stopped when I got a number greater than or equal to 6. Here I went from 5.924462 to 35.349350, so either way I get 314.

Does 6 always work? Change 0.2501 to 0.2501001. Now $\varepsilon=0.0001001$. Use that for the mass ratio. I still get 314 clacks, but now it takes 313 iterations to pass 6.

Go back to $\varepsilon = 0.0001$ in [The Counting Parabola](https://henkielp.github.io/pi-by-counting/#cusp) and change the bound from 2 to 6. The numbers you calculated up to step 312 haven’t changed.

So what do the two counts have in common? Choose any fixed stopping value greater than ½. As $\varepsilon$ approaches zero from above, the number of iterations multiplied by $\sqrt{\varepsilon}$ approaches π. The same is true of the number of collisions multiplied by $\sqrt{\varepsilon}$.

## What curve do I get for the billiard?

Give me the time of one collision. When will the next one occur?

I measure time in units of $L/V$, one second in this example. I subtract ½ from each collision time and plot each result against the one before it. There’s the blue hyperbola in [**The Billiard Cobweb**](https://henkielp.github.io/pi-by-counting/#billiard-cobweb).

Plot each number I get on my calculator against the one before it. There’s the crimson parabola.

Choose $\varepsilon = 0.0001$. Start both staircases at zero. How many steps do I get?

**312 in each case.**

What happened to the 314 clacks? I shifted the start of the billiard slightly so that the second collision lands at zero on the graph. The first step takes me to collision 3. The last one takes me to collision 314.

Of those 312 billiard steps, 295 land in the gold band between 0.4 and 0.6. Put any one of those 295 numbers into both rules. How far apart are the answers? Less than 0.0011.

Now choose $\varepsilon = 0.01$. Do the two staircases still take the same number of steps?

## Why do I think of them as twins?

In [Figure 1 of *Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#shift) I pair up the events by number, just as I did with collision 157 and iteration 157. Now let’s ask a different question. If I start the two machines at the same point, where does each one take me in one step?

In [Figure 2](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#one-step), I subtract 1 from the time measured in units of $L/V$ and ½ from the number on my calculator. Call the result in each case $u$. This time I start both rules at the same value of $u$.

Choose $u=0$. Where’s the blue dot? Right in the middle of the crimson ring. Now try $-0.4$ and then $0.4$. Watch how far each ray turns.

The billiard turns the ray through the same angle every time. The calculator doesn’t. Look at the hyperbola and the parabola. Where are they hardest to tell apart? Right where most of the counting takes place.

How far does the ray turn in a long run? Almost half a circle. There’s the π.

[Read the paper on its own](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html) · [PDF](./papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.pdf) · [HTML file](./papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html)

If you’re interested in the calculator problem by itself, I worked it out in [*Estimating π by Counting Iterations Near the Cusp of the Mandelbrot Set*](./papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf). In Appendix B I follow the angle one step at a time. I’ve included the [source files and calculations](./papers/mandelbrot-cusp/source/).

## My Mathematica notebooks

I worked on the first five notebooks in 2019. I went back to the billiard ball problem in 2023 and 2024.

You don’t need Mathematica to read the notebooks. I’ve included a PDF and an introduction to each one.

| What did I want to know? | Which notebook? |
| :--- | :--- |
| Why did I keep going after I got past 2? | [*π in the Mandelbrot Set*](./notebooks/pi-in-the-mandelbrot-set/) |
| How do I get the time of the 157th collision without working out the first 156? | [*Collision Times*](./notebooks/collision-times/) |
| If I subtract the two sets of numbers, how close do I get to ½? | [*Compare Collision Times with Mandelbrot Iterations*](./notebooks/compare-collision-times/) |
| What do the digits of π I haven’t counted yet have to do with the time of the last collision? | [*Last Collision Time*](./notebooks/last-collision-time/) |
| My two answers agree to 16 significant figures. Are they equal? | [*How Good Is My Approximation?*](./notebooks/compare-approx-to-exact-last-collision-time/) |
| What are the two balls doing between collisions? | [*A Two-Ball Billiard*](./notebooks/a-two-ball-billiard-2024/) |

## A historical note

**February 11, 2019.** I plotted a tangent approximation to the collision times in [*Collision Times.nb*](./notebooks/collision-times/) and one to the iterated values in [*Pi IN THE MANDELBROT SET.nb*](./notebooks/pi-in-the-mandelbrot-set/). I used different values of $\varepsilon$ in the two notebooks. What happens if I write the two approximations with the same $\varepsilon$? The tangent terms cancel when I subtract. That’s where the one half comes from.

**February 12, 2019.** In my Mathematica notebook [*Compare Collision Times with Mandelbrot Iterations.nb*](./notebooks/compare-collision-times/), I plotted the two sets of numbers and subtracted them. In that difference plot I paired the first collision, at time zero, with the starting value zero. So at row 157 I was subtracting iteration 156. With $\varepsilon=0.0001$, that gives 0.49946234. In *The Bridge* I compare collision 157 with iteration 157. That gives 0.49936206. The difference between the two answers is one step on the calculator.

**February 24 and March 1, 2019.** I had another question. [When does the last collision occur?](./notebooks/last-collision-time/) As I recall, I worked out an estimate involving the remaining digits of π and then looked for an example that would show the effect.

Go to [The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack) and try $N=31$. That makes the big ball $100^{31}=10^{62}$ times as massive as the small one. Again, $L/V$ is one second.

Here are the two answers I got in [my March 1 notebook](./notebooks/compare-approx-to-exact-last-collision-time/).

```text
35.67169341298004 seconds
35.67169341298004 seconds
```

I got one of them by putting the number of collisions into my formula for the time of the $n$th collision. I estimated the other one from the digits of π I hadn’t counted yet.

**Which one is the approximation?**

We repeated the calculation at higher precision in December 2026. I had to go to the [28th decimal place](./notebooks/compare-approx-to-exact-last-collision-time/#are-the-two-numbers-equal) to see a difference.

**March 12, 2019.** What if I added up the time intervals between successive collisions given by Aretxabaleta and colleagues in their [2017 preprint](https://arxiv.org/abs/1712.06698v1)? I tried it for a mass ratio of 1 to 100. All 30 nonzero collision times agree with the ones I calculated from my own equation to 12 decimal places.

**March 18, 2019.** I took [thirteen photographs of my handwritten notes](./photos/2019-03/).

Take a look at the [first photograph](./photos/2019-03/1074.JPG). See the page I almost covered up? That’s [page 21 of the 2017 preprint](https://arxiv.org/pdf/1712.06698v1#page=21).

On the sheet in front is my approximation. On page 21, in my handwriting, is my exact expression. You can see both in the same photograph.

I used [1079.JPG](./photos/2019-03/1079.JPG) and [1080.JPG](./photos/2019-03/1080.JPG) in [*The Unfolding*](https://henkielp.github.io/pi-by-counting/#unfolding/photos).

**December 8, 2019.** I was already planning to make a video. I wrote the following in my video script, `_Pi by counting.docx`.

> The question I had, are these two problems counting to pi in the same way? The answer is they are not, but are similar. This is the topic to be explained in this video.

Here’s how I planned to start.

> Start with the estimate for pi from the Mandelbrot set. Watch both Numberphile videos.

**October 18, 2023.** I [went back over my calculation](https://henkielp.github.io/pi-by-counting/#last-clack/notes) of the time of the last collision and its connection with the digits of π that follow the ones obtained by counting.

**October 24, 2023.** Look at the [graph of the speed of the little ball](./notebooks/a-two-ball-billiard-2024/#what-would-the-speed-versus-time-graph-look-like) in `Out[386]`. What did I put immediately below it?

A link to the Cauchy distribution.

**November 27, 2024.** Remember the 295 collisions between 0.9 and 1.1 seconds? Look at the interval I chose for the [close-up in `Out[183]`](./notebooks/a-two-ball-billiard-2024/#how-many-collisions-occur-in-two-tenths-of-a-second). I marked the times of the collisions in red.

I don’t find the number 295 written in that notebook. We counted the red marks in the saved data in December 2026.

**July 2026.** What curve would I have to use in place of the parabola if I wanted the calculator to turn the ray through the same angle as the billiard at each step? Claude and I worked it out. Take a look at the hyperbola in [The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb). It’s the rule for going from one collision time to the next.

**December 23, 2026.** I posted [*Are They Twins? Two Ways to Estimate π*](https://www.youtube.com/shorts/ropjx5xZCLo) on YouTube.

I wrote the six Mathematica notebooks and took the photographs of my notes. The 2019 calculations and observations are mine. Claude, ChatGPT and I compared the two rules and worked out the explanation of the shared bottleneck in [Section 6 of *Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#why). Claude and ChatGPT also helped with the writing, numerical checks, graphs and programming.

I’ve written more about how I came to compare the two problems in [HISTORY.md](./HISTORY.md).

## References

- Dave Boll, [*Pi & the mandelbrot set, also DiffEQ question*](https://groups.google.com/g/sci.math/c/jHYDf-Tm0-8?hl=en), April 24, 1991. His second table gives the counts for real numbers just to the right of 0.25.
- David Petry, [reply to Dave Boll’s *Pi and the mandelbrot set (again)*](https://groups.google.com/g/sci.math/c/Y_1R1DMUddo?hl=en), February 28, 1992. Look for his explanation of what happens near 0.5.
- Aaron Klebanoff, [*π in the Mandelbrot Set*](https://www.doc.ic.ac.uk/~jb/teaching/jmc/pi-in-mandelbrot.pdf) (2001). Klebanoff describes Dave Boll’s 1991 observations, discusses earlier work and proves the limiting result for the real numbers used here.
- Gregory Galperin, [a two-page article in Russian](https://www.mathnet.ru/eng/mp83) (2001) and [*Playing Pool with π (The Number π from a Billiard Point of View)*](https://doi.org/10.1070/RD2003v008n04ABEH000252) (2003).
- Dr. Holly Krieger and Brady Haran, Numberphile, [*Pi and the Mandelbrot Set*](https://www.youtube.com/watch?v=d0vY0CKYhPY) and [*Pi and Mandelbrot (extra footage)*](https://www.youtube.com/watch?v=r8Ksuc7T-VQ).
- Grant Sanderson, 3Blue1Brown, [*The most unexpected answer to a counting puzzle*](https://www.youtube.com/watch?v=HEfHFsfGXjs), [*Why do colliding blocks compute pi?*](https://www.youtube.com/watch?v=jsYwFizhncE) and [*How colliding blocks act like a beam of light...to compute pi.*](https://www.youtube.com/watch?v=brU5yLm9DZM).
- X. M. Aretxabaleta and colleagues. I used the general base $b$ notation from their [2017 preprint](https://arxiv.org/abs/1712.06698v1). Their [equation (70)](https://arxiv.org/pdf/1712.06698v1#page=21) gives the tangent approximation. I independently derived the collision clock in February 2019. I didn’t publish it. They give the same expression in [equation (33) of their February 8, 2020 preprint](https://arxiv.org/pdf/1712.06698v2#page=13) and in equation (33) of [*The Dynamics of Digits*](https://www.mdpi.com/2227-7390/8/4/509). Equation (37) gives the time from the first collision to the last.

For the complete list of sources, including my Mathematica notebooks, handwritten notes and video script, see [REFERENCES.md](./REFERENCES.md).

## Using Pi by Counting

Suppose you’re teaching a class on elastic collisions. Can you use *The Clacking Machine*? Can you put a recording of it in a video you make for your students? What if you earn money from the video?

Yes to all three.

The [MIT License](./LICENSE) covers the code that runs the Exhibit, the ten instruments and the interactive figures in *Two Machines, One Number*. The same license covers the two Python programs, `calculations.py` and `figures.py`, in the [source for my Mandelbrot paper](./papers/mandelbrot-cusp/source/). If you distribute copies of the code or a substantial portion of it, include the copyright and permission notices.

I’ve made my explanations, graphs, illustrations, companion paper, historical account and the photographs of my notes available under [Creative Commons Attribution 4.0 International](./LICENSE-CC-BY.md). This includes the text and figures in both the HTML and PDF editions of *Two Machines, One Number*. You can use them as they are or change them to suit your purposes. When you share them, give credit, link to the license and say what you changed, if anything.

My paper [*Estimating π by Counting Iterations Near the Cusp of the Mandelbrot Set*](./papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf) (Version 9.1), its LaTeX manuscript, the five figures and the accompanying explanations are also covered by CC BY 4.0. You are free to use the numerical results. The same license applies to any rights I hold in the selection or arrangement of the data in the two CSV files.

Both licenses also apply to [Version 1.0](https://github.com/henkielp/pi-by-counting/releases/tag/v1.0), [Version 1.1](https://github.com/henkielp/pi-by-counting/releases/tag/v1.1), [Version 1.2](https://github.com/henkielp/pi-by-counting/releases/tag/v1.2) and [Version 1.3](https://github.com/henkielp/pi-by-counting/releases/tag/v1.3). I can only give permission for material I have the right to license. The papers, videos and other work by people I’ve cited remain subject to their own terms.

### Suggested credit

> [*Pi by Counting*](https://henkielp.github.io/pi-by-counting/), Version 1.4. Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI). Educational materials © 2026 Paul Henkiel, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

If you changed one of the graphs, for example, add a sentence saying what you did.

If you use one of the papers, here’s how you can give credit.

> Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI). [*Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html). July 14, 2026. Revised December 25, 2026. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

> Paul S. Henkiel, [*Estimating π by Counting Iterations Near the Cusp of the Mandelbrot Set*](./papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf). April 3, 2025. Revised December 23, 2026 (Version 9.1). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
