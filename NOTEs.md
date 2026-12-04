

## Day 2 - Fulminating Farmland
- **Problem type:** repeating cycle, distance between positions
- **My approach:** simulated the walk step by step (slow but worked)
- **The better idea:** map colors to numbers, use `(b - a) % 6`, fix 0 to 6
- **Reason:** Advent of code Part 2 had me rewrite the whole approach from where i concluded that my first approach is not the intended one.
## Patterns I've learned
- Counting things -> dictionary / Counter
- Repeats on a fixed cycle -> modulo
- Edge case: check what the formula gives for "same as before" (0)

## Habits
- First implement the MVP solution then improve

