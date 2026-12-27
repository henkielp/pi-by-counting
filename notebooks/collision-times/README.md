# Collision Times

*Pi by Counting*

**Paul Henkiel**

My Mathematica notebook · January and February 2019

- [Read the PDF](https://henkielp.github.io/pi-by-counting/notebooks/collision-times/Collision%20Times.pdf)
- [Download the original Mathematica notebook](https://henkielp.github.io/pi-by-counting/notebooks/collision-times/Collision%20Times.nb)
- [View the notebook source on GitHub](./Collision%20Times.nb)

I exported the PDF on December 26, 2026.

I calculated the time of the tenth collision twice.

Take a look at `collisionTime10` near the beginning of my notebook.

How would you like to work out the time of the 157th collision that way?

I learned how to estimate π by counting Mandelbrot iterations from Dr. Holly Krieger and Brady Haran in two Numberphile videos, [Pi and the Mandelbrot Set](https://www.youtube.com/watch?v=d0vY0CKYhPY) and [Pi and Mandelbrot (extra footage)](https://www.youtube.com/watch?v=r8Ksuc7T-VQ). An awful lot of the counting on my calculator took place in the vicinity of 0.5.

Then I saw Grant Sanderson’s 3Blue1Brown video [The most unexpected answer to a counting puzzle](https://www.youtube.com/watch?v=HEfHFsfGXjs). Here was another way of estimating π by counting.

What could I look at in the billiard ball problem that behaved the way the numbers on my calculator did?

[Listen to the collisions](https://www.youtube.com/watch?v=jsYwFizhncE&t=48s) in Grant’s second video, *Why do colliding blocks compute pi?*

When do most of them occur?

## When does the little ball hit the wall?

Let’s put a 1 kg ball at rest one meter from a wall. Have a 4 kg ball approach it at one meter per second. Treat the balls as point masses on a frictionless track and assume the collisions are elastic. Start the clock when the two balls first collide.

How fast is the little ball moving just after the collision? From conservation of momentum and kinetic energy I get 1.6 meters per second.

How long does it take to get to the wall? Divide one meter by 1.6 meters per second. I get **0.625 seconds**. That’s the time of the second collision. I count the collisions with the wall, too.

Call the mass of the little ball $m$ and that of the big ball $M$. Look at `collisionTime2` in my notebook. For the distance and speed I chose, the time in seconds is

$$
t_2=\frac{m+M}{2M}=\frac{1+4}{2(4)}=\frac{5}{8}.
$$

Now let’s do the same problem with a beam of light.

## Where did the beam of light come from?

On February 3, 2019, Grant put out his third video, [How colliding blocks act like a beam of light...to compute pi.](https://www.youtube.com/watch?v=brU5yLm9DZM) Grant used one point to keep track of the positions of both balls. Unfold the reflected path and you get a straight line. Each time the point crosses a mirror, there’s a collision.

On March 18, 2019, I photographed two pages of my notes. Take a look at the [first photograph in *The Unfolding*](https://henkielp.github.io/pi-by-counting/#unfolding/photos). I used the same two masses, 1 kg and 4 kg.

Follow the red line from right to left. There are six crossings. See the 1.25 I wrote between the first two? Where did I get that number?

Go to *Collision times by beam of light method* in my notebook. The first two numbers in `Out[17]` are 2 and 0.75. Those are the positions of the first two crossings in my drawing. Subtract the initial position from the final position. I get $0.75-2=-1.25$.

The minus sign tells me which way the point went. How far did it go? 1.25 units.

At the first collision the big ball is one meter from the wall. In the drawing I multiply that distance and the incoming speed by $\sqrt{4}=2$. That puts the first crossing at 2 and gives the point a speed of 2 scaled units per second. How long did it take to go from the first crossing to the second?

$$
\frac{2-0.75}{2}=\frac{1.25}{2}=0.625\text{ seconds}.
$$

Same answer. Suppose I want the time of the sixth collision. Do I have to work out what happens to the velocities of the two balls at each of the first five collisions?

Look at the last number in `Out[17]`. The point is now at about $-2.65909$. The exact value is $-117/44$. How long did it take the point to get there?

$$
t_6=\frac{2-(-117/44)}{2}=\frac{205}{88}\text{ seconds}
\approx 2.32954545\text{ seconds}.
$$

Compare that with the last number in `Out[21]`. There I added up the five time intervals.

## When does the *n*th collision occur?

Let $L$ be the initial distance of the little ball from the wall and $V$ the initial speed of the big ball. In the drawing I multiply the distance of each ball from the wall by the square root of its mass. I plot the result for the big ball horizontally and the little ball vertically.

When the two balls collide, they’re the same distance from the wall. Call that distance $d$.

The points representing collisions between the balls lie on a straight line through the origin. Call the angle it makes with the horizontal $\alpha$. What’s the slope of that line? Divide the vertical coordinate by the horizontal coordinate. The $d$ drops out.

$$
\tan\alpha=\frac{\sqrt{m}\,d}{\sqrt{M}\,d}=\sqrt{\frac{m}{M}}.
$$

When the little ball hits the wall, its distance from the wall is zero. Where’s the point now? On the horizontal axis. So $\alpha$ is the angle between successive mirrors in the unfolded drawing.

Call the horizontal coordinate of crossing $n$ in the unfolded drawing $w_n$. Put the origin where the mirrors meet. The red line is at a height $\sqrt{m}\,L$ and mirror $n$ makes an angle $n\alpha$ with the positive horizontal axis. So

$$
w_n=\sqrt{m}\,L\cot(n\alpha),\qquad w_1=\sqrt{M}\,L.
$$

The geometry tells me *where* the collisions occur. The point moves to the left at a speed of $\sqrt{M}\,V$. To find out *when* they occur, I divide the distance traveled by the speed.

$$
t_n=\frac{w_1-w_n}{\sqrt{M}\,V}
=\frac{L}{V}\left[1-\tan\alpha\cot(n\alpha)\right].
$$

Put in $n=1$. What time do you get?

Zero. That’s when I started the clock. I can keep going as long as $n\alpha < \pi$. A mirror at $\pi$ would be parallel to the red line.

Look at `collisionTimes` in `In[112]`. I used `Differences` to get the intervals between collisions, `Accumulate` to add them up as I went along and `Prepend` to put the zero at the beginning. My unit of time was $L/V$.

**Now go back to the tenth collision.** I put 10 in for $n$ and had Mathematica expand the trigonometric expression. Compare `Out[121]` with `collisionTime10`. For positive masses

$$
\sqrt{\frac{m}{M}}\sqrt{\frac{M}{m}}=1.
$$

What’s left? The expression I had for the tenth collision. I didn’t have to put in numbers for either mass.

## What about the 157th collision?

Let’s use the mass ratio in `Out[115]`. Make the big ball 10,000 times as massive as the little one. Keep $L$ at one meter and $V$ at one meter per second. I get 314 collisions. When does the 157th one occur?

**0.99999151 seconds** after the first.

Now add the mass ratio, 0.0001, to 0.25. Start at zero. Square it and add 0.2501. Do that 157 times. I get **0.50062945**. Both answers are rounded to eight decimal places.

Subtract the number on the calculator from the time in seconds. I get **0.49936206**. That’s how I pair the numbers in [The Bridge](https://henkielp.github.io/pi-by-counting/#bridge).

How close do I come to one half for the other collisions?

That’s where my next notebook comes in. On February 12 I plotted the two sets of numbers together and subtracted them. In my difference plot I put the starting zero alongside the first collision. So which number on the calculator did I subtract from the time of collision 157?

The result of iteration 156. That gives me **0.49946234**. See [*Compare Collision Times with Mandelbrot Iterations*](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/compare-collision-times) for both calculations.

## When did I do this?

The dates come from Mathematica’s [`CellChangeTimes`](https://reference.wolfram.com/language/ref/CellChangeTimes.html). I’ve converted the times from GMT to Arizona time. The entries in *Collision Times.nb* fall on five days, beginning January 26, 2019.

I can go back another ten days if I open a different notebook.

**January 16.** In *Configuration space graph.nb* I started the clock one second before the first collision. Look at `In[5]` and `In[6]`. For a mass ratio of 1 to 10, the first three collisions occur at $1$, $31/20$ and $51/29$ seconds.

What happens if I start the clock at the first collision? Subtract one second from each of those numbers. I get $0$, $11/20$ and $22/29$. Now look at the first three numbers in `In[56]` in *Collision Times.nb*.

**January 26.** The first recorded edit of the title *Collision Times* began at 12:38 p.m. The cells for `collisionTime1` through `collisionTime10` have their first entries that afternoon.

Go to the other end of the list in `In[56]`. How long did it take to get to the tenth collision?

$$
t_{10}=\frac{200651}{40100}\text{ seconds}\approx 5.003765586\text{ seconds}.
$$

You’ll find the decimal in `Out[55]`, the fraction in `In[56]` and the ten times plotted in `Out[57]`. All the entries for those three cells are dated January 26.

I tried fitting a tangent function to the ten times. See `FindFit` in `In[76]`. In a separate calculation, `In[85]`, I plotted a tangent approximation.

**February 3.** I went back to `collisionTime10`. I also had Mathematica factor the denominators for collisions 6, 8 and 10. See `In[91]` through `In[93]`.

**February 11.** By that evening I had a general expression for the time of the *n*th collision.

The first entry for the heading *Collision times by beam of light method* is at 5:19 p.m. All three recorded editing intervals for `collisionTimes` in `In[112]` are that evening. The first began at 5:40 p.m. and the last ended at 6:49 p.m.

I compared the collision times with the tangent approximation for mass ratios of 1 to 100 and 1 to 10,000. See `Out[114]` and `Out[115]` in that section. The last entry for `Out[121]`, my check of the tenth collision, is at 6:50 p.m.

The entry at 7:41 p.m. is for the note just below the beam of light heading. The wording matches a comment by 3Blue1Brown correcting the count in the third video. The “I” in “where I say” is Grant Sanderson. He explains [why the count needs correcting](https://www.3blue1brown.com/lessons/clacks-via-light/) in his written lesson.

**February 17.** I used `Ceiling` in the function I called `pieDigits`. See `In[9]` in the beam of light section. The earlier definition of `collisionTimes` in this notebook still uses `Floor`.

**February 24.** The last calculation in the notebook is for two balls of equal mass. The last entry for `Out[3]` is at 7:43 a.m. About seven minutes later, at 7:50 a.m., the recorded edit of `collisionTimes` in my comparison notebook began. That definition uses `Ceiling`.

Mathematica kept the editing times. It didn’t keep a copy of what I had written at each edit. For example, I can tell you what answer I got for the tenth collision on January 26. I can’t tell you from those dates what I changed in `collisionTime10` on February 3. The entries for February 11 tell me I had the general expression written down by then. When did I first think of it? The notebook can’t tell me that.

I can check the numbers. The 31 collision times in `Out[114]` agree with the ones in both `Out[18]` and `Out[19]` in my comparison notebook. All 314 in `Out[115]` agree with the ones in `Out[20]` there, to the precision saved in the plots.

I’ve left the notebook as I found it, including a likely error in `In[116]`.

<details>
<summary>How to repeat the calculation and a few things to watch for</summary>

This copy was saved with Mathematica 11.3 for Windows. Work on a copy if you want to try the calculations. Some input numbers occur more than once. Look for the heading *Collision times by beam of light method* and evaluate the definition of `collisionTimes` in `In[112]`. Then try

```mathematica
collisionTimes[1, 4] // N
N[collisionTimes[1, 10000][[157]], 12]
```

**How many collisions?** Try two balls of equal mass. The balls collide, the ball nearest the wall hits the wall and the balls collide again. Three collisions. Why does the last calculation in my notebook give 4?

For equal masses $\alpha=\pi/4$. After four angles of $\pi/4$ I’m at $\pi$. Remember the mirror parallel to the red line? I’ve counted a crossing that never takes place. The number of collisions is

$$
n_{\max}=\left\lceil\frac{\pi}{\alpha}\right\rceil-1.
$$

My original `Floor` gives one too many whenever $\pi/\alpha$ is an integer. Both rules give the same count for the two February 11 plots.

**How good is the approximation?** Let $r=\sqrt{m/M}$. When the mass ratio $m/M$ is small, I can approximate $\arctan r$ by $r$. Make that substitution in the argument of the cotangent. In units of $L/V$ I get

$$
\frac{t_n}{L/V}\approx 1+r\tan\left(nr-\frac{\pi}{2}\right).
$$

This works particularly well near the middle of the count. Try collision 157 again with the 1 kg and 10,000 kg balls. I get 0.99999204 seconds. That’s within a millionth of a second of the answer I got earlier.

How about the last collision? Go back to the 1 kg and 10 kg balls. For the tenth collision I got a little over 5 seconds. What does the approximation give me? Look at the last number in `Out[87]`.

**−14.28559646 seconds.**

What happened? $10\arctan(1/\sqrt{10})$ is a little less than $\pi$. But $10/\sqrt{10}$ is a little greater than $\pi$. I’ve gone past a pole of the cotangent.

**Where are the last few points?** The plot range in `Out[114]` leaves the last two points of each curve out of view. In `Out[115]` the last point of the approximation is above the top of the graph. The numbers are in the saved plots. To see them all, put `PlotRange -> All` in the outer `Show` in each calculation.

**A likely error in `In[116]`.** I varied $M$ from 10 through 1,000 with $m=1$. I left the factor in front of the tangent at $\sqrt{1/10000}$. To make the same comparison as in the preceding two plots, that factor should be $1/\sqrt{M}$. Also, `ListPlot` numbered the points starting at 1. The first point is for $M=10$.

You can use this checksum to see if your copy of the notebook is identical to mine. It can’t tell you when I wrote it.

**SHA-256 checksum of the notebook**

```text
1b45d07bb825e0fc1aa61f6c99340ffc0bb2f4eb12fe548b2d62bcc2a7ec6f78
```

</details>

## A historical note

Gregory Galperin described the billiard counting method in [a short article in Russian](https://www.mathnet.ru/eng/mp83) in 2001 and in [*Playing Pool with π*](https://doi.org/10.1070/RD2003v008n04ABEH000252) in 2003.

I was working on individual collision times in January 2019. Grant Sanderson’s third video gave me a way to picture the problem. I independently worked out the general expression for the time of the *n*th collision in February 2019. I didn’t publish it then.

While we were getting this notebook ready for GitHub in December 2026, ChatGPT found a [commit in Grant’s Manim repository dated January 5, 2019](https://github.com/3b1b/manim/commit/e957517d7dd756e727c8102f8cdf3d2e6e0b804e). Here’s what Grant wrote.

> Added sound to collision animation

When do you play each clack?

Take a look at [Grant’s `get_clack_data`](https://github.com/3b1b/manim/blob/e957517d7dd756e727c8102f8cdf3d2e6e0b804e/active_projects/clacks.py#L155-L173). He calculated where the point crossed each mirror and divided the distance traveled by its speed. He started his clock at the beginning of the animation. Subtract the time of his first clack from the time of his *n*th clack. You get my expression for $t_n$.

Grant wanted to know when to play a sound. I wanted to compare the collision times with the numbers I was getting on my calculator.

X. M. Aretxabaleta and colleagues gave the time of collision $n$ as a sum of intervals in [equation (14) of their 2017 preprint](https://arxiv.org/pdf/1712.06698v1#page=8). In [equation (70)](https://arxiv.org/pdf/1712.06698v1#page=21) they used a tangent function to approximate the time, counting from the middle of the run.

On March 12, 2019, I added up their intervals for a mass ratio of 1 to 100. I had 31 collisions and 30 intervals. All 30 times after the first collision agreed with mine to 12 decimal places. See [my account of that calculation](https://github.com/henkielp/pi-by-counting/blob/main/HISTORY.md#march-2019-two-pages-of-my-notes).

Aretxabaleta and colleagues give the time of the *n*th collision directly in [equation (33) of their February 8, 2020 preprint](https://arxiv.org/pdf/1712.06698v2#page=13). They published it that year in [*The Dynamics of Digits*](https://www.mdpi.com/2227-7390/8/4/509), also in equation (33). Their angle $\beta$ is the angle I call $\alpha$. Write it that way and you’ll see we got the same expression.

[The Unfolding](https://henkielp.github.io/pi-by-counting/#unfolding) · [Two Machines, One Number](https://henkielp.github.io/pi-by-counting/#correspondence) · [References and original records](https://github.com/henkielp/pi-by-counting/blob/main/REFERENCES.md)

---

I wrote the Mathematica notebook in 2019. Claude (Anthropic) and ChatGPT (OpenAI) helped me develop *Pi by Counting* in 2026. ChatGPT helped me write this README and used Python to check the calculations and the saved plots.
