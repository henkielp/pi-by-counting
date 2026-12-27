# π in the Mandelbrot Set

*Pi by Counting*

**Paul Henkiel**

My Mathematica notebook, *Pi IN THE MANDELBROT SET.nb* · January and February 2019

- [Read the PDF](https://henkielp.github.io/pi-by-counting/notebooks/pi-in-the-mandelbrot-set/Pi%20IN%20THE%20MANDELBROT%20SET.pdf)
- [Download the original Mathematica notebook](https://henkielp.github.io/pi-by-counting/notebooks/pi-in-the-mandelbrot-set/Pi%20IN%20THE%20MANDELBROT%20SET.nb)
- [View the notebook source on GitHub](./Pi%20IN%20THE%20MANDELBROT%20SET.nb)

I exported the PDF on December 26, 2026.

Take a look at the number `5.92446201149`. You’ll find it all by itself under the heading *Map*, just above `In[145]`.

What’s it doing there?

## Why did I use 6?

Start at zero. Square the number and add 0.2501. Square the answer and add 0.2501. Keep doing this until you get a number greater than 2.

How many times did you do it?

**312.**

Leave the answer on your calculator. Do the calculation one more time.

There’s my number, to six decimal places.

| Iteration | Calculator value, rounded |
| ---: | ---: |
| 312 | 2.382092 |
| 313 | 5.924462 |
| 314 | 35.349350 |

I already knew that the corresponding billiard ball problem gave me **314 collisions**. The big ball was 10,000 times as massive as the little one.

As I recall, I calculated the value of the 313th iteration. I got 5.924462, rounded to six decimal places. So I decided to use 6 as my stopping value. I would have to do the calculation one more time.

That gave me 314 iterations.

**At the time I thought using 6 would give me the digits of π.**

Look at the part I highlighted in `In[145]`. See the `# < 6 &`? Keep going as long as the number on the calculator is less than 6.

I learned of the Mandelbrot problem first, from Dr. Holly Krieger and Brady Haran in two Numberphile videos, [Pi and the Mandelbrot Set](https://www.youtube.com/watch?v=d0vY0CKYhPY) and [Pi and Mandelbrot (extra footage)](https://www.youtube.com/watch?v=r8Ksuc7T-VQ).

Then I saw Grant Sanderson’s 3Blue1Brown video [The most unexpected answer to a counting puzzle](https://www.youtube.com/watch?v=HEfHFsfGXjs). The billiard ball method of estimating π by counting collisions is due to [Gregory Galperin](https://doi.org/10.1070/RD2003v008n04ABEH000252). You’ll find the example with 314 collisions in [Grant’s lesson dated January 13, 2019](https://www.3blue1brown.com/lessons/clacks/).

I had started with the Mandelbrot problem. Now here I was using the number of collisions to decide when to stop my calculator.

## How well did 6 work?

Divide the mass of the little ball by the mass of the big one. Call that number $\varepsilon$. What do I add each time I square the number on my calculator? I add $0.25+\varepsilon$.

$$
\varepsilon=\frac{m}{M},\qquad x_0=0,\qquad
x_{n+1}=x_n^2+\frac{1}{4}+\varepsilon.
$$

How do I estimate π? Multiply the count by $\sqrt{\varepsilon}$. For the example we just did, that amounts to moving the decimal point two places to the left. I get 3.12 if I stop when I pass 2 and 3.14 if I keep going until I pass 6.

Look at `In[149]`. I tried eleven powers of ten. The column headed *My notebook* gives the eleven counts saved in `Out[149]`. I’ve added the counts for a stopping value of 2 and the corresponding numbers of collisions.

| $\varepsilon$ | Iterations to $x_n>2$ | My notebook, $x_n\geq 6$ | Collisions |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 3 | 3 |
| 0.1 | 8 | 10 | 10 |
| 0.01 | 30 | 31 | 31 |
| 0.001 | 97 | 99 | 99 |
| 0.0001 | 312 | 314 | 314 |
| $10^{-5}$ | 991 | 993 | 993 |
| $10^{-6}$ | 3,140 | 3,141 | 3,141 |
| $10^{-7}$ | 9,933 | 9,934 | 9,934 |
| $10^{-8}$ | 31,414 | 31,415 | 31,415 |
| $10^{-9}$ | 99,344 | 99,345 | 99,345 |
| $10^{-10}$ | 314,157 | 314,159 | 314,159 |

I had 314 in mind when I chose 6. What about the other ten examples?

**Every one of them agreed with the corresponding collision count.**

Read every other number in my column, starting with 3.

**3, 31, 314, 3141, 31415, 314159.**

Now change 0.2501 to 0.2501001. How many iterations does it take to get past 6?

I get **313 iterations**. For the corresponding mass ratio, 0.0001001, I still get **314 collisions**.

So 6 doesn’t make the two counts agree in general. But 0.0001001 falls between two rows of my table. What if I stick to powers of 100 for $M/m$?

<details>
<summary>Would 7 have worked? And what happened at the 31st power of 100?</summary>

As I recall, in November 2023 I went back to the question of how much latitude I had in choosing the stopping value.

Here’s a calculation we did in December 2026 using the eleven examples in this notebook.

Suppose I want the calculator to stop on iteration $n$. Where can I put my stopping value $B$?

$$
x_{n-1}<B\leq x_n.
$$

Go back one step in each of the eleven calculations. What’s the largest of those eleven numbers? There’s that number again, 5.924462, rounded to six decimal places.

Now take that last step in each calculation. The smallest of these eleven numbers is 8.232465, rounded the same way. I get it at iteration 31,415 for $\varepsilon=10^{-8}$.

So 7 would have worked. So would 8. The only whole numbers that worked for all eleven were 6, 7 and 8.

It turns out I’d picked the smallest one.

**Does 6 work for every power of 100?**

Let $M/m=100^N$. In February 2019 I was investigating the time of [the last collision](https://henkielp.github.io/pi-by-counting/#last-clack). As I recall, I worked out an estimate first and then went looking for an example. I chose $N=31$ because of the unusually long wait for the last collision.

In December 2026 we went back to that same example. This time we were counting Mandelbrot iterations.

The two counts agree for every integer $N$ from 0 through 30. What happens at 31?

We worked out upper and lower bounds on the number of iterations. Only one whole number fell between them. We didn’t have to do the calculation some $3.14\times10^{31}$ times.

Call the number of collisions $C$. At iteration $C-2$ the calculator value is between 2.60 and 2.64. Do the calculation one more time.

$$
x_{C-1}=x_{C-2}^2+0.25+10^{-62}>2.60^2+0.25=7.01.
$$

I’ve already passed 6.

**The calculator stops one iteration short of the billiard count.**

How about the digits of π?

The billiard gave me the first 32 digits, including the 3. The last of those digits was a 5.

My calculator gave me a 4.

Would 7 have helped me this time? I’ve already passed that, too.

This last comparison is from our December 15, 2026 research note, *Bound 6 Falls One Step Short*. Claude raised the question about small values of $\varepsilon$. ChatGPT worked out bounds on the number of iterations and wrote the verification code. The calculation awaits independent review.

</details>

## What if I start at ½?

An awful lot of the counting on my calculator takes place in the vicinity of 0.5. How much does the number change each time I do the calculation?

$$
x_{n+1}-x_n=\left(x_n-\frac{1}{2}\right)^2+\varepsilon.
$$

Let’s use the example in `In[150]`. This time I’m adding 0.250001. Start at 0.5. Square it and add 0.250001.

I get 0.500001.

How many times do I have to do this to reach or pass 6?

Look at `In[152]`. Starting at ½ it takes **1,579 iterations**. Starting at zero it takes **3,141**.

I plotted the numbers I got starting at ½ along with a tangent function. On the evening of February 11, 2019, I was back to starting at zero. Take a look at the last plot in the notebook, `Out[154]`.

## Where else had I been plotting a tangent function that evening?

In [*Collision Times.nb*](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/collision-times). I’d been plotting the times at which the little ball collided with the big one or the wall.

I used mass ratios of 1 to 100 and 1 to 10,000 in those plots. Here I added 0.000001 to 0.25.

Let’s use the same $\varepsilon$ for both problems. Put the little ball at rest one meter from the wall and have the big one approach it at one meter per second. Start the clock at the first collision. Assume elastic collisions and a frictionless track.

Here are my two approximations near the middle of the count, with time in seconds.

$$
\begin{aligned}
t_n &\approx 1+\sqrt{\varepsilon}\tan\left(n\sqrt{\varepsilon}-\frac{\pi}{2}\right),\\
x_n &\approx \frac{1}{2}+\sqrt{\varepsilon}\tan\left(n\sqrt{\varepsilon}-\frac{\pi}{2}\right).
\end{aligned}
$$

Pick the same $n$ in both approximations. Subtract the second expression from the first. What’s left?

Exactly ½.

How close would I get to ½ if I used the actual collision times and did the iterations?

On February 12 I put them on the same graph. Then I subtracted them. See [*Compare Collision Times with Mandelbrot Iterations.nb*](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/compare-collision-times). You’ll recognize `In[16]` and `In[17]`. They’re the same two definitions I used here in `In[145]` and `In[147]`.

Go back to $\varepsilon=0.0001$. In my difference plot I paired the first collision with the zero I started with. At collision 157 I get 0.49946234. In [The Bridge](https://henkielp.github.io/pi-by-counting/#bridge) I pair the first collision with the result of the first calculation. At collision 157 I get 0.49936206. Both differences are rounded to eight decimal places.

Close to ½ either way.

## When did I do this?

The dates come from Mathematica’s [`CellChangeTimes`](https://reference.wolfram.com/language/ref/CellChangeTimes.html). I’ve converted the times from GMT to Arizona time.

**January 15, 2019.** The first entry for the title is at 4:43 p.m. The heading *Map* and the cell in which I defined `x`, `In[145]`, have their first entries at 4:52 p.m. All the recorded edits of the command that asks for the eleven counts, `In[149]`, are dated January 15.

**January 17.** The first entry for `Out[149]` is at 2:42 p.m. That afternoon I kept going back to the definition of `x`. The output cell for the table has eleven entries that afternoon alone. It also has entries on January 19 and February 11. I can see the eleven answers in it now. I can’t tell from the January 17 entries what the answers were that afternoon.

**January 19.** The last recorded edits of `In[151]` and `In[152]` are that morning. These are the two cells where I made up a table of values of the tangent function and compared them with the iterations starting at ½.

**February 11.** The two plots in the beam of light section of *Collision Times.nb*, `Out[114]` and `Out[115]`, have entries at 6:49 p.m. At 8:09 p.m. I was comparing the tangent function with the iterations starting at zero in this notebook. See `In[154]` and `Out[154]`.

The last recorded edit of `In[145]` ended at 8:13:42 p.m. The last entry for `Out[149]`, the eleven counts, follows at 8:13:54 p.m. The last one in the notebook is for `Out[154]` at 8:14:09 p.m.

**February 12.** Open [my comparison notebook](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/compare-collision-times). The editing interval for `In[16]` runs from 3:37:43 to 3:38:24 p.m. Look at the stopping condition. There’s the 6 again, right down to the highlighting.

**Can I tell you what day I decided to use 6?**

Go back to the number `5.92446201149`. There’s no editing time recorded with it.

What about the cell just below it? Mathematica recorded 21 editing intervals for `In[145]`. Seven were on January 15, thirteen on January 17 and one on February 11.

Was I trying different stopping values on January 17? I’d like to be able to go back and see what I changed each time. Mathematica kept the editing times. It didn’t keep a copy of what I had written at each edit.

The two notebooks give me good reason to say I was using 6 by February 11, 2019.

I remember why I chose 6. I can’t tell you from this notebook what day I chose it.

<details>
<summary>How to repeat the calculation and a few things to watch for</summary>

Work on a copy. The saved notebook lists Mathematica 11.3 for Windows. The cell numbers are the ones in the saved notebook. Under *Map*, evaluate the definitions of `x` in `In[145]` and `nN` in `In[147]`. Then try these, one at a time.

```mathematica
Take[x[0.0001, 0], -3] // InputForm
nN[0.0001]
nN[0.0001001]
Length[x[0.000001, 1/2]]
nN[0.000001]
```

The first line gives the last three calculator values. The next four answers are 314, 313, 1579 and 3141.

For a closer look at the 313th value, try `x[N[1/10000, 60], 0][[313]]`. The answer begins 5.9244620116. Now look at the calculator values saved in `Out[20]` of *Compare Collision Times with Mandelbrot Iterations.nb*. The value stored in that plot for iteration 313 is 5.924462011482923. Compare both of those numbers with the one I wrote down, `5.92446201149`. They all round to 5.924462.

If you want to reproduce the value 8.232465 at iteration 31,415, use higher precision. Try `Last[x[N[1/10^8, 60], 0]]` and round the answer to six decimal places. The last few decimal places are sensitive to roundoff.

`NestWhileList` keeps going as long as the answer is less than 6. `Drop` removes the starting number. I count the calculation that first gives me 6 or more. In [The Counting Parabola](https://henkielp.github.io/pi-by-counting/#cusp) I stop when the answer is *greater than* the bound I choose. None of the eleven examples lands exactly on 6.

Evaluate `In[149]` to get the eleven counts. For the corresponding number of collisions $C$, including the hits on the wall, I use

$$
C=\left\lceil\frac{\pi}{\arctan\sqrt{\varepsilon}}\right\rceil-1.
$$

**Starting at ½.** Replace the difference between successive calculator values by a derivative. I get

$$
\frac{dx}{dn}=\left(x-\frac{1}{2}\right)^2+\varepsilon.
$$

The solution starting at ½ is the function I used in `In[151]`, $\frac{1}{2}+\sqrt{\varepsilon}\tan(n\sqrt{\varepsilon})$. I made the table of tangent values as long as the count starting at *zero*. At $\varepsilon=10^{-6}$ the first pole is at $n\approx1570.8$. The part of the tangent curve on the other side of that pole is a different branch. The numbers on the calculator keep increasing.

**Starting at zero.** Look at `curvefitfrom0` in `In[143]`. Try putting $n=0$ in my approximation. The tangent is undefined. To make the solution of the differential equation start at zero I have to add $\arctan(2\sqrt{\varepsilon})$ to the angle inside the tangent. I work this out in [Appendix A of my paper on the Mandelbrot cusp](https://henkielp.github.io/pi-by-counting/papers/mandelbrot-cusp/Estimating_Pi_by_Counting_Iterations_Near_the_Cusp_of_the_Mandelbrot_Set_version_9_1.pdf). Even with that correction the curve only approximates the discrete iterations.

**The last plot.** `In[143]` has no recorded editing time. Evaluate it after the definitions of `x` and `nN` and before `In[154]`. The saved plot contains 3,141 calculator points and 3,140 tangent points. The definition as it stands gives one more tangent point. Its value is about 2.1873, above the upper limit of 2 on the graph. I can’t tell from the file why that point is missing.

</details>

## A historical note

I looked up *Mandelbrot set* in the dictionary and asked Wolfram|Alpha about it. The picture and the accompanying query results at the beginning of the notebook are from Wolfram|Alpha. My calculations begin under *Map*.

Look at the [second table Dave Boll posted on April 24, 1991](https://groups.google.com/g/sci.math/c/jHYDf-Tm0-8?hl=en). What did he get when he added 0.0001 to 0.25?

**312.**

In [his February 28, 1992 reply to Boll](https://groups.google.com/g/sci.math/c/Y_1R1DMUddo?hl=en), David Petry replaced the difference between successive values by a derivative and solved the differential equation. There’s the tangent function. [Gerald Edgar reproduced Petry’s explanation](https://people.math.osu.edu/edgar.2/piand.html) in March 1992.

I learned of Petry’s explanation in December 2026 while we were putting together the references for *Pi by Counting*.

In [*π in the Mandelbrot Set*](https://www.doc.ic.ac.uk/~jb/teaching/jmc/pi-in-mandelbrot.pdf) (2001), Aaron Klebanoff proved that if I start at zero and count the iterations until I first get a number greater than 2, the count multiplied by $\sqrt{\varepsilon}$ approaches π as $\varepsilon$ approaches zero from above. On page 394 he credits Edgar with pointing out that the real-axis result was known at least as early as 1980.

Turn the page. Take a look at equations (9) and (13) on page 395. Where did Klebanoff start both of those calculations?

At ½.

[The Counting Parabola](https://henkielp.github.io/pi-by-counting/#cusp) · [Two Machines, One Number](https://henkielp.github.io/pi-by-counting/#correspondence) · [References and original records](https://github.com/henkielp/pi-by-counting/blob/main/REFERENCES.md)

---

I wrote the Mathematica notebook in 2019. Claude (Anthropic) and ChatGPT (OpenAI) helped me develop *Pi by Counting* in 2026. ChatGPT helped me write this README and used Python to check the calculations and the saved plots.
