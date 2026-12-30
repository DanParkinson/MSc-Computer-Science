# Asymptotic Complexity

## Exam Method

When asked to simplify, group, or order functions:

1. **Remove constant multipliers**
2. **Find the fastest-growing term**
3. **Remove lower-order terms**
4. **Assign the Big-O complexity**
5. **Order the complexity groups**

## Simplifying Functions

### Ignore Constant Multipliers

Constants do not affect the growth rate.

\[
3n \rightarrow O(n)
\]

\[
10n^2 \rightarrow O(n^2)
\]

\[
5n\log n \rightarrow O(n\log n)
\]

### Keep the Dominant Term

For addition, keep the fastest-growing term.

\[
n + 10 \rightarrow O(n)
\]

\[
n^2 + n \rightarrow O(n^2)
\]

\[
n^3 + n^2\log n \rightarrow O(n^3)
\]

\[
n^3 + n^3\log n \rightarrow O(n^3\log n)
\]

### Constants

If the function does not depend on `n`:

\[
10 \rightarrow O(1)
\]

## Complexity Order

| Complexity   | Name         | Growth          |
|--------------|--------------|-----------------|
| `O(1)`       | Constant     | Fastest / best  |
| `O(log n)`   | Logarithmic  | ↑               |
| `O(n)`       | Linear       | ↑               |
| `O(n log n)` | Linearithmic | ↑               |
| `O(n²)`      | Quadratic    | ↑               |
| `O(n³)`      | Cubic        | ↑               |
| `O(2ⁿ)`      | Exponential  | ↑               |
| `O(n!)`      | Factorial    | Slowest / worst |

## Mixed Terms

A logarithm grows slower than a polynomial.

Therefore:

\[
\log n < n
\]

and:

\[
n^2\log n < n^3
\]

because:

\[
n^2\log n
<
n^2(n)
=
n^3
\]

But adding a logarithm to the **same polynomial power** makes it grow faster:

\[
n^3 < n^3\log n
\]

## Logarithm Rules

| Log | Simplified | Explanation |
|---|---|---|
| `log(1)` | `0` | Any base raised to `0` equals `1` |
| `log_b(b)` | `1` | A base raised to `1` equals itself |
| `log_b(b^x)` | `x` | Log and exponent cancel |
| `log_b(x^k)` | `k log_b(x)` | Power moves to the front |
| `log_b(xy)` | `log_b(x) + log_b(y)` | Multiplication becomes addition |
| `log_b(x / y)` | `log_b(x) - log_b(y)` | Division becomes subtraction |
| `log_b(x) + log_b(y)` | `log_b(xy)` | Addition of logs becomes multiplication |
| `log_b(x) - log_b(y)` | `log_b(x / y)` | Subtraction of logs becomes division |
| `log_b(x)` | `log_a(x) / log_a(b)` | Change-of-base rule |