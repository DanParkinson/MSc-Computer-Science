# Asymptotic Complexity - Worked Example

## Question

Group the following functions of `n` into sets of equivalent asymptotic complexity and place the sets in increasing order of complexity.

\[
3n^3,\quad
3n^3\log n,\quad
3,\quad
n^3+n^3\log n,\quad
3n,\quad
n^3+3n,\quad
3+n,\quad
n^3+n^2\log n
\]

## Step 1 - Simplify Each Function

For asymptotic complexity, simplify each function by identifying the term that dominates as `n` becomes large.

### 1. `3n³`

Ignore the constant multiplier:

\[
3n^3 \rightarrow n^3
\]

\[
O(n^3)
\]

### 2. `3n³ log n`

Ignore the constant multiplier:

\[
3n^3\log n \rightarrow n^3\log n
\]

\[
O(n^3\log n)
\]

### 3. `3`

The value does not depend on `n`.

\[
O(1)
\]

### 4. `n³ + n³ log n`

Compare the two terms:

`n³ log n` grows faster, so it is the dominant term.

\[
O(n^3\log n)
\]

### 5. `3n`

Ignore the constant multiplier:

\[
3n \rightarrow n
\]

\[
O(n)
\]

### 6. `n³ + 3n`

`n³` grows faster and is therefore the dominant term.

\[
O(n^3)
\]

### 7. `3 + n`

`n` grows while `3` remains constant.

\[
O(n)
\]

### 8. `n³ + n² log n`

`n³` grows faster than `n² log n`.

Therefore:

\[
O(n^3)
\]

## Step 2 - Group Equivalent Complexities

The functions can now be grouped by their simplified complexity.

### O(1)

\[
3
\]

### O(n)

\[
3n,\quad 3+n
\]

### O(n³)

\[
3n^3,\quad n^3+3n,\quad n^3+n^2\log n
\]

### O(n³ log n)

\[
3n^3\log n,\quad n^3+n^3\log n
\]

## Step 3 - Order the Groups

From lowest to highest asymptotic complexity:

\[
O(1)
<
O(n)
<
O(n^3)
<
O(n^3\log n)
\]

## Final Answer

| Complexity | Functions |
|---|---|
| `O(1)` | `3` |
| `O(n)` | `3n`, `3 + n` |
| `O(n³)` | `3n³`, `n³ + 3n`, `n³ + n² log n` |
| `O(n³ log n)` | `3n³ log n`, `n³ + n³ log n` |

Therefore:

\[
\boxed{O(1) < O(n) < O(n^3) < O(n^3\log n)}
\]