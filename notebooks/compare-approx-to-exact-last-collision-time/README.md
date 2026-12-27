# How Good Is My Approximation?

*Pi by Counting*

**Paul Henkiel**

My Mathematica notebook, `Compare approx to exact  last collision time.nb` · March 1, 2019

- [Read the PDF](https://henkielp.github.io/pi-by-counting/notebooks/compare-approx-to-exact-last-collision-time/Compare%20approx%20to%20exact%20%20last%20collision%20time.pdf)
- [Download the original Mathematica notebook](https://henkielp.github.io/pi-by-counting/notebooks/compare-approx-to-exact-last-collision-time/Compare%20approx%20to%20exact%20%20last%20collision%20time.nb)
- [View the notebook source on GitHub](./Compare%20approx%20to%20exact%20%20last%20collision%20time.nb)

I exported the PDF on December 26, 2026. Mathematica printed dots in place of the input and output numbers. The cell numbers I refer to below are those in my original notebook.

When does the last collision occur?

I have two answers.

```text
35.67169341298004 seconds
35.67169341298004 seconds
```

I got one of them by putting the number of collisions into my expression for the time of the nth collision. I estimated the other one from the digits of π I hadn’t counted yet.

**Which one is the approximation?**

Take a look at the 32nd entry in `Out[17]` and the 32nd entry in `Out[18]`. Those are the numbers Mathematica saved.

Why did I go all the way down to the 32nd entry?

## What was I comparing?

Put a 1 kg ball at rest one meter from a wall. Have a second ball approach it at one meter per second. Treat the balls as point masses on a frictionless track. All the collisions are elastic.

Start the clock when the two balls first collide. Count that collision and all the others, including the ones with the wall.

Make the second ball $100^N$ times as massive as the first. In my tables I called the exponent $i$. I started with two balls of equal mass, $i=0$, and went up to $i=40$. I used $N=31$ for the two times I just gave you.

Since I started at zero, that puts 31 in the 32nd position.

Let’s start with a smaller number. Try $N=3$. The big ball has a mass of a million kilograms.

Wait a minute.

A million kilograms? That’s 1,000 metric tons.

What happens when I let $N=31$?

I have a 1 kg ball colliding with a ball having a mass of $10^{62}$ kg.

Well, it’s the ratio of the masses that’s important. Let’s make the little ball considerably less massive.

How about the [mass of an electron](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)? That’s about $9.11\times10^{-31}$ kg.

How massive would the big ball have to be?

$$
10^{62}\left(9.11\times10^{-31}\text{ kg}\right)
=9.11\times10^{31}\text{ kg}.
$$

**About 46 times the [mass of the Sun](https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html).**

I think I should point out that I’m doing a mathematics problem here.

Now how long do I have to wait for the last collision?

**The same 35.67 seconds.**

I changed both masses by the same factor. I didn’t change the distance or the speed.

Let’s go back to the 1 kg ball and the 1,000,000 kg ball. How many collisions do I get?

**3,141.**

Now multiply π by 1,000.

$$
1000\pi=3141.592653589793\ldots
$$

There’s the 3141. Subtract it. What do I have left?

$$
f=0.592653589793\ldots
$$

In [*Last collision time.nb*](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/last-collision-time) I worked out an approximation for the time of the last collision. Look at `Out[196]` in that notebook. I wrote “For N >>1” just above it.

For the distance and speed I chose, take the reciprocal of $f$ and add 1. That gives me my estimate in seconds.

$$
1+\frac{1}{0.592653589793\ldots}=2.687326\ldots
$$

What do I get if I calculate the time of collision number 3,141?

**2.684350 seconds**, to six decimal places.

I’m off by about three thousandths of a second.

## What did I write on March 1, 2019?

There’s one paragraph in this notebook. Here it is in its entirety.

> The last collision time depends on the N+2 digit of Pi. For N >= 3 (mass ratio of 1 million) the approx is very good {actual= 2.68435, approx=2.68733}. Only gets better for larger N.

I was counting the 3 in π as digit 1. I got the first four digits by counting collisions. The fifth digit is 5.

Suppose I tell you the first digit I haven’t counted is a 5. Can you tell me when the last collision occurs?

| $N$ | Digits left over, with a decimal point | Time from the collision clock (s) |
| ---: | ---: | ---: |
| 3 | 0.5926535897… | 2.684350 |
| 7 | 0.5358979323… | 2.866027 |
| 30 | 0.5028841971… | 2.988529 |

I can tell you something. If the first digit is 5, the fraction is between 0.5 and 0.6. Take the reciprocal and add 1. My estimate is between $2\tfrac{2}{3}$ and 3 seconds.

How close to three seconds? That depends on the rest of the digits.

Now go back to the last row. Make the big ball 100 times as massive. I get one more digit by counting collisions. Which one?

The 5.

What’s the first digit I haven’t counted?

**Zero.**

## How did I get a negative number?

Look at `In[49]`. I wanted the fractional part of $10^{31}\pi$.

```mathematica
FractionalPart[Pi 10^31] // N
```

Here’s the answer I got.

$$
-4.503599627370496\times10^{15}
$$

I was looking for a number between zero and one!

How many digits are there to the left of the decimal point in $10^{31}\pi$? Thirty-two. At [machine precision](https://reference.wolfram.com/language/ref/N.html) I can keep about 16 significant figures. I’ve run out of digits before I even get to the decimal point.

Here’s something we checked in 2026. How far apart are two consecutive machine numbers that size? They’re $2^{52}$ apart. Take another look at the number in `Out[49]`. I got exactly $-2^{52}$.

Look at `In[50]`. This time I asked Mathematica for 200 significant figures **before** taking the fractional part.

```mathematica
FractionalPart[N[Pi 10^31, 200]]
```

`Out[50]` begins with

$$
0.028841971693993751058209749445923\ldots
$$

There’s the zero. It’s the 33rd digit of π, counting the 3.

Take the reciprocal and add 1.

$$
1+\frac{1}{0.028841971693993751\ldots}
=35.67169341298004\ldots
$$

That’s the second number I gave you at the beginning, the one in `Out[18]`.

## Are the two numbers equal?

Look at `In[16]` and `In[10]`. I asked for 200 significant figures in both functions. Then look at `In[17]` and `In[18]`. I put `// N` at the end of both tables. I’d gone right back to machine precision.

Compare the saved numbers for $N=17$ through $N=40$. All 24 pairs agree to the last digit saved. Let’s go back to 31.

We used Python to repeat the calculation at higher precision while getting this notebook ready for GitHub in December 2026. Here are the two times cut off after 30 decimal places. I’ve left a space after the first 27.

```text
Collision clock   35.671693412980043312080060938 554
My estimate       35.671693412980043312080060938 680
```

I have to go to the **28th decimal place** to see a difference.

## How good is very good?

Take the difference between my estimate and the time given by the collision clock. Divide the absolute value of that difference by the time given by the clock and multiply by 100.

For $N=3$, I’m off by about 0.11086%.

We checked all 38 examples from $N=3$ through $N=40$. How many times was I off by more than that?

**None.** In every one of those examples I’m off by less than 0.111%.

I’ll stand by the first part of what I wrote.

## Does it get better every time?

Go back to the last sentence I wrote.

> Only gets better for larger N.

Subtract the time given by the collision clock from my estimate. Do the subtraction before rounding.

| $N$ | How far off was I? (s) |
| ---: | ---: |
| 3 | 0.00297582 |
| 4 | 0.00012197 |
| 5 | 0.00014871 |

I did better going from 3 to 4. I did a little worse going from 4 to 5.

We checked all 41 examples. The absolute error increased three times. It happened going from 4 to 5, from 30 to 31 and from 38 to 39.

How much worse did I do going from 30 to 31?

| $N$ | Estimate minus collision time (s) |
| ---: | ---: |
| 30 | $4.140880\times10^{-30}$ |
| 31 | $1.258864\times10^{-28}$ |

My error in seconds got about **30 times as large**.

What if I compare the percentage errors? I went through all 41 examples. The percentage went up only once, going from 30 to 31.

I chose 31 because I had to wait so long for the last collision. I could have used that same example to show what was wrong with my last sentence.

<details>
<summary>What does that zero have to do with the error?</summary>

Here’s something we worked out in December 2026 while getting this notebook ready for GitHub.

Call the masses of the little ball and the big ball $m$ and $M$. Call the initial distance of the little ball from the wall $L$ and the initial speed of the big ball $V$. My unit of time is $L/V$.

Look at `In[16]`. Let

$$
s=\sqrt{\frac{m}{M}}=10^{-N},\qquad \alpha=\arctan s.
$$

How many angles $\alpha$ can I go through in [the unfolded drawing](https://henkielp.github.io/pi-by-counting/#unfolding) before I get to a half turn? That’s the number of collisions, $C$.

$$
C=\left\lceil\frac{\pi}{\alpha}\right\rceil-1.
$$

What angle do I have left? Call it $\delta$.

$$
\delta=\pi-C\alpha,\qquad
\frac{t_{\mathrm{last}}}{L/V}=1+s\cot\delta.
$$

I used the equivalent expression $1+s\tan(C\alpha-\pi/2)$ in `collisionTimeLast`. I started my clock at the first collision.

For all 41 examples we checked, $C=\lfloor 10^N\pi\rfloor$. The fractional part of $10^N\pi$ is then $f=10^N\pi-C$. Multiply by $s$ and I get $sf=\pi-Cs$.

Add and subtract $Cs$ in my expression for $\delta$.

$$
\delta=sf+C(s-\arctan s).
$$

When I replaced $\arctan s$ by $s$, I kept the first term. Then I used the small angle approximation $\cot\delta\approx 1/\delta$. That gave me

$$
\frac{t_{\mathrm{last}}}{L/V}\approx 1+\frac{s}{sf}=1+\frac{1}{f}.
$$

That’s `approxLastCollisionTime` in `In[10]`. I wrote $1+10^N\pi-\lceil10^N\pi\rceil$ for $f$. Since $10^N\pi$ can’t be an integer, that gives me exactly its fractional part.

Look at the term I kept. What happens to it if the digits left over start with one or more zeros? The smaller $f$ is, the more important the term I left out can be in comparison.

Was my estimate ever too small?

For these examples $\arctan s<s$, so $\delta>sf$. Since $0<\delta\leq\pi/4$,

$$
\cot\delta<\frac{1}{\delta}<\frac{1}{sf}.
$$

Multiply by $s$ and add 1. My estimate was too large in all 41 cases.

</details>

## Where’s the point at 35.67 seconds?

Go back to `Out[108]` in [the February notebook](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/last-collision-time). See the point way up there by itself?

Now look at `Out[22]` in this notebook. Same 41 times. Where did that point go?

Look at the vertical scale.

Mathematica stopped a little above 8 seconds. The point is in the saved data. It’s outside the [plot range](https://reference.wolfram.com/language/ref/PlotRange.html) in all four graphs.

In `Out[22]`, `Out[21]` and `Out[24]` the horizontal coordinate is the position in the list. The point for $N=31$ is at $x=32$. In `Out[24]` I plotted the collision times in red and my approximations in blue.

In `Out[35]` I did something different. I plotted my estimate against the time given by the collision clock. If the two times were equal, where would the point be?

On the line $y=x$.

There’s one more thing to look for. How many pairs of numbers are there in `Out[33]`?

**40.** The way I used `Riffle` and `Partition`, I left off the pair for $N=40$. That pair is missing from `Out[35]` too.

Widen the plot range and I’ll see the point for 31. Widen it all I want and I’ll never see the one for 40. I have to put it in the list first.

<details>
<summary>How to see all 41 pairs and repeat the subtraction</summary>

Work on a copy. Evaluate the definitions in `In[16]` and `In[10]`. Here’s how I’d do the comparison now.

```mathematica
times = Table[collisionTimeLast[1, 100^i], {i, 0, 40}];
estimates = Table[approxLastCollisionTime[i], {i, 0, 40}];
pairs = Transpose[{times, estimates}];

Length[pairs]
ListPlot[pairs, PlotRange -> All, AxesLabel -> {"Clock", "Estimate"}]
```

Now you can see the point near $(35.67,35.67)$. Try the two sets of times on the same graph again. This time put the exponent on the horizontal axis.

```mathematica
ListPlot[{times, estimates}, DataRange -> {0, 40},
 PlotStyle -> {Red, Blue}, PlotRange -> All,
 AxesLabel -> {"N", "Time (s)"}]
```

Try these one at a time.

```mathematica
N[pairs[[32]], 36]
N[estimates[[32]] - times[[32]], 10]
```

Do the subtraction before asking for fewer significant figures. To find out when I did worse than the time before, try this.

```mathematica
errors = Abs[estimates - times];
Select[Range[1, 40], errors[[# + 1]] > errors[[#]] &]
```

Look for `{5, 31, 39}`. Remember that the first entry in `errors` is for $N=0$.

Now try the percentage errors. Start at position 4 for $N=3$.

```mathematica
percent = 100 errors/times;
N[Max[percent[[4 ;;]]], 8]
```

Which way did the percentage go each time I increased $N$ by one? Try the whole list.

```mathematica
Select[Range[1, 40], percent[[# + 1]] > percent[[#]] &]
```

This time look for `{31}`.

</details>

## When did I write that paragraph?

Look at the order of the cells. The paragraph comes before `In[49]` and `In[50]`.

Now look at Mathematica’s [`CellChangeTimes`](https://reference.wolfram.com/language/ref/CellChangeTimes.html). I’ve converted the times from GMT to Arizona time. All the recorded changes are on March 1, 2019. Here are some of them, leaving off the fractions of a second.

| Arizona time (a.m.) | What Mathematica recorded |
| --- | --- |
| 12:41:49 | First recorded edit of `In[10]`, my approximation |
| 12:45:58 | End of the last recorded edit of `In[10]` |
| 12:48:53 | `Out[17]`, the 41 times from the collision clock |
| 12:49:36 | `Out[18]`, my 41 estimates |
| 12:57:26 | Last entry for `Out[33]`, the pairs of times |
| 12:57:55 | Last entry for `Out[35]`, the plot of those pairs |
| 1:12:50 | `Out[49]`, the negative number |
| 1:13:18 | `Out[50]`, the fraction beginning with 0.02884197 |
| 1:15:42 | Last entry for `Out[54]`, π to 36 significant figures |
| 1:19:23 | `Out[57]`, the fractional part of $1000\pi$ |
| 1:19:40 | `Out[58]`, π to 16 significant figures |
| 1:20:13 to 1:23:09 | The one recorded editing interval for the paragraph |
| 2:46:55 | Last recorded change, `Out[60]`, my estimate for $N=3$ |

Which came first, my estimate for 31 or the calculation of the fractional part in `Out[50]`?

Look at `Out[18]`. My estimate was already in the table nearly 24 minutes earlier.

Less than half a minute separates the two answers I got for the fractional part in `Out[49]` and `Out[50]`. The recorded edit of the paragraph began about seven minutes later.

Which value of $N$ was I using just before I wrote the paragraph?

Look at `Out[57]`. I was back to $N=3$. About 17 seconds later there’s π in `Out[58]`. The recorded edit of the paragraph began 33 seconds after that.

Now look at the fourth pair in `Out[33]`. Round both times to five decimal places.

```text
{2.68435, 2.68733}
```

Go back and read the paragraph. There are those two numbers.

Of the 47 cells, 44 have recorded change times. `In[16]`, `In[17]` and `In[58]` have none. The definition and table instructions in the first two agree with `In[105]` and `In[107]` in *Last collision time.nb*.

Mathematica tells me when I edited a cell. It doesn’t give me a copy of what I wrote each time I edited it. I can’t tell you from these dates when I first thought of the connection to the next digit of π.

As I recall, I worked out the estimate first and then looked for an example that would show what it meant.

There’s a difference between having 31 in a table of 41 numbers and choosing 31 to illustrate an idea.

Did I have the estimate before I picked 31 for my example? I can’t settle that question from the dates in these two notebooks. I can show you the estimate in `Out[196]` of *Last collision time.nb* on February 24 and what I wrote about the next digit of π in this notebook on March 1.

## A historical note

Gregory Galperin described the billiard counting method in [a short article in Russian](https://www.mathnet.ru/eng/mp83) in 2001 and in [*Playing Pool with π*](https://rcd.ics.org.ru/RD2003v008n04ABEH000252/) in 2003. I learned of the billiard problem from Grant Sanderson’s 3Blue1Brown videos. See [his explanation of the unfolded path](https://www.3blue1brown.com/lessons/clacks-via-light/).

Grant also pointed out a correction to the expression for the number of collisions. Look at the first entry in my table. The two balls have equal masses. How many collisions are there?

**Three.**

For equal masses $\alpha=\pi/4$. Divide π by $\alpha$ and I get 4. How many of those angles can I go through before I get to π? The fourth one takes me exactly to π. Look at `In[16]`. I used `Ceiling` and subtracted 1.

I saved [Grant’s explanation in *Collision Times.nb*](https://github.com/henkielp/pi-by-counting/blob/main/notebooks/collision-times/Collision%20Times.nb#L3418-L3426) in a text cell dated February 11, 2019.

I independently worked out my expression for the time of the nth collision in February 2019. See [*Collision Times.nb*](https://github.com/henkielp/pi-by-counting/tree/main/notebooks/collision-times). I didn’t publish it then.

I got the notation for an arbitrary numerical base $b$ from X. M. Aretxabaleta and colleagues. I used base 10 here. In their 2017 preprint they gave the time of collision $n$ as [a sum of intervals, equation (14)](https://arxiv.org/pdf/1712.06698v1#page=8), and [a tangent approximation near the middle of the run, equation (70)](https://arxiv.org/pdf/1712.06698v1#page=21).

In their [February 8, 2020 revision](https://arxiv.org/pdf/1712.06698v2#page=13) and in [*The Dynamics of Digits*](https://www.mdpi.com/2227-7390/8/4/509), equation (33) gives the collision clock and equation (37) gives the time from the first collision to the last. Just below equation (37) they explain how the last interval can get arbitrarily long. I credit them with publication of the collision clock and the final time.

I went back over the calculation in [my handwritten notes of October 18, 2023](https://henkielp.github.io/pi-by-counting/#last-clack/notes).

In 2026 we turned the question around. Suppose I tell you how many collisions I counted, give you the mass ratio and let you read my stopwatch.

How many more digits of π can you tell me?

[The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack) · [Two Machines, One Number](https://henkielp.github.io/pi-by-counting/#correspondence) · [References and original records](https://github.com/henkielp/pi-by-counting/blob/main/REFERENCES.md)

<details>
<summary>How to check your copy of the notebook</summary>

I used Mathematica 11.3 for Windows. The input and output numbers refer to my saved notebook. I’ve left my original calculations and graphs alone.

The SHA-256 checksum lets you check that your copy is identical to mine. It can’t tell you when I wrote it.

```text
f845d4de62f6f89adc861e863907f75b58b6264af7c124652d4e167c221561cf
```

</details>

---

I wrote the Mathematica notebook in 2019. Claude (Anthropic) and ChatGPT (OpenAI) helped me develop *Pi by Counting* in 2026. ChatGPT helped me write this README and used Python to check the calculations and the saved plots.
