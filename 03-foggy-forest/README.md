# Day 3: Foggy Forest

Full text: [https://adventofcode.com/2026/day/2](https://adventofcode.com/2026/day/2)

## Devlog

### [2026-12-03 9:31] Do I even like squares?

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
&\text{For a $m \times n$ array (with $m \le n$)}\\
&\sum_{k=1}^{m-1} (m-k)(n-k) = \frac{m(m-1)(3n-m-1)}{6}
\end{align*}
```

We can probably do better...

### [2026-12-03 11:22] Part 1 completed

| Side note, it didn't take 2 hours to complete. I had something else to do in
| the same time.

As I thought, there was a better solution. A brute-force approach would have required around 924k loops for my 141x141 input. My solution took just over 60k loops.

We split the input into an array of lines, then loop through every line except the last one, since no square can start on the last line. Then, for each corner (`#`) in the line, we check for squares starting from it.

Even though it's better than checking every position, there is still a better solution... Maybe I'll implement it for part 2.

### [2026-12-03 11:41] Part 2 - A square is just 4 equal sides

Sure a square in a grid in so simple! But a diamond is still a square! You just need 4 equal sides to get a square ...

Coffee time... Let's look at it later.

### [2026-12-04 11:47] Finish day 3 before doing day 4

I had stuff to do yesterday and didn't get back to part 2 ... but I'll finish it before looking at day 4.

In part 1, we found the corner $P_1$ and loop every possible square size. Instead, we can find the next `#` to get $P_2$. Knowing the position of $P1$ and $P2$, all that left if a bit of math:

```math
\begin{align*}
\Delta{x} = P_{2,x} - P_{1,x}, & \qquad & \Delta{y} = P_{2,y} - P_{1,y}, \\
P_{3,x} = P_{1,x} - \Delta{y}, &        & P_{4,y} = P_{1,y} + \Delta{x}, \\
P_{4,x} = P_{3,x} + \Delta{x}, &        & P_{4,y} = P_{3,y} + \Delta{y}
\end{align*}
```

You can even validate $P_3$ before calculate and check $P_4$.

Let's implement that.

### [2026-12-04 12:30] Completed!

My maths were a bit wrong, but not by far. If $P_2,x P_1,x<$ the logic +/- for $P_3$ need to be reversed. Then, add a simple validation to make sure it tests only in the grid... and Voila!
