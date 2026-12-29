# Pi by Counting

*References and original records*

**Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI)**

I learned about the Mandelbrot problem first. When I saw the colliding blocks, I wanted to know whether the two problems were counting to π in the same way. If you’d like to follow my line of reasoning, start with the two Numberphile videos.

If you’re looking for my Short or either of my papers, see [Pi by Counting, Version 1.4](#pi-by-counting-version-14).

## The five videos

### Pi from the Mandelbrot set

1. **Dr. Holly Krieger and Brady Haran.** [*Pi and the Mandelbrot Set*](https://www.youtube.com/watch?v=d0vY0CKYhPY). Numberphile, October 1, 2015. In Haran’s interview, Krieger shows how to estimate π by counting iterations.
2. **Dr. Holly Krieger and Brady Haran.** [*Pi and Mandelbrot (extra footage)*](https://www.youtube.com/watch?v=r8Ksuc7T-VQ). Numberphile2, October 1, 2015. More from the same [Numberphile interview](https://www.numberphile.com/videos/pi-and-the-mandelbrot-set).

### Pi from a billiard point of view

3. **Grant Sanderson.** [*The most unexpected answer to a counting puzzle*](https://www.youtube.com/watch?v=HEfHFsfGXjs). 3Blue1Brown, January 13, 2019. How many times do the blocks hit one another or the wall?
4. **Grant Sanderson.** [*Why do colliding blocks compute pi?*](https://www.youtube.com/watch?v=jsYwFizhncE). 3Blue1Brown, January 20, 2019. Sanderson follows the velocities of the two blocks. [Listen to the collisions starting at 0:48](https://www.youtube.com/watch?v=jsYwFizhncE&t=48s). When do most of them occur?
5. **Grant Sanderson.** [*How colliding blocks act like a beam of light...to compute pi.*](https://www.youtube.com/watch?v=brU5yLm9DZM) 3Blue1Brown, February 3, 2019. Unfold the reflected path and you get a straight line. Once you have a distance and a speed, you can ask how long it takes to get from one collision to the next.

## The Mandelbrot set and the bottleneck

**Aaron Klebanoff (2001).** [*π in the Mandelbrot Set*](https://www.doc.ic.ac.uk/~jb/teaching/jmc/pi-in-mandelbrot.pdf). *Fractals* 9(4), 393 to 402. [DOI](https://doi.org/10.1142/S0218348X01000828).

I used the real numbers just to the right of ¼, $c=1/4+\varepsilon$. Klebanoff proves the limiting result for the discrete count with escape bound 2. His Remark 1 considers other stopping values in the continuous approximation. *The Counting Parabola* gives the argument for changing the bound in the discrete calculation.

Klebanoff shows both of Dave Boll’s approaches to the Mandelbrot set in Figure 2. In Figure 3 on page 394, look at how many of the iterates are in the vicinity of ½. His first two references are Boll’s 1992 post and his account *Pi and the Mandelbrot Set*. I’ve linked Boll’s 1991 post in [What I found out later](#what-i-found-out-later).

**OEIS Foundation Inc.** [Sequence A299415](https://oeis.org/A299415), *The On-Line Encyclopedia of Integer Sequences*. You’ll find all five escape counts from Table 1 of [my paper on the Mandelbrot cusp](./papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf) here.

**Earlier work on the real axis.** On page 394, Klebanoff credits Gerald Edgar with pointing out that the real-axis result was known at least as early as 1980. Klebanoff cites the following two works in that connection.

- Y. Pomeau and P. Manneville (1980). [*Intermittent Transition to Turbulence in Dissipative Dynamical Systems*](https://doi.org/10.1007/BF01197757). *Communications in Mathematical Physics* 74, 189 to 197.
- J. Guckenheimer and P. Holmes (1983). [*Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*](https://doi.org/10.1007/978-1-4612-1140-2). Applied Mathematical Sciences, volume 42. Springer. See Section 6.8.

**Heinz-Otto Peitgen, Hartmut Jürgens and Dietmar Saupe (2004).** *Chaos and Fractals*, 2nd edition. Springer. [Chapter 14, *The Mandelbrot Set: Ordering the Julia Sets*](https://link.springer.com/chapter/10.1007/0-387-21823-8_15), Section 14.2, pages 801 to 804.

Take a look at Figure 14.14. There’s the staircase. The authors use a continuous approximation to explain why the number of iterations multiplied by $\sqrt{\varepsilon}$ approaches π.

**Steven H. Strogatz.** [*Nonlinear Dynamics and Chaos*](https://books.google.com/books?id=1kpnDwAAQBAJ), 2nd edition. CRC Press, 2018. Section 4.3, page 102, equation (4).

How long does it take to get through a bottleneck? Replace Strogatz’s $r$ by $\varepsilon$ and his estimate for the time is $\pi/\sqrt{\varepsilon}$. In [The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb) I count steps. What happens to the size of a step as the curve gets close to the diagonal?

**Christian Kuehn (2009).** [*Scaling of Saddle-Node Bifurcations: Degeneracies and Rapid Quantitative Changes*](https://arxiv.org/abs/0807.1546). *Journal of Physics A: Mathematical and Theoretical* 42(4), 045101. [DOI](https://doi.org/10.1088/1751-8113/42/4/045101).

Why does the calculator spend so many steps near ½? Kuehn discusses the inverse square-root dependence of passage time through a saddle-node bottleneck. This is the background for *The Mandelbrot Staircase* and *The Counting Parabola*.

**Thies Brockmoeller, Oscar Scherz and Nedim Srkalovic (2025).** [*Pi in the Mandelbrot set everywhere*](https://arxiv.org/abs/2505.07138). Preprint, arXiv:2505.07138. The authors discuss ¼, $-3/4$ and $-5/4$. How you approach the point matters. In [Theorem 1](https://arxiv.org/pdf/2505.07138#page=2) they approach along a parameter ray that lands at the point. At ¼ you multiply the count by the square root of the distance. At $-3/4$ and $-5/4$ you use the distance itself. Their general formula also includes a scale factor that depends on the point.

**Paul Siewert (2023).** *Parabolic bifurcations in holomorphic dynamics*. Bachelor’s thesis, University of Göttingen. Brockmoeller, Scherz and Srkalovic credit Siewert with a sharper result and a geometric explanation at ¼. The thesis citation comes from reference [Si] in [their paper](https://arxiv.org/pdf/2505.07138#page=19).

## The billiard and the collision clock

**Gregory Galperin (2001).** [*Биллиардная динамическая система для числа π*](https://www.mathnet.ru/eng/mp83) (A billiard dynamical system for the number π). *Matematicheskoe Prosveshchenie*, series 3, issue 5, pages 137 to 138. In Russian.

**Gregory Galperin (2003).** [*Playing Pool with π (The Number π from a Billiard Point of View)*](https://doi.org/10.1070/RD2003v008n04ABEH000252). *Regular and Chaotic Dynamics* 8(4), 375 to 394. [Journal entry](https://rcd.ics.org.ru/RD2003v008n04ABEH000252/).

Galperin gives the billiard counting method. He also discusses the qualification involving long strings of nines when the digit claim is extended to arbitrary powers of 100.

### Which version did I use in 2019?

**X. M. Aretxabaleta, M. Gonchenko, N. L. Harshman, S. G. Jackson, M. Olshanii and G. E. Astrakharchik (2017).** [*Two-ball billiard predicts digits of the number PI in non-integer numerical bases*](https://arxiv.org/abs/1712.06698v1). First preprint, December 18, 2017, arXiv:1712.06698v1.

This is the version I used in March 2019. I took the notation for an arbitrary numerical base $b$, with $M/m=b^{2N}$, from this paper. [Equation (14)](https://arxiv.org/pdf/1712.06698v1#page=8) gives the time of collision $n$ as a sum of intervals. On [page 21](https://arxiv.org/pdf/1712.06698v1#page=21) the authors give those intervals in equations (66) and (67) and discuss the sum.

Look a little farther down the same page. In **equation (70)** they treat the collision number as a continuous variable and use a tangent function to approximate the time near the middle of the run. Figure 13 compares their approximation with the calculated collision times.

**X. M. Aretxabaleta and colleagues (2020).** [*The dynamics of digits: Calculating pi with Galperin’s billiards*](https://arxiv.org/abs/1712.06698v2). Second preprint, February 8, 2020, arXiv:1712.06698v2.

Now look at [equation (33) on page 13](https://arxiv.org/pdf/1712.06698v2#page=13). Given the collision number, you can calculate the time of that collision directly. Their angle $\beta$ is the angle I call $\alpha$. Both have tangent $\sqrt{m/M}$.

**X. M. Aretxabaleta, M. Gonchenko, N. L. Harshman, S. G. Jackson, M. Olshanii and G. E. Astrakharchik (2020).** [*The Dynamics of Digits: Calculating Pi with Galperin’s Billiards*](https://www.mdpi.com/2227-7390/8/4/509). *Mathematics* 8(4), 509. [DOI](https://doi.org/10.3390/math8040509).

I independently derived the collision clock in February 2019. I didn’t publish it. On March 12, 2019, I checked my answer by adding up the time intervals in the first preprint. Aretxabaleta and colleagues published the same expression for the collision clock in equation (33) of the journal article.

| What would you like to look up? | Where to find it in the journal article |
| :--- | :--- |
| How the two velocities change with each collision | Figure 3 and equations (38) through (41) |
| The quantity that stays constant in the unfolded billiard | Equations (21) through (24), the square of the angular momentum |
| The time of the *n*th collision, starting the clock at the first | Equation (33) |
| The time from the first collision to the last | Equation (37) |
| Why the heavy block’s positions lie on two hyperbolas | Section 3.2, equation (42) for wall hits and (43) for contacts between the blocks |
| The systematic error in estimating π from the count | Equation (55) |

Which hyperbola? Equations (42) and (43) give the position of the heavy ball as a function of time. In [Figure 2 of *Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#one-step) I plot the time of one collision against the time of the preceding collision, after measuring both times in units of $L/V$ and subtracting 1 from each.

## What I found out later

I learned about the Mandelbrot problem from Holly Krieger and Brady Haran. In putting these references together, we went back to the discussions on `sci.math`.

**Dave Boll, April 24, 1991.** [*Pi & the mandelbrot set, also DiffEQ question*](https://groups.google.com/g/sci.math/c/jHYDf-Tm0-8?hl=en). Boll gives two tables. In the first he approaches $-3/4$ vertically. In the second he adds a small positive number to ¼. He calls it $dx$. I call it $\varepsilon$.

Look in his second table. How many iterations did he get for 0.0001?

**312.** Try 0.0001 in [The Counting Parabola](https://henkielp.github.io/pi-by-counting/#cusp) and leave the stopping value at 2.

**Dave Boll, February 26, 1992.** [*Pi and the mandelbrot set (again)*](https://groups.google.com/g/sci.math/c/Y_1R1DMUddo?hl=en). Boll posted the counts again. Take a look at the replies.

**David Petry, February 28, 1992.** In his reply about the point ¼, Petry subtracted ½ from the iterated value. Using my notation, let $y_n=z_n-1/2$. Then

$$
y_{n+1}-y_n=y_n^2+\varepsilon.
$$

For small $\varepsilon$ the steps in $z$ are small near ½. Petry replaced the difference by a derivative and solved the resulting differential equation.

$$
\frac{dy}{dn}=y^2+\varepsilon,\qquad
y(n)=\sqrt{\varepsilon}\tan\left(n\sqrt{\varepsilon}+C\right).
$$

Where does π come in? The argument of the tangent changes by π between two consecutive poles. That was Petry’s way of explaining the count. Klebanoff later proved the limiting result for the discrete iteration.

**Gerald Edgar.** [*Pi and the Mandelbrot set*](https://people.math.osu.edu/edgar.2/piand.html). Edgar links the original discussions. In his March 27, 1992 post he quotes Petry’s explanation and then gives his own argument.

### Had anyone mentioned both problems together?

Yes. On January 4, 2010, **Theo Johnson-Freyd** described the billiard count in [his answer](https://mathoverflow.net/a/10658) to [*Magic trick based on deep mathematics*](https://mathoverflow.net/questions/9754/magic-trick-based-on-deep-mathematics) on MathOverflow. In a comment on that answer, **Michael Lugo** described Boll’s count for $c=-3/4+i\varepsilon$.

### What did I compare?

I was using $c=1/4+\varepsilon$. Most of the counting on my calculator was taking place near ½. What could I look at in the billiard problem that would behave that way?

I chose the time of each collision.

Petry had used a tangent function for the Mandelbrot problem. Aretxabaleta and colleagues had used one for the billiard. On February 11, 2019, I plotted my two approximations in separate notebooks using different values of $\varepsilon$. Write both approximations with the same $\varepsilon$ and measure time in units of $L/V$. The tangent terms are the same. Subtract one approximation from the other and you get ½.

How close would I come to ½ if I used the actual collision times and the numbers on my calculator? On February 12 I plotted the difference. In that plot I paired the first collision with the zero I started with. In [The Bridge](https://henkielp.github.io/pi-by-counting/#bridge) and [Figure 1 of *Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#shift), I pair collision 1 with iteration 1. For small $\varepsilon$ the difference comes close to ½ over much of the run with either pairing.

I can date my comparison from my notebooks. I don’t know who else may have made it before me.

## My notebooks, photographs and video script

These are my working records. The dates refer to the work described in each entry. A notebook can contain calculations made on several different days. I’ve listed my notebooks and video script by their original filenames.

I’ve included [six of my Mathematica notebooks](./notebooks/). Follow any of the six links in the table and you’ll find my introduction, the notebook and a PDF. I’ve kept `Cobweb.nb`, my March 12 comparison notebook and the video script in my own files.

### Mathematica notebooks

| When | Notebook | What to look for |
| :--- | :--- | :--- |
| October 2017 and January 2019 | `Cobweb.nb` | The logistic map and the construction of a cobweb diagram. I adapted this demonstration in January 2019. *The Mandelbrot Staircase* also credits my demonstration *Iterating a function graphically*. |
| January and February 2019 | [`Pi IN THE MANDELBROT SET.nb`](./notebooks/pi-in-the-mandelbrot-set/) | Eleven counts at bound 6. I tried starting at ½ in January. On February 11 I plotted the tangent approximation for a start at zero. |
| January 26 and February 11, 2019 | [`Collision Times.nb`](./notebooks/collision-times/) | See `In[76]` for my attempt to fit a tangent function and `In[85]` for the plot of my approximation. On February 11 I plotted the collision times and the approximation together. See `Out[114]` and `Out[115]`. |
| February 3 and 24, 2019 | [`Last collision time.nb`](./notebooks/last-collision-time/) | The function `collisionTimeLast`, the case $N=31$ and my large-$N$ estimate involving the remaining fraction of π. See Out[196]. |
| February 12 and 24, 2019 | [`Compare Collision Times with Mandelbrot Iterations.nb`](./notebooks/compare-collision-times/) | I stopped at the first value greater than or equal to 6. In my difference plot, `Out[23]`, row 157 uses iteration 156. *The Bridge* uses iteration 157. The last entry for the plot is February 24. |
| March 1, 2019 | [`Compare approx to exact  last collision time.nb`](./notebooks/compare-approx-to-exact-last-collision-time/) | My statement about the next digit of π. Out[50] gives the remaining fraction for $N=31$. |
| March 12, 2019 | `Compare my collision times with Two-ball non-integer paper.nb` | I used `Riffle` and `Accumulate` to put the intervals from the 2017 preprint in order and add them up. For a mass ratio of 1 to 100, all 30 nonzero collision times agree with mine to 12 decimal places. |
| October 2023 and November 2024 | [`A two ball billiard 2024.nb`](./notebooks/a-two-ball-billiard-2024/) | Look at the velocity graph in `Out[360]`, the speed graph in `Out[386]` and the link just below it. In `Out[183]` I marked the collision times between 0.9 and 1.1 seconds in red. |

### What do the remaining digits have to do with the last collision?

Look at Out[196] in `Last collision time.nb`, February 24, 2019. I wrote “For N >>1” beside the result.

Make the big ball $100^N$ times as massive as the small ball. In the examples in [The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack), the count gives the first $N+1$ digits of π, counting the 3. Take the digits that are left and put a decimal point in front of them. Call that number $f$. For large $N$ my estimate is

$$
f=10^N\pi-\lfloor 10^N\pi\rfloor,\qquad
\frac{t_{\mathrm{last}}}{L/V}\approx 1+\frac{1}{f}.
$$

I remember working out the estimate first and then looking for an example. Try $N=31$. The next digit is zero. How long do I have to wait for the last collision?

The remaining fraction is $f=0.0288419716\ldots$. If $L/V$ is one second, the estimate gives **35.67 seconds** from the first collision to the last. The whole fraction enters the calculation. The estimate assumes the count is $\lfloor 10^N\pi\rfloor$. If $N$ is small or $f$ is extremely close to zero, I go back to the collision clock.

### Original documents

- **March 18, 2019.** [Thirteen photographs of my handwritten notes](./photos/2019-03/), taken with my iPhone 4S. In [`1074.JPG`](./photos/2019-03/1074.JPG) look at [page 21 of the 2017 preprint](https://arxiv.org/pdf/1712.06698v1#page=21) in the background. You can see my exact expression there and my approximation on the sheet in front. I used [`1079.JPG`](./photos/2019-03/1079.JPG) and [`1080.JPG`](./photos/2019-03/1080.JPG) in [*The Unfolding*](https://henkielp.github.io/pi-by-counting/#unfolding/photos). March 18 is the date I took the photographs.
- **December 8, 2019.** `_Pi by counting.docx`, my draft for a video. This is where I wrote, “The question I had, are these two problems counting to pi in the same way?”
- **October 18, 2023.** Handwritten revision of the calculation. Page 3 returns to the six crossings in *The Unfolding*. [Pages 6, 8 and 9 in *The Last Clack*](https://henkielp.github.io/pi-by-counting/#last-clack/notes) follow the calculation from the collision clock to the estimate involving the remaining digits of π.

### What can I date from the notebook?

When did I notice the resemblance to a Cauchy distribution? Our project notes gave November 27, 2024. What did I plot that day?

Look at `Out[183]`. That’s the close-up of the positions of the two balls between 0.9 and 1.1 seconds.

Now look at the [dates Mathematica recorded](./notebooks/a-two-ball-billiard-2024/#a-historical-note) for the speed graph, `Out[386]`, and the link to the Cauchy distribution, `Out[399]`. Both are **October 24, 2023**. The last entries are about 26 minutes apart.

I can date the graph and the link. I can’t tell you from those dates when the resemblance first occurred to me. I don’t find a derivation of the Cauchy density in that notebook.

### Dates I still want to check

- **November 2023.** As I recall, this is when I investigated the interval of stopping values for which the two counts agree.
- **July 2026.** According to our project notes, this is when we worked out the shape of the smooth curve and checked it against the speeds at the wall.

## Pi by Counting, Version 1.4

**Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI).** [*Pi by Counting*](https://henkielp.github.io/pi-by-counting/), Version 1.4. The [Exhibit, *The Story of the Twins*](https://henkielp.github.io/pi-by-counting/#exhibit), the ten instruments and the revised companion paper are in [one HTML file](./index.html).

### The Short

**Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI).** [*Are They Twins? Two Ways to Estimate π*](https://www.youtube.com/shorts/ropjx5xZCLo). YouTube, December 23, 2026. Running time 2:13.

In the Short I count 314 clacks. I stop the calculator at the first number greater than 2 and get 312 steps. What happens to the 295 steps in the band if I keep going until I pass 6? See [Section 4 of *Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#crowding).

### The two papers

**Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI).** [*Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/#correspondence). July 14, 2026. Revised December 25, 2026.

[Read the standalone paper](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html) · [PDF](./papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.pdf) · [HTML file](./papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html)

In Figure 1 I compare events with the same number. In Figure 2 I start both rules at the same distance from their centers, on the same side. What difference does that make? See [Section 6, *Why the Machines Are Twins*](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#why). Section 7 relates the remaining digits of π to the last clack. Section 8 gives the dates of my calculations and reproduces five pages of my notes.

**Paul S. Henkiel.** [*Estimating π by Counting Iterations Near the Cusp of the Mandelbrot Set*](./papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf). April 3, 2025. Revised December 23, 2026 (Version 9.1).

In [Appendix A, equation (4)](https://henkielp.github.io/pi-by-counting/papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf#page=9), I use a continuous approximation that starts at zero. In [Appendix B](https://henkielp.github.io/pi-by-counting/papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf#page=10), I follow the change in angle from one iteration to the next to prove the limit for the discrete count. I’ve included the [LaTeX manuscript, five figures, data and Python programs](./papers/mandelbrot-cusp/source/).

### Who did what?

I wrote the six Mathematica notebooks, made the calculations and took the photographs of my notes. In July 2026 I asked what curve would give the calculator the same angular step as the billiard. Claude and I worked out the equation of the hyperbola in [The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb). Together with ChatGPT, we compared the two rules and worked out the explanation of the shared bottleneck in Section 6 of *Two Machines, One Number*.

Claude helped with the writing, numerical checks and instrument code. ChatGPT helped me check the chronology and calculations, revise the explanations, prepare the figures and combine the instruments.

We checked the counts, the numbers in the two bands, the paired differences, the graphs, the step and angle rules and the last collision times numerically in Python. I still have to check the band measurements, the step and angle rules and the inverse calculation independently in Mathematica.

### Where to try the calculations

**The billiard**

[1. The Clacking Machine](https://henkielp.github.io/pi-by-counting/#blocks) · [2. The Unfolding](https://henkielp.github.io/pi-by-counting/#unfolding) · [3. The Collision Clock](https://henkielp.github.io/pi-by-counting/#count) · [4. The Velocity Circle](https://henkielp.github.io/pi-by-counting/#velocity) · [5. The Flyby](https://henkielp.github.io/pi-by-counting/#flyby) · [6. The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack)

**The cusp**

[7. The Mandelbrot Staircase](https://henkielp.github.io/pi-by-counting/#cobweb) · [8. The Counting Parabola](https://henkielp.github.io/pi-by-counting/#cusp)

**The connection**

[9. The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb) · [10. The Bridge](https://henkielp.github.io/pi-by-counting/#bridge)

For the story behind the calculations, see [HISTORY.md](./HISTORY.md). The [README](./README.md) gives examples and explains how to use the material in your own work.

I included the original Exhibit in [Version 1.0](https://github.com/henkielp/pi-by-counting/releases/tag/v1.0) and added the [Mandelbrot paper and its source files](https://github.com/henkielp/pi-by-counting/tree/v1.1/papers/mandelbrot-cusp) in [Version 1.1](https://github.com/henkielp/pi-by-counting/releases/tag/v1.1). I revised *Two Machines, One Number* in [Version 1.2](https://github.com/henkielp/pi-by-counting/releases/tag/v1.2). In [Version 1.3](https://github.com/henkielp/pi-by-counting/releases/tag/v1.3) I added [my notebooks and the thirteen photographs](#my-notebooks-photographs-and-video-script). For Version 1.4 I revised [The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb).

To run the experiments offline, download [index.html](./index.html) and open it in a browser. The standalone HTML edition of *Two Machines, One Number* also works offline. Its links to the instruments open the website. The videos and outside sources require an internet connection.

[Pi by Counting on GitHub](https://github.com/henkielp/pi-by-counting) · [CC BY 4.0](./LICENSE-CC-BY.md) for the educational materials · [MIT License](./LICENSE) for the code
