# Day 3: Foggy Forest

Full text: [https://adventofcode.com/2026/day/3](https://adventofcode.com/2026/day/3)

Read today story and the only thing I had in mind was:

![I see squares... SQUARES EVERYWHERE](./buzz-squares.jpg)

So, today we have to count squares!

In a 2D array, a square is detected if:

```math
\begin{align*}
& \text{assuming } x,y \text{ as starting coordinates and } i \text{ as square side length} \\
&\text{array[}x{]}{[}y{]} == \text{array[}x+i{]}{[}y+i{]} == \text{array[}x+i{]}{[}y{]} == \text{array[}x{]}{[}y+i{]}
\end{align*}
```

Knowing that, we can just loop through the 2D array to detect and count the squares. It would be totally fine for a small 10x10 input, but since we need nested 3 loops, the processing time will grow roughly following a cubic curve. That's an  $O(n^3)$ complexity.

For purists, here is the most precise formula: 

```math
\begin{align*}
&\text{For a }m\times n\text{ array (with }m \le n\text{)}\\
&\sum_{k=1}^{m-1} (m-k)(n-k) = \frac{m(m-1)(3n-m-1)}{6}
\end{align*}
```

We can probably do better...

My solution for part 1 In the part needed just a bit more than 60k loops to find all squares in the puzzle and it wasn't the best solution either.

I splited the input in a array of lines, and search the position of the first `#`. From there, I tested the existances of the other corners based on different square sizes. The best would have been to search for the next `#` to get the side width and then check if I have the opposite side. Which is what I, kind of, did for part 2.

As we need to verify anything with 4 corners and equal length side, including diamond, I targeted the corners. I got the line length form the first line and then removed the all `\n` from the input to get a single string. Finding the first and second corners was easy with `String.indexOf(target, start)` and use maths to find the 3rd and 4th corners.

```math
\begin{align*}
&\text{If }P_3,x > P_1,x \\
&\quad \Delta{x} = P_{2,x} - P_{1,x}, & \qquad & \Delta{y} = P_{2,y} - P_{1,y}, \\
&\quad P_{3,x} = P_{1,x} - \Delta{y}, &        & P_{4,y} = P_{1,y} + \Delta{x}, \\
&\quad P_{4,x} = P_{3,x} + \Delta{x}, &        & P_{4,y} = P_{3,y} + \Delta{y}
\end{align*} \\ 
\begin{align*}
&\text{If }P_3,x < P_1,x \\
&\quad \Delta{x} = P_{2,x} - P_{1,x}, & \qquad & \Delta{y} = P_{2,y} - P_{1,y}, \\
&\quad P_{3,x} = P_{1,x} + \Delta{y}, &        & P_{4,y} = P_{1,y} - \Delta{x}, \\
&\quad P_{4,x} = P_{3,x} + \Delta{x}, &        & P_{4,y} = P_{3,y} + \Delta{y}
\end{align*}
```
