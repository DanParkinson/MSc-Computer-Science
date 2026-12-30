# Exact Loop Analysis

Exact loop analysis finds the **exact final value** of a variable after an algorithm executes.

Unlike Big-O, do **not** remove constants or lower-order terms.

## Exam Method

When asked to find a variable as a function of `n`:

1. **Find the starting value**
2. **Find every place the variable changes**
3. **Identify which loop each change is inside**
4. **Count how many times each change executes**
5. **Check whether the number of executions changes with `i`**
6. **Form a series if necessary**
7. **Add all contributions**
8. **Simplify to an exact formula**

## What to Look For

| Pattern | What to Do |
|---|---|
| Statement outside all loops | Executes once |
| Statement inside one `n` loop | Executes `n` times |
| Fixed nested `n` loops | Multiply: `n × n` |
| Inner loop runs to `i` | Form a series: `1 + 2 + ... + n` |
| Variable changes in multiple places | Count each contribution |
| Variable has a starting value | Add it to the final result |
| Change is more than `+1` | Multiply executions by the amount changed |

## Basic Pattern

If a variable changes by a fixed amount:

\[
\boxed{
\text{final}
=
\text{start}
+
(\text{executions}\times\text{change})
}
\]

For example, if something executes `n` times and adds `k` each time:

\[
\text{total change}=kn
\]

## Nested Loops

### Fixed Inner Loop

If both loops execute `n` times:

\[
n\times n=n^2
\]

### Inner Loop Depends on `i`

If the inner loop is:

    for j = 1 to i

the number of executions is:

\[
1,2,3,\ldots,n
\]

Therefore use:

\[
1+2+3+\cdots+n
\]

Do **not** automatically treat every pair of nested loops as `n²`.

## Common Series

| Series | Formula |
|---|---|
| `1 + 2 + ... + n` | \(\frac{n(n+1)}{2}\) |
| `1 + 2 + ... + k` | \(\frac{k(k+1)}{2}\) |
| `2 + 3 + ... + (n+1)` | \(\frac{(n+1)(n+2)}{2}-1\) |
| `1 + 3 + 5 + ... + (2n-1)` | \(n^2\) |
| `2 + 4 + 6 + ... + 2n` | \(n(n+1)\) |

## Multiple Changes to a Variable

If the same variable changes in several places, **all changes must be counted**.

Two approaches:

### 1. Combine Per Iteration

Work out the total change during one outer-loop iteration, then form a series if necessary.

### 2. Calculate Separately

Calculate each contribution independently:

\[
\text{final}
=
\text{start}
+
\text{contribution 1}
+
\text{contribution 2}
+\cdots
\]

Use whichever method makes the loop easier to understand.

## Loop Bounds Matter

Always check the exact bounds.

| Loop | Number of Iterations |
|---|---:|
| `1 to n` | `n` |
| `0 to n` inclusive | `n + 1` |
| `1 to n-1` | `n - 1` |
| `1 to i` | `i` |
| `1 to i-1` | `i - 1` |

An off-by-one error changes the **exact answer**.

## Exact Value vs Big-O

These questions are asking for an exact function.

If:

\[
x(n)=\frac{n^2+3n}{2}
\]

then the exact answer is:

\[
\boxed{\frac{n^2+3n}{2}}
\]

Do **not** replace it with:

\[
O(n^2)
\]

unless the question specifically asks for asymptotic complexity.
