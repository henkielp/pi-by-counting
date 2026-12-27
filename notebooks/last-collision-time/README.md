# Last Collision Time

*Pi by Counting*

**Paul Henkiel**

My Mathematica notebook, *Last collision time.nb* · February 2019

- [Read the PDF](https://henkielp.github.io/pi-by-counting/notebooks/last-collision-time/Last%20collision%20time.pdf)
- [Download the original Mathematica notebook](https://henkielp.github.io/pi-by-counting/notebooks/last-collision-time/Last%20collision%20time.nb)
- [View the notebook source on GitHub](./Last%20collision%20time.nb)

I exported the PDF on December 26, 2026. Mathematica printed dots in place of the input and output numbers. The cell numbers I refer to below are those in my original notebook.

I had worked out an expression for the time of the nth collision. I also knew how many collisions there would be.

So I had another question.

When does the last collision occur?

Put a 1 kg ball at rest one meter from a wall. Have a 10,000 kg ball approach it at one meter per second. Treat the balls as point masses on a frictionless track. The collisions are elastic. Start the clock when the two balls first collide. Count that collision and all the others, including the ones with the wall.

How many collisions will there be?

**314.**

Two seconds after the first collision, how many have I counted?

**313.**

## Why did I have to wait so long for collision number 314?

Take a look at the last three points in `Out[58]`. I plotted the time of each collision against the collision number.

| Collision | What collided? | Time (s) |
| ---: | --- | ---: |
| 312 | Little ball and wall | 1.460828 |
| 313 | Little ball and big ball | 1.854882 |
| 314 | Little ball and wall | 6.891656 |

Where was the little ball just after collision 313? Which way was it going? How fast?

We worked this out while getting the notebook ready for GitHub. The little ball was about 85 centimeters from the wall and was headed toward it at about 17 centimeters per second.

How long will it take to get there?

$$
\frac{85\text{ cm}}{17\text{ cm/s}}=5\text{ s}.
$$

Using the unrounded distance and speed, I get 5.036774 seconds to six decimal places. Add that to the time of collision 313.

$$
1.854882+5.036774=6.891656\text{ seconds}.
$$

Now make the big ball 100 times as massive. I get **3,141 collisions**. When does the last one occur?

**2.684350 seconds.**

I can count all 3,141 collisions in less time than I waited for that little ball to get to the wall.

## What happens when the exponent is 31?

Make the big ball $100^N$ times as massive as the little one. Look at `In[107]`. I let the exponent go from 0 through 40. I called it $i$ in my table.

The first entry in `Out[107]` is for two balls of equal mass. The third and fourth are the two times we just calculated. Since I started at zero, where do I look for 31?

The 32nd entry.

Now look at `Out[108]`. See the point way up there by itself?

| Exponent $N$ | Time of the last collision (s) |
| ---: | ---: |
| 30 | 2.988529 |
| **31** | **35.671693** |
| 32 | 4.467169 |

Go to [The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack) and try $N=31$.

When did the next to last collision occur? We calculated that separately in December 2026. I get 1.971967 seconds.

How much longer do I have to wait?

**33.7 seconds.**

What’s so special about 31?

## What do the remaining digits of π have to do with it?

Go back to the 314 collisions. Multiply π by 100.

$$
100\pi=314.1592653589793\ldots
$$

I got the 314 by counting collisions. What am I going to do with the $0.1592653589793\ldots$?

Let’s try the same thing for $N=31$. How many collisions do I get?

**31415926535897932384626433832795** collisions.

Did I have Mathematica work out the time of every one of those collisions? Look at `In[105]`. I put the expression for the number of collisions right into my expression for the time of the nth collision.

The count gives me the first 32 digits of π, counting the 3. Take the digits I haven’t counted yet and put a decimal point in front of them.

$$
0.02884197169399375\ldots
$$

Call that number $f$. For the distance and speed I chose, here’s my large-$N$ estimate of the time in seconds.

$$
t_{\mathrm{last}}\approx 1+\frac{1}{f}.
$$

Try it.

$$
1+\frac{1}{0.02884197169399375\ldots}
=35.67169341298\ldots
$$

There’s that 35.67 again.

Starting at the decimal point in π, how far do I have to go before I come to the first zero?

Take another look at the number of collisions. Do you see a zero anywhere in that number?

I have to go to the **32nd decimal place**.

Now look at what happens to that zero.

| $N$ | Last digit I counted | Digits left over, with a decimal point |
| ---: | :---: | :--- |
| 30 | 9 | 0.5028841971… |
| 31 | 5 | 0.0288419716… |
| 32 | 0 | 0.2884197169… |

At 31 the zero is the first digit I haven’t counted. At 32 I’ve counted it.

Go back to the table of times. Subtract one second from each of the last two times. I get about 34.67 seconds and 3.467 seconds.

The fraction got ten times as large. What happened to its reciprocal?

<details>
<summary>Where did the 1 and the reciprocal come from?</summary>

Suppose I took the little ball out of the way just as the two balls were about to collide. How long would it take the big ball to get to the wall?

One second.

Call the initial distance of the little ball from the wall $L$ and the initial speed of the big ball $V$. My unit of time is $L/V$. For the distance and speed I chose, that’s one second.

In [*Collision Times.nb*](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/collision-times) I worked out the time of collision $n$. Call the masses of the little ball and the big ball $m$ and $M$. Let

$$
s=\sqrt{\frac{m}{M}}=10^{-N},\qquad \alpha=\arctan s.
$$

I get

$$
\frac{t_n}{L/V}=1-s\cot(n\alpha).
$$

How many collisions are there? Each collision takes me through another angle $\alpha$ in [the unfolded drawing](https://henkielp.github.io/pi-by-counting/#unfolding). I want the largest whole number $C$ for which $C\alpha<\pi$.

$$
C=\left\lceil\frac{\pi}{\alpha}\right\rceil-1.
$$

Put $C$ in for $n$. That’s what I did in `collisionTimeLast` in `In[105]`. I used $1+s\tan(C\alpha-\pi/2)$ for the time in units of $L/V$.

How much of the half turn do I have left? Call that angle $\delta$.

$$
\delta=\pi-C\alpha,\qquad
\frac{t_{\mathrm{last}}}{L/V}=1+s\cot\delta.
$$

We checked the counts for all 41 mass ratios in `In[107]`. In each case, $C=\lfloor 10^N\pi\rfloor$. What’s left when I subtract the count from $10^N\pi$?

$$
f=10^N\pi-C.
$$

Multiply both sides by $s$. I get $sf=\pi-Cs$. If I replace $\arctan s$ by $s$, that’s just my estimate of the angle left over.

For a small angle in radians, $\cot\delta\approx 1/\delta$. So

$$
\frac{t_{\mathrm{last}}}{L/V}
\approx 1+\frac{s}{sf}
=1+\frac{1}{f}.
$$

Take a look at `approxCollisionTimeLast` in `In[152]`. I used `IntegerPart` to get the whole number part of $10^N\pi$. Multiply the numerator and denominator of my expression by $-10^N$. What do you get?

$$
\frac{f+1}{f}=1+\frac{1}{f}.
$$

Look at `Out[196]`. Mathematica gave me

$$
1+\frac{1}{1+10^N\pi-\lceil 10^N\pi\rceil}.
$$

For a whole number $N$, $10^N\pi$ can’t be an integer. Subtracting its ceiling and adding 1 leaves exactly its fractional part. The approximation came in when I estimated the time.

What did I leave out when I replaced $\arctan s$ by $s$? In the examples where the count gives the leading digits, I can write the angle left over as

$$
\delta=sf+C(s-\arctan s).
$$

I kept the first term. If $f$ is very small, the second term can be appreciable compared with the first.

</details>

## How good is my approximation?

I wrote “For N >>1” just above `Out[196]`. How good is the estimate if I go ahead and use it for $N=1$?

| $N$ | From the collision clock (s) | From $1+1/f$ (s) |
| ---: | ---: | ---: |
| 1 | 2.926375 | 3.404271 |
| 2 | 6.891656 | 7.278829 |
| 3 | 2.684350 | 2.687326 |
| 31 | 35.671693 | 35.671693 |

For 314 collisions I’m off by nearly four tenths of a second. What about the last row?

Starting at the decimal point and reading from left to right, where do the two unrounded numbers first differ?

**At the 28th decimal place.**

That’s using `collisionTimeLast`. When I look at the two numbers I actually subtracted on February 25, 2019, I have to go to the 29th decimal place.

Did I really do any better?

I made a mistake in one of the numbers I used for that subtraction. I’ve left the original calculation in the notebook. I still get 35.67 seconds.

<details>
<summary>What did I do with that zero?</summary>

Compare `Out[109]` with what I typed in `In[84]` and `In[113]`. Look at the two collision counts, one under the other.

```text
31415926535897932384626433832795
314159265358979323846264338327950
```

The first one is for $N=31$. The second one is for $N=32$.

I put an extra zero on the end of the count and an extra zero on the end of the denominator inside `ArcTan`. I used the count and angle for $N=32$ and left the factor in front of the tangent at $10^{-31}$.

How did I still manage to get 35.67 seconds?

Take the time for $N=32$. Subtract 1, multiply by 10 and add the 1 back.

$$
1+10(4.467169341298\ldots-1)=35.67169341298\ldots
$$

That’s what I calculated in `In[113]`.

Here are the three numbers, cut off after 30 decimal places. I’ve put a space after the first 27 so you can see where they differ.

```text
Collision clock   35.671693412980043312080060938 554
Out[113]          35.671693412980043312080060938 679
My estimate       35.671693412980043312080060938 680
```

On February 25 I subtracted my estimate from the number in `Out[113]`. Look at the very last answer in the notebook, `Out[2]`.

| Time used in the subtraction | Time minus estimate (s) |
| --- | ---: |
| `Out[113]` | $-1.258864\times10^{-30}$ |
| `collisionTimeLast[1, 100^31]` | $-1.258864\times10^{-28}$ |

The error in my estimate is about 100 times as large as the difference I saved.

The definition of `collisionTimeLast` and the table and plot at the beginning of the notebook are correct. We found the extra zeros while checking the notebook in December 2026.

</details>

I use the collision clock itself if $N$ is small or the remaining fraction is very close to zero. I also check that the count gives me the leading digits of π before I use the digits left over.

## When did I do this?

As I recall, I worked out the estimate first and then went looking for an example that would show what it meant.

I chose $N=31$ because of the unusually long wait for the last collision.

How much of that can I tell you from the notebook?

The dates come from Mathematica’s [`CellChangeTimes`](https://reference.wolfram.com/language/ref/CellChangeTimes.html). I’ve converted the times from GMT to Arizona time.

**February 3, 2019.** The first recorded edit of the cell containing `collisionTimeLast` began at 3:58 p.m. The first entries for `In[107]` and `In[108]`, the table and the plot, are at 4:06 and 4:07 p.m. I went back to all three cells. I can’t tell you exactly what was in them that afternoon.

That evening I wrote that most of the collisions occur at $t=1$ in units of $L/v_0$. I should have said *near* $t=1$. Go back to the 314 collisions. How many occurred between 0.9 and 1.1 seconds? I get 295. How many occurred at exactly one second?

None.

**February 17.** There’s a histogram below the section headed *For i = 31*. Look for the `In[46]` that begins with `Histogram`. I used 41 mass ratios.

Put the pointer over each of the five bars you can see in Mathematica. Add up the numbers.

$$
23+7+6+1+3=40.
$$

Where’s the other one?

The horizontal plot range ends at 11.25. Open the notebook as a text file and search for `RectangleBox[{35., 0}, {36., 1.}`. There’s the missing bar. One time between 35 and 36 seconds.

We checked all 41 times. Only $N=31$ gives me a time in that interval.

The last entry for that histogram, `Out[46]`, is at 7:55 p.m. on February 17. That’s good evidence the long wait was already in my calculations a week before I worked through the example in detail.

Now go back to the plot in `Out[108]`. Just below it I wrote

> When the exponent i is 2, 31, ..., ? the last collision time will be larger than average.

The first recorded edit of that text cell began at 8:19 p.m. on February 17. Mathematica recorded two editing intervals for that cell that evening and six more on February 24.

Was the 31 in that sentence on February 17? Mathematica tells me when I edited the cell. It doesn’t tell me which words or numbers I put in it each time.

**February 24.** That morning I worked through the examples for $i=2$ and $i=31$. Look at `In[76]`. At 9:37 a.m. I was using that long collision count ending in 5. The last recorded edit of the definition of `collisionTimeLast` ended at 10:00 a.m.

When did I try my estimate for 31?

Look at `In[153]`. I put 31 into `approxCollisionTimeLast`, the function I defined in `In[152]`. The last entry for `Out[153]` is at 11:22 a.m. There’s that $35.67169341298\ldots$ again.

That afternoon I asked Mathematica to simplify another form of the same estimate. The last entry for `Out[196]` is at 4:40 p.m. I added “For N >>1” at 4:47 p.m.

**February 25.** I evaluated the simplified expression for $N=31$ at 9:37 a.m. The last entry in the notebook’s editing history is for `Out[2]`, the subtraction at 9:39 a.m.

There’s a difference between calculating all 41 times and picking one of them to illustrate an idea.

Did I work out the estimate before I picked 31 for my example? That’s how I remember it. I can’t settle that question from the dates in the notebook.

**March 1.** In a separate notebook, `Compare approx to exact  last collision time.nb`, I wrote

> The last collision time depends on the N+2 digit of Pi.

I was counting the 3 as digit 1. For $N=31$, digit 33 is that zero. Take a look at `Out[50]` in the March 1 notebook. There’s the $0.0288419716\ldots$ again. The whole fraction enters the estimate.

<details>
<summary>How to repeat the calculation and a few things to watch for</summary>

Work on a copy. I used Mathematica 11.3 for Windows. The cell numbers refer to the saved notebook. Some of them occur more than once.

Evaluate the definition of `collisionTimeLast` in `In[105]` and the definition of `collisionTime` in `In[24]`. Try these one at a time.

```mathematica
N[Table[collisionTime[n, 1, 10000], {n, 312, 314}], 12]

N[Table[collisionTimeLast[1, 100^i], {i, 30, 32}], 12]

Histogram[Table[collisionTimeLast[1, 100^i], {i, 0, 40}], {2, 36, 1},
 PlotRange -> All]
```

Now you can see the missing bar.

Here’s a way to do the subtraction without typing in either of those long numbers.

```mathematica
Module[{t, f, estimate},
  t = collisionTimeLast[1, 100^31];
  f = FractionalPart[N[10^31 Pi, 150]];
  estimate = 1 + 1/f;
  {N[t, 36], N[estimate, 36], N[t - estimate, 12]}
]
```

Give Mathematica the integers 1 and `100^31`. If I use machine precision, I run out of significant figures before I get to the part of π I want to look at.

The function `nMax` in `In[149]` takes the integer part of $10^i\pi$. For the exact count I use the angle and `Ceiling` as in `In[105]`.

The plots in `Out[172]`, `Out[192]` and `Out[193]` go through exponent 999. I used my approximation for those. The first two have a logarithmic vertical scale. In the last one I restricted the vertical scale to the interval from 1 to 4.

Mathematica recorded 13 editing intervals for `In[105]`. Seven were on February 3, five on February 17 and one on February 24. Of the 97 cells, 94 have recorded editing times. The three without them are `In[45]`, `In[6]` and `In[143]`. There are no recorded cell changes after February 25, 2019.

You can use this checksum to see if your copy of the notebook is identical to mine. It can’t tell you when I wrote it.

**SHA-256 checksum of the notebook**

```text
77c0cd0f9bffd9eb53a45888c2c75e30e72e740f42723866f5873febd093a438
```

</details>

## A historical note

Gregory Galperin described the billiard counting method in [a short article in Russian](https://www.mathnet.ru/eng/mp83) in 2001 and in [*Playing Pool with π*](https://rcd.ics.org.ru/RD2003v008n04ABEH000252/) in 2003.

I learned about the billiard problem from Grant Sanderson’s 3Blue1Brown videos. In [his third video](https://www.3blue1brown.com/lessons/clacks-via-light/), dated February 3, 2019, Grant showed how to turn the motion of two colliding blocks into the motion of one point along a straight line.

Grant also pointed out a correction to the formula for the number of collisions. I saved part of his explanation in [*Collision Times.nb*](https://github.com/henkielp/pi-by-counting/blob/main/notebooks/collision-times/Collision%20Times.nb#L3418-L3426) in a text cell dated February 11, 2019. Try two balls of equal mass. How many collisions do you get?

When do you play the sound of each collision? Grant had already done that calculation in [his animation code of January 5, 2019](https://github.com/3b1b/manim/blob/e957517d7dd756e727c8102f8cdf3d2e6e0b804e/active_projects/clacks.py#L155-L173). He divided the distance the point traveled by its speed. I started my clock at the first collision.

I independently worked out my expression for the collision times in February 2019. I didn’t publish it then. I wanted to [compare those times with the numbers I was getting on my calculator](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/compare-collision-times).

X. M. Aretxabaleta and colleagues gave the time of collision $n$ as a sum of intervals in [equation (14) of their 2017 preprint](https://arxiv.org/pdf/1712.06698v1#page=8). They gave a tangent approximation near the middle of the run in [equation (70)](https://arxiv.org/pdf/1712.06698v1#page=21). I got the notation for an arbitrary base $b$ from that paper. In this notebook I used base 10.

In their [February 8, 2020 revision](https://arxiv.org/pdf/1712.06698v2#page=13) and in [*The Dynamics of Digits*](https://www.mdpi.com/2227-7390/8/4/509), equation (33) gives the time of collision $n$ and equation (37) gives the time from the first collision to the last. Just below equation (37) they explain how the last interval can get arbitrarily long.

They also showed that the next to last collision occurs no later than $2L/V$. For the distance and speed I used, that’s two seconds.

Remember the 313 collisions?

On October 18, 2023, I went back over the calculation. You can see [pages 6, 8 and 9 of my handwritten notes](https://henkielp.github.io/pi-by-counting/#last-clack/notes).

In 2026 we turned the question around. Suppose I tell you how many collisions there were, give you the mass ratio and let you read my stopwatch.

How many more digits of π can you tell me?

[The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack) · [Two Machines, One Number](https://henkielp.github.io/pi-by-counting/#correspondence) · [References and original records](https://github.com/henkielp/pi-by-counting/blob/main/REFERENCES.md)

---

I wrote the Mathematica notebook in 2019. Claude (Anthropic) and ChatGPT (OpenAI) helped me develop *Pi by Counting* in 2026. ChatGPT helped me write this README and used Python to check the calculations and the saved plots.
