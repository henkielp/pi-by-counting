# Pi by Counting

*How I came to compare the two problems*

**Paul Henkiel, with Claude (Anthropic) and ChatGPT (OpenAI)**

On December 8, 2019, I was working on a script for a YouTube video. Here is what I wrote.

> The question I had, are these two problems counting to pi in the same way? The answer is they are not, but are similar. This is the topic to be explained in this video.

My instructions to myself for the next part of the video were fairly simple.

> Start with the estimate for pi from the Mandelbrot set. Watch both Numberphile videos.

## Which one did I see first?

I met the twin that lives just outside the Mandelbrot set first. I learned how to do the calculation from Dr. Holly Krieger and Brady Haran in two Numberphile videos, [Pi and the Mandelbrot Set](https://www.youtube.com/watch?v=d0vY0CKYhPY) and [Pi and Mandelbrot (extra footage)](https://www.youtube.com/watch?v=r8Ksuc7T-VQ).

Let’s try one example from the Exhibit. Start with zero. Square it and add 0.2501. Square the result and add 0.2501. Keep doing this until you get a number greater than 2.

It takes 312 iterations. Now let me ask you a different question. Of those 312 iterations, how many give you a number between 0.4 and 0.6, including both endpoints?

**295.**

There is an awful lot of counting going on in the vicinity of 0.5.

**January 15 and 19, 2019.** In [*Pi IN THE MANDELBROT SET.nb*](./notebooks/pi-in-the-mandelbrot-set/) I used Mathematica to count the iterations. What if I started at 0.5? I tried it and plotted the results along with a tangent function.

I learned of the other way of counting to π from Grant Sanderson’s excellent 3Blue1Brown video [The most unexpected answer to a counting puzzle](https://www.youtube.com/watch?v=HEfHFsfGXjs). Here were two blocks and a wall, and all I had to do was count the collisions to get digits of π.

What would I plot for the billiard ball problem to compare with the numbers I was getting on my calculator?

## When do the collisions occur?

Here is how I put it in my 2019 script.

> Specifically, something that has a lot of the counting happening at a particular point. One choice is the collision times for the mass m.

[Listen to the collisions](https://www.youtube.com/watch?v=jsYwFizhncE&t=48s) in Grant’s second video, *Why do colliding blocks compute pi?* Almost all of them occur in a short burst of time.

Let’s put the small ball at rest one meter from the wall. We’ll treat the balls as point masses on a frictionless track and assume the collisions are elastic. Have the big ball approach it at one meter per second. Start the clock when the two balls first collide. If the small ball weren’t there, when would the big ball hit the wall?

One second.

How much did I add to 0.25 on the calculator? 0.0001. Let’s make that the ratio of the small mass to the large mass. The big ball is now 10,000 times as massive as the small ball. How many of the 314 collisions occur between 0.9 and 1.1 seconds, again including both endpoints?

**295.**

Which 295 did I count? On the calculator it’s iterations 6 through 300. In the billiard it’s collisions 10 through 304.

How many numbers are on both lists? Start at 10 and count through 300. I get **291 pairs**.

Do I always get the same number? Change 0.2501 to 0.26 and make the big ball 100 times as massive as the small one. Using the same intervals as before, I get 15 iterations and 16 collisions.

You can do that experiment in the Exhibit today. What I wanted to do in 2019 was compare the two sets of numbers one at a time.

**January 26, 2019.** In [*Collision Times.nb*](./notebooks/collision-times/) I was trying to fit a tangent function again. This time I was fitting it to the collision times. See `In[76]` for the fit and `In[85]` for the plot of my approximation.

## February 2019. Where did the one half come from?

I worked out an expression for the time of the *n*th collision. Call the mass of the small ball $m$ and that of the big ball $M$. Let $L$ be the initial distance of the small ball from the wall and $V$ the initial speed of the big ball. With the first collision at time zero, I get

$$
t_n=\frac{L}{V}\left[1-\tan(\alpha)\cot(n\alpha)\right],
\qquad \tan(\alpha)=\sqrt{\frac{m}{M}}.
$$

How far can I go with $n$? In the unfolded picture I count each positive multiple of the angle $\alpha$ up to, but not including, $\pi$. So

$$
n=1,2,\ldots,n_{\max},\qquad
n_{\max}=\left\lceil\frac{\pi}{\alpha}\right\rceil-1.
$$

**February 3.** The first input cell in [*Last collision time.nb*](./notebooks/last-collision-time/) goes back to this date. I called the function `collisionTimeLast`. I calculated the last collision time for a whole series of mass ratios. I’ll come back to that in a minute.

**February 11.** I plotted a tangent approximation in each of two Mathematica notebooks. In *Collision Times.nb* I used mass ratios of 1 to 100 and 1 to 10,000. In *Pi IN THE MANDELBROT SET.nb* I started at zero and added 0.000001 to 0.25.

Now let’s do what we did in the example above. Use the same number, $\varepsilon$, for $m/M$ and for the amount added to 0.25. Measure time in units of $L/V$. For small $\varepsilon$, near the middle of the count, the approximations look like this.

$$
\begin{aligned}
\frac{t_n}{L/V} &\approx 1+\sqrt{\varepsilon}\tan\left(n\sqrt{\varepsilon}-\frac{\pi}{2}\right), \\
z_n &\approx \frac12+\sqrt{\varepsilon}\tan\left(n\sqrt{\varepsilon}-\frac{\pi}{2}\right).
\end{aligned}
$$

Subtract one from the other. You don’t have to evaluate either tangent.

What’s left? One half.

**February 12.** How close do I get to one half if I use the actual collision times and do the iterations? In [*Compare Collision Times with Mandelbrot Iterations.nb*](./notebooks/compare-collision-times/) I used a stopping value of 6. I plotted the two sets of numbers together. I also plotted their difference.

How do I know when I did the subtraction? Look at the times Mathematica recorded for `In[23]` and `Out[23]`. The first recorded edit began at 3:26:43 that afternoon, Arizona time. The first entry for the plot follows about 13 seconds later.

The last entry for that same plot is February 24. Mathematica kept a record of when I worked on it. It didn’t save a separate copy of the graph each time.

If you look at my notebook and then try the same calculation in *The Bridge*, you’ll find two slightly different answers. Here’s why. In my difference plot I paired the first collision, at time zero, with the zero I started with on my calculator. In [The Bridge](https://henkielp.github.io/pi-by-counting/#bridge) I pair the first collision with the result of the first calculation.

| At $\varepsilon = 0.0001$, with $L/V = 1$ second | Difference, rounded |
| :--- | ---: |
| My 2019 plot, collision 157 and iteration 156 | 0.49946234 |
| The Bridge, collision 157 and iteration 157 | 0.49936206 |

Subtract the second answer from the first. The collision time drops out. What’s left? $z_{157}-z_{156}$. One step on the calculator.

The two approximations differ by exactly one half. The two sets of numbers I was comparing come close to doing so over much of the run for small $\varepsilon$.

## When does the last collision occur?

I had worked out when any particular collision occurs. Why not put $n_{\max}$ in for $n$?

**February 24, 2019.** My recollection is that I worked out the following estimate first and then looked for an example that would show what it meant. My notebook [*Last collision time.nb*](./notebooks/last-collision-time/) includes a section labeled “For i = 31” and the estimate in Out[196]. I marked it “For N >>1”.

Make the big ball $100^N$ times as massive as the small ball. For the examples below the count gives the first $N+1$ digits of π, counting the 3. Take the digits that are left and put a decimal point in front of them. Call that number $f$.

$$
f=10^N\pi-\lfloor 10^N\pi\rfloor,\qquad
\frac{t_{\mathrm{last}}}{L/V}\approx 1+\frac{1}{f}.
$$

How did I get the estimate? I replaced $\arctan(10^{-N})$ by $10^{-N}$. For the counts in these examples, that leaves a small angle of about $10^{-N}f$ to complete the half turn. For a small angle in radians, the cotangent is approximately the reciprocal of the angle.

Let’s look at the example I chose, $N=31$, along with $N=30$ and $N=32$. Again, $L/V$ is one second. The times in the table are calculated from the collision clock.

| $N$ | Digits left over, with a decimal point | Time of the last collision |
| ---: | :--- | ---: |
| 30 | 0.5028841971… | 2.99 s |
| **31** | **0.0288419716…** | **35.67 s** |
| 32 | 0.2884197169… | 4.47 s |

Look at what happens to the zero. At 31 it’s the first digit left over. At 32 I’ve counted it.

**March 1, 2019.** Here’s what I wrote in [*Compare approx to exact  last collision time.nb*](./notebooks/compare-approx-to-exact-last-collision-time/).

> The last collision time depends on the N+2 digit of Pi.

Counting the 3 as digit 1, the 33rd digit is the zero in the middle row. The entire fraction enters the estimate. The smaller the fraction, the longer the estimate says I’ll have to wait. For these three examples the estimate is very good.

How good is it for $N=1$? I get 3.40 seconds. The collision clock gives 2.93. If $N$ is small or the fraction is extremely close to zero, I go back to the collision clock.

## March 2019. What did I write on page 21?

**March 12.** I had an expression for the time of each collision. X. M. Aretxabaleta and colleagues gave expressions for the time *between* collisions in their [2017 preprint](https://arxiv.org/abs/1712.06698v1).

Would I get the same answers if I added up their time intervals?

I tried it for a mass ratio of 1 to 100. The first collision sets the clock to zero, so I had 30 more collision times to compare. I calculated the odd and even intervals separately, used Mathematica’s `Riffle` to put them in order and `Accumulate` to add them up as I went along. Compare `Out[9]` with `Out[46]` in the notebook. All 30 times agree to 12 decimal places.

I made the comparison in *Compare my collision times with Two-ball non-integer paper.nb*. I took the notation for an arbitrary numerical base $b$, with $M/m=b^{2N}$, from their paper.

**March 18.** I took [thirteen photographs of my handwritten notes](./photos/2019-03/) with my iPhone 4S.

Take a look at the [first photograph](./photos/2019-03/1074.JPG). See the sheet of paper I almost covered up? That’s [page 21 of the 2017 preprint](https://arxiv.org/pdf/1712.06698v1#page=21).

On the sheet in front is my approximation. On page 21, in my handwriting, is my exact expression. Look at what’s inside the parentheses of the two tangents.

I used two of the thirteen photographs in [*The Unfolding*](https://henkielp.github.io/pi-by-counting/#unfolding/photos). I took them eight seconds apart.

[*1079.JPG*](./photos/2019-03/1079.JPG) (11:10:29 a.m.) shows the example I worked out for a 1 kg ball and a 4 kg ball. There are six collisions. If you’ve seen Grant’s third video, [How colliding blocks act like a beam of light...to compute pi.](https://www.youtube.com/watch?v=brU5yLm9DZM), you’ll recognize the straight line and the six mirrors.

Look at the 1.25 I wrote between the first two crossings. In the coordinates of my drawing the point travels at a speed of 2. How much time elapses between the first and second collisions?

$$
\frac{\text{distance}}{\text{speed}}=\frac{1.25}{2}=0.625\text{ seconds}.
$$

In [*1080.JPG*](./photos/2019-03/1080.JPG) (11:10:37 a.m.) you can see the expression for the time of collision $n$ written two ways, using the cotangent and the tangent. The writing in blue gives it in terms of $b$ and $N$.

I took the times from the original files. The copies in the paper don’t retain the camera metadata. March 18 is the date I photographed the pages. The February dates come from my Mathematica notebooks.

## December 2019. Where did 312 go?

In my video script, `_Pi by counting.docx`, I said I would use 6 as the stopping value when I compared the two counts. My notebook stopped at the first value greater than or equal to 6. If you choose 6 in [The Counting Parabola](https://henkielp.github.io/pi-by-counting/#cusp), it stops at the first value greater than 6. None of the examples below land exactly on 6.

Go back to the calculator. You’ve just done the calculation 312 times and you have 2.382092, rounded to six decimal places. Do it twice more. You get 5.924462 and then 35.349350. If I stop when I pass 6, I get 314.

That worked for all eleven powers of ten I tried, from $\varepsilon=1$ through $10^{-10}$. I was too general about this in the script. Change 0.2501 to 0.2501001. Now it takes 313 steps to pass 6 and the corresponding billiard still gives 314 collisions.

## October and November 2023

On October 18, 2023, I went back over the calculation of the time of the last collision. [Pages 6, 8 and 9 of my handwritten notes](https://henkielp.github.io/pi-by-counting/#last-clack/notes) are in *The Last Clack*.

**October 24, 2023.** I knew when the balls collided. What were they doing in between?

Open [*A two ball billiard 2024.nb*](./notebooks/a-two-ball-billiard-2024/). Look at the velocity of the little ball in `Out[360]`. I took the absolute value of the velocity and plotted the speed in `Out[386]`.

What did I put immediately below the graph?

A link to the Cauchy distribution.

Why did I put it there? As I recall, the graph looked to me like a Cauchy distribution. I can [date the graph and the link](./notebooks/a-two-ball-billiard-2024/#a-historical-note). I can’t tell you from the dates when the resemblance first occurred to me.

As I recall, it was in November 2023 that I went back to the stopping value. Suppose I want the two counts to agree. How much latitude do I have in choosing that number? You can try this for yourself in *The Counting Parabola*.

## November 27, 2024. Two tenths of a second

Remember the 295 collisions between 0.9 and 1.1 seconds?

Look at the interval I chose for the [close-up in `Out[183]`](./notebooks/a-two-ball-billiard-2024/#how-many-collisions-occur-in-two-tenths-of-a-second). There it is. I marked the times of the collisions in red.

I don’t find the number 295 written in the notebook. We counted the red marks in the saved data in December 2026.

## April 3, 2025. Back to the calculator

This is the date on my paper [*Estimating π by Counting Iterations Near the Cusp of the Mandelbrot Set*](./papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf). How is it that I can estimate π by counting the number of times I square a number and add a constant?

## 2026. The Story of the Twins

I worked with Claude (Anthropic) and ChatGPT (OpenAI) to turn these calculations into experiments you can run yourself. The notebooks, handwritten calculations and observations described above are mine. Claude and ChatGPT helped with the explanations, numerical checks, graphs and programming.

In July I asked another question. Suppose I wanted the calculator to take the same angular step at each iteration as the billiard does at each collision. What curve would I have to use in place of the parabola? Using the angle from the unfolded billiard, Claude and I arrived at a hyperbola. It turned out to be the rule for going from one collision time to the next. You can plot it in [The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb).

Go back to [my drawing in 1079.JPG](./photos/2019-03/1079.JPG). Put your finger where the six mirrors meet. Now look at the point I’ve labeled $O$ in [Figure 2 of *Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#one-step). It’s the same point. I’ve reversed left and right so that time increases to the right.

With Claude and ChatGPT, I compared the two rules, one step at a time. The hyperbola and the parabola come closest together right where I do most of the counting. That’s the bottleneck we describe in [Section 6](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html#why).

We also turned the last collision problem around. I give you the mass ratio, the number of collisions and a stopwatch reading. How many more digits of π can you determine? What happens if I give you another decimal place on the stopwatch? You can try it in [The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack).

How close was I when I thought I recognized a Cauchy distribution? In [The Velocity Circle](https://henkielp.github.io/pi-by-counting/#velocity), turn on **Speed** and **Envelope**. The dashed curve gives the speed of the little ball each time it hits the wall.

Square the function that gives me the dashed curve. There’s the shape I thought I recognized. In physics I’d call it a Lorentzian. Extend it over the whole real line and scale it so the area under it is one. Now I have the Cauchy probability density.

**December 18.** I made [Version 1.0 of *Pi by Counting*](https://github.com/henkielp/pi-by-counting/releases/tag/v1.0) public. I included the Exhibit, the ten instruments and *Two Machines, One Number* in a single HTML file.

**December 23.** Remember my instructions to myself on December 8, 2019? Start with the Mandelbrot set. When I made the Short, [*Are They Twins? Two Ways to Estimate π*](https://www.youtube.com/shorts/ropjx5xZCLo), which problem did I start with?

The billiard.

**December 24.** I added the calculator paper and its [source files](./papers/mandelbrot-cusp/source/) to the repository in [Version 1.1](https://github.com/henkielp/pi-by-counting/releases/tag/v1.1). The paper itself is Version 9.1, revised December 23.

**December 25.** I revised [*Two Machines, One Number*](https://henkielp.github.io/pi-by-counting/#correspondence) for Version 1.2. The Short and the Exhibit show how much alike the two problems are. In the paper I explain why. You can also read it [on its own](https://henkielp.github.io/pi-by-counting/papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.html) or [as a PDF](./papers/two-machines-one-number/Two_Machines_One_Number_Revised_2026-12-25.pdf).

**December 26.** For Version 1.3 I added [six of my Mathematica notebooks](./notebooks/) and [all thirteen photographs I took on March 18, 2019](./photos/2019-03/). I’ve included an introduction to each notebook and a PDF so you can read it without Mathematica.

**December 29.** For Version 1.4 I revised [The Billiard Cobweb](https://henkielp.github.io/pi-by-counting/#billiard-cobweb). Here’s another way of putting the question I asked in July.

**What shape of a curve will give the exact digits of π?**

For a mass ratio of 10,000 to 1, I knew the billiard gave me 314 clacks. Could I get all 314 by going from one collision time to the next?

Yes. The first collision occurs at time zero. Subtract ½ and the starting point is −½, off the left side of the graph. From there the hyperbola gives me the collisions one at a time.

In the Cobweb I put the second collision at zero so I can start both staircases at the same point. Does it make any difference where I start? Open **How close are the two counts?** and try $\varepsilon = 0.25$.

## What interested me about these two problems

I knew I could estimate π by counting. What I wanted to know was how much the two problems had in common *while I was doing the counting*.

I worked out when each collision occurred and compared those times, measured in units of $L/V$, with the numbers I was getting on my calculator. For small $\varepsilon$ the difference was close to one half over much of the count.

Then I found I could use the digits of π left over after I had finished counting to estimate when the last collision occurred.

In the [Exhibit](https://henkielp.github.io/pi-by-counting/#exhibit) you can start with either machine. For an introduction I’d probably start with the billiard. If you’d like to follow my line of reasoning, start with the Mandelbrot set.

## What I found out later

In December 2026, while we were putting the references together for this project, we came across [Gerald Edgar’s account of π and the Mandelbrot set](https://people.math.osu.edu/edgar.2/piand.html). He gives links to a number of discussions that took place in 1991 and 1992.

Take a look at the [two tables Dave Boll posted on April 24, 1991](https://groups.google.com/g/sci.math/c/jHYDf-Tm0-8?hl=en). In the second table he added a small number to 0.25. He called it $dx$. I called it $\varepsilon$.

How many iterations did he get when he added 0.0001?

**312.**

Boll [posted the numbers again on February 26, 1992](https://groups.google.com/g/sci.math/c/Y_1R1DMUddo?hl=en). Two days later David Petry gave an explanation for the appearance of π. He subtracted 0.5 from each of the iterated values. For small $\varepsilon$ the numbers in the vicinity of 0.5 change very little from one iteration to the next. He replaced the difference by a derivative and solved the differential equation.

What did he get? A tangent function.

Now go back to [page 21 of the 2017 preprint by Aretxabaleta and colleagues](https://arxiv.org/pdf/1712.06698v1#page=21). Equations (66) and (67) give the time intervals I added up in March 2019. Look a little farther down the same page at equation (70).

There’s the tangent function again. This time it gives an approximation to the time of a collision near the middle of the run.

Suppose I want to put the two curves on the same graph. Where do I put the origin?

Petry’s solution contains a constant that shifts his curve left or right. In equation (70) the authors count from the middle of the run. Go back to the two approximations under February 11. Write them with the same $\varepsilon$ and measure time in units of $L/V$. Look at what’s inside the parentheses of each tangent. It’s the same.

That’s why I could subtract the two approximations and get one half. To find out how close I’d come to one half with the actual numbers, I had to go back to the collisions and do the iterations.

## A note on attribution

Gregory Galperin described the billiard count in a [two-page article in Russian](https://www.mathnet.ru/eng/mp83) in 2001. He published [*Playing Pool with π*](https://doi.org/10.1070/RD2003v008n04ABEH000252) in English in 2003.

Aaron Klebanoff’s [*π in the Mandelbrot Set*](https://www.doc.ic.ac.uk/~jb/teaching/jmc/pi-in-mandelbrot.pdf) (2001) describes David Boll’s 1991 observations and proves the limiting result for the real numbers I used. On page 394, Klebanoff credits Gerald Edgar with pointing out that the connection with π along the real axis was known at least as early as 1980. Take a look at Figure 3 on that page. There’s the crowding near ½.

The two counting problems had been mentioned together before I took them up. In a [January 4, 2010 MathOverflow discussion](https://mathoverflow.net/a/10658), Theo Johnson-Freyd described the billiard count. Michael Lugo mentioned a Mandelbrot calculation in a comment. He used $c=-3/4+i\varepsilon$. I used $c=1/4+\varepsilon$ and compared the successive iterates with the times of the collisions.

In [equation (14) of their 2017 preprint](https://arxiv.org/pdf/1712.06698v1#page=8), Aretxabaleta and colleagues expressed the time of a collision as a sum of time intervals. I independently derived the collision clock in February 2019. I didn’t publish it. In their [second preprint](https://arxiv.org/abs/1712.06698v2), dated February 8, 2020, they give the same expression on [page 13, equation (33)](https://arxiv.org/pdf/1712.06698v2#page=13). It’s also equation (33) in their published paper, [*The Dynamics of Digits*](https://www.mdpi.com/2227-7390/8/4/509). Their equation (37) gives the time from the first collision to the last.

I can tell you when I put the collision times and the Mandelbrot iterations side by side. I was doing the subtraction on February 12, 2019. I don’t know who else may have made that comparison before I did.
