# What Did I Write on Page 21?

*Pi by Counting*

**Paul Henkiel**

Thirteen photographs of my notes · March 18, 2019

Take a look at [the first photograph](./1074.JPG). The page I’m interested in is the one I almost covered up.

See the black clip? Enlarge the printed page under it. That’s [page 21 of the 2017 preprint by X. M. Aretxabaleta and colleagues](https://arxiv.org/pdf/1712.06698v1#page=21).

Look just below the paragraph I highlighted in yellow. What’s that little word I wrote?

**or**

I wrote my exact solution for the time of the nth collision two ways on page 21. In this photograph you can see only the one to the right of the “or.” That’s the one with the tangent.

What did I write on the left?

In my scan of the whole page you can see the words “my result” above the same solution written using the cotangent.

*M. Approximate solution* is the heading of the next section of their paper. I wrote my two expressions on either side of that heading.

I used $1/b^N$ on the left and $\sqrt{m/M}$ on the right. Since $M/m=b^{2N}$, they’re the same number.

You can see both forms of my answer in [1080.JPG](./1080.JPG). Look at the cotangent near the top of the page and the tangent in the first red box. What did I write in between?

$$
-\cot x=\tan\left(x-\frac{\pi}{2}\right).
$$

Now go back to the paragraph I marked on page 21. The authors give the exact time of a collision as a sum of the time intervals between successive collisions. See equations (66) and (67) for those intervals.

Suppose I want to know when the tenth collision occurs. I start my clock when the two balls first collide. How many time intervals do I have to add?

**Nine.**

With either form of my answer I just put 10 in for $n$.

## When does the little ball hit the wall for the fifth time?

Put a 1 kg ball at rest one meter from a wall. Have a 10 kg ball approach it at one meter per second. Treat the balls as point masses on a frictionless track. All the collisions are elastic.

The two balls collide. The little ball hits the wall. The two balls collide again.

Count the collisions with the wall. They’re numbers 2, 4, 6, 8 and 10. In this example the tenth collision is the last one.

Look at [1076.JPG](./1076.JPG). I’ve underlined two words, *exact* and *estimate*.

Put 1 in for $m$ and 10 in for $M$ in that long fraction at the top of the page. I get

$$
t_{10}=\frac{200651}{40100}\text{ seconds}\approx 5.00377\text{ seconds}.
$$

What did I get for my estimate?

**$-14.2856$ seconds.**

I had the little ball hitting the wall for the fifth time more than 14 seconds *before* the two balls first collided!

Go back to [1074.JPG](./1074.JPG). This time compare what I wrote on page 21 with what I wrote at the top of the sheet lying on it. To save a little writing, let $s=\sqrt{m/M}$. With the distance and speed I chose, $t_n$ is the time in seconds.

Here’s my exact result on page 21, written using the tangent.

$$
t_n=1+s\tan\left(n\arctan s-\frac{\pi}{2}\right).
$$

Here’s the approximation on the sheet in front of it.

$$
t_n\approx 1+s\tan\left(ns-\frac{\pi}{2}\right).
$$

Put $n=10$ and $s=1/\sqrt{10}$ in the first expression. There’s the 5.00377 again.

What difference did it make when I left out the arctangent?

We checked the two angles while getting these photographs ready for GitHub. In the first case I’m taking the tangent of about $85.48^\circ$. In the second I’m taking the tangent of about $91.19^\circ$.

Go back to the little graph I drew in [1074.JPG](./1074.JPG). See the dotted line?

**I went right past $90^\circ$.**

## How many collisions occur at one second?

Make the big ball 10,000 times as massive as the little one. Take a look at [1075.JPG](./1075.JPG). I plotted the time of each collision against the collision number. I wrote the mass ratio upside down. It’s $M/m=10{,}000$.

Just above the graph I wrote that almost all the collisions happen “at one particular time.”

Well, how many of the 314 collisions occur at exactly one second?

Let’s calculate the times of the two middle ones.

| Collision | Time in seconds |
| ---: | ---: |
| 157 | 0.99999151 |
| 158 | 1.00009151 |

**None of them.**

How many occur between 0.9 and 1.1 seconds? Start with collision 10 and stop with collision 304. I get $304-10+1=295$.

I think I’d change “at one particular time” to “in the vicinity of one second.”

Try it in [The Collision Clock](https://henkielp.github.io/pi-by-counting/#count). Choose $1:10{,}000$.

## Where did the arctangent come from?

If you’ve seen Grant Sanderson’s 3Blue1Brown video [*How colliding blocks act like a beam of light...to compute pi.*](https://www.3blue1brown.com/lessons/clacks-via-light/), you’ll recognize the next three drawings.

In [1077.JPG](./1077.JPG) I drew two balls and put one point $P$ on a graph. How far is each ball from the wall? Read the two coordinates of $P$.

When the balls collide, they’re the same distance from the wall. That gives me the blue line $y=x$.

Look at the blue line in [1078.JPG](./1078.JPG). What did I do to it?

I multiplied each distance by the square root of the mass of the corresponding ball. Now the slope is $\sqrt{m/M}$. That’s the $s$ I used a minute ago.

What angle does that line make with the horizontal?

$$
\tan\theta=s,\qquad \theta=\arctan s.
$$

In [1079.JPG](./1079.JPG) I used a 1 kg ball and a 4 kg ball. That gives me a slope of ½. Look at the angle I labeled $\theta$. I wrote $26.5^\circ$ for my estimate.

That’s the angle between successive mirrors. I unfolded the path and got a straight line. Each time the point crosses a mirror there’s a collision.

Follow the red line from right to left. Count the crossings. There are six. See the 1.25 I wrote between the first two? In the coordinates of my drawing the point travels at a speed of 2. How long does it take the little ball to get to the wall?

$$
\frac{1.25}{2}=0.625\text{ seconds}.
$$

Eight seconds later I took [1080.JPG](./1080.JPG). Compare what’s in the first red box with what I wrote on page 21.

## What happened to the fourth collision?

Make both masses 1 kg. I drew four pictures in [1081.JPG](./1081.JPG). How many collisions did I have?

Look at the first picture. I wrote “just before.”

I took two photographs of the same calculation, [1082.JPG](./1082.JPG) and [1083.JPG](./1083.JPG), 15 seconds apart. The two balls collide at time zero. The little ball hits the wall at one second. The two balls collide again at two seconds.

Now put 4 in for $n$. I get the tangent of $\pi/2$, which is undefined. I drew an infinity sign and wrote “not possible.”

Could I have told you that without doing any arithmetic?

Look at my last drawing in [1081.JPG](./1081.JPG). One ball is at rest. The other one is moving away from it.

## When does the last collision occur?

Go back to [1080.JPG](./1080.JPG). What’s in the second red box?

The number of collisions.

See the name I wrote in red? Gregory Galperin explained how to estimate π by counting collisions in [*Playing Pool with π*](https://rcd.ics.org.ru/RD2003v008n04ABEH000252/).

What happens if I take the expression in the second box and substitute it for $n$ in the first one?

Look at the first line of [1084.JPG](./1084.JPG).

There’s my expression for the time of the last collision.

In [1085.JPG](./1085.JPG) I made the big ball $100^N$ times as massive as the little one. Look for the red star. What did I write at the other end of the arrow?

Nine seconds later I took [1086.JPG](./1086.JPG). I gave that one line a page all to itself.

$$
t_{\mathrm{last}}\approx 1+\frac{1}{\operatorname{FractionalPart}(10^N\pi)}.
$$

Wait a minute. I wrote an equal sign on that last page. Why did I put an $\approx$ here?

Go back two photographs to [1084.JPG](./1084.JPG). I expanded the tangent near $\pi/2$ and replaced $\arctan s$ by $s$ for small $s$.

The two expressions I connected with the red arrow in [1085.JPG](./1085.JPG) are equal. It’s the time of the last collision I’m estimating.

Try $N=3$. The big ball has a mass of a million kilograms. I count 3,141 collisions. Multiply π by 1,000.

$$
1000\pi=3141.592653589793\ldots
$$

I got the 3141 by counting. What can I do with the digits I didn’t count?

Put a decimal point in front of them. Take the reciprocal and add 1. Here’s my estimate in seconds.

$$
1+\frac{1}{0.592653589793\ldots}\approx 2.68733.
$$

What do I get if I put 3141 in for $n$ in the expression I wrote on page 21?

**2.68435 seconds.** This time I’m off by about three thousandths of a second.

## When did I do the calculation?

My iPhone 4S gives me 11:09:56 in the morning for the first photograph and 11:11:31 for the last.

That tells me it took a minute and 35 seconds to take the photographs.

For the calculations I have to go back to my Mathematica notebooks.

**January 26, 2019.** Look at the last fraction in `In[56]` in [*Collision Times.nb*](../../notebooks/collision-times/). There’s the $200651/40100$.

**February 11.** By then I’d independently worked out my expression for the time of the nth collision. Look at `Out[121]` in the same notebook. Put 10 in for $n$, expand the trigonometric expression and simplify. There’s the long fraction in [1076.JPG](./1076.JPG).

**February 24.** Compare `Out[196]` of [*Last collision time.nb*](../../notebooks/last-collision-time/) with the big red box in [1085.JPG](./1085.JPG). Just above the answer in the notebook I wrote “For N >>1”. It’s my estimate for large $N$.

**March 1.** Look at [what I wrote about the next digit of π](../../notebooks/compare-approx-to-exact-last-collision-time/). You’ll find the two numbers I just gave you for $N=3$.

**March 12.** I [added up the time intervals](../../HISTORY.md#march-2019-two-pages-of-my-notes) given by Aretxabaleta and colleagues for a mass ratio of 1 to 100. I got 31 collisions. All 30 times after the first agreed with mine to 12 decimal places.

See the writing in blue at the top of [1080.JPG](./1080.JPG)? I got the notation for an arbitrary numerical base $b$ from their 2017 preprint.

I didn’t publish my expression for the collision times in 2019.

Now look at [page 13 of their February 8, 2020 revision](https://arxiv.org/pdf/1712.06698v2#page=13). Compare equation (33) with the cotangent expression near the top of [1080.JPG](./1080.JPG). Their $\beta$ is the angle I called $\theta$ in my drawing.

We got the same answer. They published it that year in [*The Dynamics of Digits*](https://www.mdpi.com/2227-7390/8/4/509), also in equation (33).

<details>
<summary>All 13 photographs in the order I took them</summary>

| Photograph | Time (a.m.) | What to look for |
| --- | --- | --- |
| [1074.JPG](./1074.JPG) | 11:09:56 | The “or” and my exact result on page 21 |
| [1075.JPG](./1075.JPG) | 11:10:01 | The nearly horizontal part of the graph |
| [1076.JPG](./1076.JPG) | 11:10:08 | My two answers for the tenth collision |
| [1077.JPG](./1077.JPG) | 11:10:14 | The point $P$ |
| [1078.JPG](./1078.JPG) | 11:10:23 | The slope of the blue line |
| [1079.JPG](./1079.JPG) | 11:10:29 | Six crossings |
| [1080.JPG](./1080.JPG) | 11:10:37 | The two red boxes |
| [1081.JPG](./1081.JPG) | 11:10:45 | Four drawings and three collisions |
| [1082.JPG](./1082.JPG) | 11:10:52 | The times 0, 1 and 2 seconds |
| [1083.JPG](./1083.JPG) | 11:11:07 | A second photograph of the same page |
| [1084.JPG](./1084.JPG) | 11:11:15 | The expansion of the tangent |
| [1085.JPG](./1085.JPG) | 11:11:22 | The red star and arrow |
| [1086.JPG](./1086.JPG) | 11:11:31 | The fractional part of $10^N\pi$ |

The times are from the original files. The copies here keep the original image data and capture times. We removed the GPS coordinates and set the display orientation so the pages are upright.

</details>

[The Unfolding](https://henkielp.github.io/pi-by-counting/#unfolding) · [The Last Clack](https://henkielp.github.io/pi-by-counting/#last-clack) · [References and original records](../../REFERENCES.md)

---

I wrote the notes and took the photographs. Claude (Anthropic) and ChatGPT (OpenAI) helped me develop *Pi by Counting* in 2026. ChatGPT helped me write this README and used Python to check the calculations.
