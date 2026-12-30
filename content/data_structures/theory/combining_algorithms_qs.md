# Combining Algorithm Complexities - Worked Example

## Question

An algorithm contains a loop that executes `n` times.

Each iteration calls:

- Subroutine A: `n log n` steps
- Subroutine B: `n²` steps

Find:

1. The overall number of steps
2. The overall Big-O complexity

## Step 1 - Cost of One Iteration

A and B run **one after another**, so add their costs:

| Subroutine | Steps |
|---|---:|
| A | \(n\log n\) |
| B | \(n^2\) |
| One iteration | \(n\log n+n^2\) |

## Step 2 - Account for the Loop

The loop executes `n` times, so multiply the **entire cost of one iteration** by `n`:

\[
n(n\log n+n^2)
\]

\[
n^2\log n+n^3
\]

Therefore the overall number of steps is:

\[
\boxed{n^2\log n+n^3}
\]

## Step 3 - Find the Big-O

Compare the two terms:

\[
n^2\log n
\]

and:

\[
n^3
\]

Since:

\[
\log n<n
\]

then:

\[
n^2\log n<n^3
\]

So \(n^3\) is the dominant term.

Therefore:

\[
\boxed{O(n^3)}
\]

## Exam Answer

Subroutines A and B execute sequentially, so one iteration takes:

\[
n\log n+n^2
\]

steps.

The loop executes `n` times, therefore the total number of steps is:

\[
n(n\log n+n^2)
=
\boxed{n^2\log n+n^3}
\]

The dominant term is \(n^3\), since \(n^2\log n\) grows more slowly than \(n^3\).

Therefore the overall complexity is:

\[
\boxed{O(n^3)}
\]