# Pi by Counting

*References and original records*

**Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI)**

I learned about the Mandelbrot problem first. When I saw the colliding blocks, I wanted to know whether the two problems were counting to π in the same way. If you’d like to follow my line of reasoning, start with the two Numberphile videos.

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

Klebanoff shows both of Dave Boll’s approaches to the Mandelbrot set in Figure 2. His first two references are Boll’s 1992 post and his account *Pi and the Mandelbrot Set*. I’ve linked Boll’s 1991 post in [What I found out later](#what-i-found-out-later).

**Earlier work on the real axis.** On page 394, Klebanoff credits Gerald Edgar with pointing out that the real-axis result was known at least as early as 1980. Klebanoff cites the following two works in that connection.

- Y. Pomeau and P. Manneville (1980). [*Intermittent Transition to Turbulence in Dissipative Dynamical Systems*](https://doi.org/10.1007/BF01197757). *Communications in Mathematical Physics* 74, 189 to 197.
- J. Guckenheimer and P. Holmes (1983). [*Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*](https://doi.org/10.1007/978-1-4612-1140-2). Applied Mathematical Sciences, volume 42. Springer.

**Christian Kuehn (2009).** [*Scaling of Saddle-Node Bifurcations: Degeneracies and Rapid Quantitative Changes*](https://arxiv.org/abs/0807.1546). *Journal of Physics A: Mathematical and Theoretical* 42(4), 045101. [DOI](https://doi.org/10.1088/1751-8113/42/4/045101).

Why does the calculator spend so many steps near ½? Kuehn discusses the inverse square-root dependence of passage time through a saddle-node bottleneck. This is the background for *The Mandelbrot Staircase* and *The Counting Parabola*.

**Thies Brockmoeller, Oscar Scherz and Nedim Srkalovic (2025).** [*Pi in the Mandelbrot set everywhere*](https://arxiv.org/abs/2505.07138). Preprint, arXiv:2505.07138. The authors discuss ¼, $-3/4$ and $-5/4$. How you approach the point matters. In [Theorem 1](https://arxiv.org/pdf/2505.07138#page=2) they approach along a parameter ray that lands at the point. At ¼ you multiply the count by the square root of the distance. At $-3/4$ and $-5/4$ you use the distance itself. Their general formula also includes a scale factor that depends on the point.

**Paul Siewert (2023).** *Parabolic bifurcations in holomorphic dynamics*. Bachelor’s thesis, University of Göttingen. Brockmoeller, Scherz and Srkalovic credit Siewert with a sharper result and a geometric explanation at ¼. The thesis citation comes from reference [Si] in [their paper](https://arxiv.org/pdf/2505.07138#page=19).

## The billiard and the collision clock

**Gregory Galperin (2003).** [*Playing Pool with π (The Number π from a Billiard Point of View)*](https://doi.org/10.1070/RD2003v008n04ABEH000252). *Regular and Chaotic Dynamics* 8(4), 375 to 394. [Journal entry](https://rcd.ics.org.ru/RD2003v008n04ABEH000252/).

Galperin gives the billiard counting method. He also discusses the qualification involving long strings of nines when the digit claim is extended to arbitrary powers of 100.

### Why I list two versions of the same investigation

**X. M. Aretxabaleta, M. Gonchenko, N. L. Harshman, S. G. Jackson, M. Olshanii and G. E. Astrakharchik (2017).** [*Two-ball billiard predicts digits of the number PI in non-integer numerical bases*](https://arxiv.org/abs/1712.06698v1). First preprint, December 18, 2017, arXiv:1712.06698v1.

This is the version I used in March 2019. I took the notation for an arbitrary numerical base $b$, with $M/m=b^{2N}$, from this paper. [Equation (14)](https://arxiv.org/pdf/1712.06698v1#page=8) gives the time of collision $n$ as a sum of intervals. On [page 21](https://arxiv.org/pdf/1712.06698v1#page=21) the authors give those intervals in equations (66) and (67) and discuss the sum.

Look a little farther down the same page. In **equation (70)** they treat the collision number as a continuous variable and use a tangent function to approximate the time near the middle of the run. Figure 13 compares their approximation with the calculated collision times.

**X. M. Aretxabaleta, M. Gonchenko, N. L. Harshman, S. G. Jackson, M. Olshanii and G. E. Astrakharchik (2020).** [*The Dynamics of Digits: Calculating Pi with Galperin’s Billiards*](https://www.mdpi.com/2227-7390/8/4/509). *Mathematics* 8(4), 509. [DOI](https://doi.org/10.3390/math8040509).

I independently derived the collision clock in February 2019. My calculation remained unpublished. In 2020 Aretxabaleta and colleagues published the same expression in equation (33). It gives the time of any collision in the run, including the last one. Their angle $\beta$ is the angle I call $\alpha$.

| What would you like to look up? | Where to find it in the 2020 paper |
| :--- | :--- |
| How the two velocities change with each collision | Figure 3 and equations (38) through (41) |
| The quantity that stays constant in the unfolded billiard | Equations (21) through (24), the square of the angular momentum |
| The time of the *n*th collision, starting the clock at the first | Equation (33) |
| The time from the first collision to the last | Equation (37) |
| Why the heavy block’s positions lie on two hyperbolas | Section 3.2, equation (42) for wall hits and (43) for contacts between the blocks |
| The systematic error in estimating π from the count | Equation (55) |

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

Yes. On January 4, 2010, **Theo Johnson-Freyd** described the billiard count in his answer to [*Magic trick based on deep mathematics*](https://mathoverflow.net/questions/9754/magic-trick-based-on-deep-mathematics) on MathOverflow. In a comment on that answer, **Michael Lugo** described Boll’s count for $c=-3/4+i\varepsilon$.

### What did I compare?

I was using $c=1/4+\varepsilon$. Most of the counting on my calculator was taking place near ½. What could I look at in the billiard problem that would behave that way?

I chose the time of each collision.

Petry had used a tangent function for the Mandelbrot problem. Aretxabaleta and colleagues had used one for the billiard. On February 11, 2019, I plotted my two approximations in separate notebooks using different values of $\varepsilon$. Write both approximations with the same $\varepsilon$ and measure time in units of $L/V$. The tangent terms are the same. Subtract one approximation from the other and you get ½.

How close would I come to ½ if I used the actual collision times and the numbers on my calculator? On February 12 I plotted the difference. It comes close to ½ over much of the run for small $\varepsilon$. You can see where it changes in [The Bridge](https://henkielp.github.io/pi-by-counting/#bridge).

I can date my comparison from my notebooks. I don’t know who else may have made it before me.

## My notebooks, photographs and video script

These are my working records. The dates refer to the work described in each entry. A notebook can contain calculations made on several different days. The filenames identify the originals. The linked photographs and handwritten pages are reproduced in Version 1.0.

### Mathematica notebooks

| When | Notebook | What to look for |
| :--- | :--- | :--- |
| October 2017 and January 2019 | `Cobweb.nb` | The logistic map and the construction of a cobweb diagram. I adapted this demonstration in January 2019. *The Mandelbrot Staircase* also credits my demonstration *Iterating a function graphically*. |
| January and February 2019 | `Pi IN THE MANDELBROT SET.nb` | Eleven counts at bound 6. I tried starting at ½ in January. On February 11 I plotted the tangent approximation for a start at zero. |
| January 26 and February 11, 2019 | `Collision Times.nb` | My attempt to fit a tangent function to the collision times and my comparison with the calculated times. |
| February 3 and 24, 2019 | `Last collision time.nb` | The function `collisionTimeLast`, the case $N=31$ and my large-$N$ estimate involving the remaining fraction of π. See Out[196]. |
| February 12, 2019 | `Compare Collision Times with Mandelbrot Iterations.nb` | In the difference plot I paired the first collision with the starting value zero. *The Bridge* pairs collision 1 with iteration 1. |
| March 1, 2019 | `Compare approx to exact  last collision time.nb` | My statement about the next digit of π. Out[50] gives the remaining fraction for $N=31$. |
| March 12, 2019 | `Compare my collision times with Two-ball non-integer paper.nb` | I used `Riffle` and `Accumulate` to put the intervals from the 2017 preprint in order and add them up. For a mass ratio of 1 to 100, all 30 nonzero collision times agree with mine to 12 decimal places. |

### What do the remaining digits have to do with the last collision?

Look at Out[196] in `Last collision time.nb`, February 24, 2019. I wrote “For N >>1” beside the result.

Make the big ball $100^N$ times as massive as the small ball. In the examples in [The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack), the count gives the first $N+1$ digits of π, counting the 3. Take the digits that are left and put a decimal point in front of them. Call that number $f$. For large $N$ my estimate is

$$
f=10^N\pi-\lfloor 10^N\pi\rfloor,\qquad
\frac{t_{\mathrm{last}}}{L/V}\approx 1+\frac{1}{f}.
$$

I remember working out the estimate first and then looking for an example. Try $N=31$. The next digit is zero. How long do I have to wait for the last collision?

The remaining fraction is $f=0.0288419716\ldots$. If $L/V$ is one second, the estimate gives **35.67 seconds** from the first collision to the last. The whole fraction enters the calculation. If $N$ is small or $f$ is extremely close to zero, I go back to the collision clock.

### Original documents

- **March 18, 2019.** [Two iPhone photographs in *The Unfolding*](https://henkielp.github.io/pi-by-counting/#unfolding/photos). `1079.JPG` (11:10:29) shows the six crossings for a 1 kg ball and a 4 kg ball. `1080.JPG` (11:10:37) shows the collision clock in two forms and the base $b$ notation.
- **December 8, 2019.** `_Pi by counting.docx`, my draft for a video. This is where I wrote, “The question I had, are these two problems counting to pi in the same way?”
- **October 18, 2023.** Handwritten revision of the calculation. Page 3 returns to the six crossings in *The Unfolding*. [Pages 6, 8 and 9 in *The Last Clack*](https://henkielp.github.io/pi-by-counting/#last-clack/notes) follow the calculation from the collision clock to the estimate involving the remaining digits of π.

### Dates I still want to check

- **November 2023.** As I recall, this is when I investigated the interval of stopping values for which the two counts agree. I still need to check the date against my original notebook.
- **November 27, 2024, and July 2026.** My project notes date the observation of the speed profile to November 2024 and the analysis of its shape and wall contacts to July 2026. *The Velocity Circle* and *The Flyby* identify the notebook review, independent Mathematica check and literature review as pending.

## Pi by Counting, Version 1.0

**Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI).** *Pi by Counting*, December 18, 2026. The [Exhibit, *The Story of the Twins*](https://henkielp.github.io/pi-by-counting/#exhibit), [ten instruments](https://henkielp.github.io/pi-by-counting/) and companion paper are in one HTML file, [`index.html`](./index.html) (Version 1.0, Revision 3).

**[*Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/#correspondence)**. Paul Henkiel, with Claude and ChatGPT. July 14, 2026, revised December 18, 2026. Section 6 compares the two rules one step at a time. Section 7 relates the remaining digits to the last clack and asks how many we can recover from a rounded time. Section 8 documents the history.

The 2019 calculations are mine. In July 2026 I asked what curve would give the calculator the same angular step as the billiard. Claude and I worked out the hyperbola in *The Billiard Cobweb*. Claude and ChatGPT also helped with the explanations, numerical checks, graphs and programming.

### Where to try the calculations

**The billiard**

[1. The Clacking Machine](https://henkielp.github.io/pi-by-counting/#blocks) · [2. The Unfolding](https://henkielp.github.io/pi-by-counting/#unfolding) · [3. The Collision Clock](https://henkielp.github.io/pi-by-counting/#count) · [4. The Velocity Circle](https://henkielp.github.io/pi-by-counting/#velocity) · [5. The Flyby](https://henkielp.github.io/pi-by-counting/#flyby) · [6. The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack)

**The cusp**

[7. The Mandelbrot Staircase](https://henkielp.github.io/pi-by-counting/#cobweb) · [8. The Counting Parabola](https://henkielp.github.io/pi-by-counting/#cusp)

**The connection**

[9. The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb) · [10. The Bridge](https://henkielp.github.io/pi-by-counting/#bridge)

For the story behind the calculations, see [HISTORY.md](./HISTORY.md). The experiment links use the GitHub Pages addresses planned in the [README](./README.md). For offline use, open the Version 1.0 HTML file in a browser. The repository copy is intended to be named [index.html](./index.html). The videos and outside sources require an internet connection.
