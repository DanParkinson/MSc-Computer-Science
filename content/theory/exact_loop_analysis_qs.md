# Exact Loop Analysis - Worked Example

## What Is Exact Loop Analysis?

Exact loop analysis asks:

> **What is the exact value of a variable after an algorithm finishes?**

describes how an algorithm grows.

\[
s(n)=\frac{n^2+3n}{2}
\]

gives the exact final value of `s`.

The general process is:

    Find starting value
            ↓
    Find where variable changes
            ↓
    Count how many times each change happens
            ↓
    Write the total change
            ↓
    Form a series if necessary
            ↓
    Simplify
            ↓
    Add starting value

## Example Question

Consider the following pseudocode for `n > 1`:

    s = 0
    t = 5

    for i = 1 to n do

        for j = 1 to i do
            s = s + 1
        end for

        s = s + 1
        t = t + 2

    end for

Find:

1. `t` as a function of `n`
2. `s` as a function of `n`

Explain how each result is obtained.

# Part 1 - Finding `t(n)`

`t` starts at `5` and is changed once per outer-loop iteration.

| What to Find | Result | Why |
|---|---|---|
| Starting value | `5` | `t = 5` |
| Change | `+2` | `t = t + 2` |
| Number of changes | `n` | Outer loop runs from `1` to `n` |
| Total change | `2n` | `2 × n` |
| Final value | `2n + 5` | Starting value + total change |

Therefore:

\[
\boxed{t(n)=2n+5}
\]

### Exam Answer

`t` starts at 5. The outer loop executes `n` times and adds `2` to `t` each time. Therefore:

\[
\boxed{t(n)=5+2n=2n+5}
\]

# Part 2 - Finding `s(n)`

`s` starts at `0` and changes in two places:

    for j = 1 to i do
        s = s + 1
    end for

    s = s + 1

The inner loop runs `i` times, followed by one additional increment.

| Outer Iteration `i` | Inner Loop Adds | Extra `+1` | Total Added |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 2 |
| 2 | 2 | 1 | 3 |
| 3 | 3 | 1 | 4 |
| ... | ... | ... | ... |
| `n` | `n` | 1 | `n + 1` |

Therefore the total value of `s` is the series:

\[
s(n)=2+3+4+\cdots+(n+1)
\]

Using:

\[
1+2+\cdots+k=\frac{k(k+1)}{2}
\]

we get:

\[
s(n)=\frac{(n+1)(n+2)}{2}-1
\]

\[
=\frac{n^2+3n}{2}
\]

Therefore:

\[
\boxed{s(n)=\frac{n(n+3)}{2}}
\]

### Exam Answer

During iteration `i`, the inner loop increments `s` `i` times and the statement after the inner loop increments it once more. Therefore:

\[
s(n)=2+3+4+\cdots+(n+1)
\]

which simplifies to:

\[
\boxed{s(n)=\frac{n(n+3)}{2}}
\]

# Alternative Method for Finding `s(n)`

The same answer can be found by treating the two statements that modify `s` separately.

## Inner Loop

Across the entire algorithm, the inner loop increments `s`:

\[
1+2+3+\cdots+n
\]

times.

Using:

\[
1+2+\cdots+n=\frac{n(n+1)}{2}
\]

the inner loops contribute:

\[
\frac{n(n+1)}{2}
\]

## Outer Increment

The separate:

    s = s + 1

executes once per outer iteration.

There are `n` outer iterations, so this contributes:

\[
n
\]

Therefore:

\[
s(n)=\frac{n(n+1)}{2}+n
\]

Put everything over `2`:

\[
s(n)
=
\frac{n(n+1)+2n}{2}
\]

\[
=
\frac{n^2+n+2n}{2}
\]

\[
=
\boxed{\frac{n^2+3n}{2}}
\]

Both approaches give the same result.

# Different Patterns to Recognise

## Fixed Change Inside One Loop

    x = 10

    for i = 1 to n
        x = x + 3

| Part | Value |
|---|---|
| Starting value | `10` |
| Change | `+3` |
| Executions | `n` |
| Total change | `3n` |
| Final value | `10 + 3n` |

\[
\boxed{x(n)=10+3n}
\]

General pattern:

\[
\boxed{
\text{final value}
=
\text{starting value}
+
(\text{executions}\times\text{change})
}
\]

## Inner Loop With Fixed Size

    x = 0

    for i = 1 to n
        for j = 1 to n
            x = x + 1

Both loops execute `n` times.

| Part | Value |
|---|---|
| Outer iterations | `n` |
| Inner iterations | `n` |
| Total executions | `n × n = n²` |
| Change per execution | `+1` |
| Final value | `n²` |

\[
\boxed{x(n)=n^2}
\]

When the inner-loop size is fixed, multiply the number of outer and inner iterations.

## Inner Loop Depends on Outer Variable

    x = 0

    for i = 1 to n
        for j = 1 to i
            x = x + 1

The inner-loop size changes with `i`.

| `i` | Inner Loop Executions |
|---:|---:|
| `1` | 1 |
| `2` | 2 |
| `3` | 3 |
| `...` | ... |
| `n` | n |

This creates the series:

\[
1+2+3+\cdots+n
\]

Using:

\[
1+2+\cdots+n=\frac{n(n+1)}{2}
\]

Therefore:

\[
\boxed{x(n)=\frac{n(n+1)}{2}}
\]

When a loop bound depends on the outer variable, look for a **series** rather than simply multiplying the loops.

## More Than One Change to the Same Variable

    x = 0

    for i = 1 to n
        for j = 1 to i
            x = x + 1
        end for

        x = x + 2
    end for

There are two changes to track:

| Source | Change |
|---|---|
| Inner loop | `+1`, executed `i` times |
| Outer statement | `+2`, executed once |

### Method 1 - Work Per Outer Iteration

For iteration `i`:

\[
\text{change}=i+2
\]

So the iterations produce:

\[
3+4+5+\cdots+(n+2)
\]

Simplify this series to find the final value.

### Method 2 - Calculate Separately

Inner-loop contribution:

\[
1+2+\cdots+n
=
\frac{n(n+1)}{2}
\]

Outer contribution:

\[
2n
\]

Add them:

\[
x(n)
=
\frac{n(n+1)}{2}+2n
\]

\[
=
\boxed{\frac{n(n+5)}{2}}
\]

Both methods produce the same result.