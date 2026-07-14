# Pi Calculator - Ramanujan's Formula

A Python program that calculates Pi using **Ramanujan's Formula** with n = 0.

## Algorithm

Srinivasa Ramanujan discovered a remarkable series for 1/π in 1914:

```
1/π = (2√2 / 9801) × Σ [(4n)! × (1103 + 26390n)] / [(n!)⁴ × 396^(4n)]
      n=0 to ∞
```

### How it works (n = 0):

1. For **n = 0**, the series simplifies to a single term:
   - (4×0)! = 0! = 1
   - 1103 + 26390×0 = 1103
   - (0!)⁴ = 1
   - 396⁰ = 1

2. Substituting into the formula:
   ```
   1/π = (2√2 / 9801) × (1 × 1103) / (1 × 1)
   1/π = (2√2 × 1103) / 9801
   ```

3. Taking the reciprocal gives π:
   ```
   π = 9801 / (2√2 × 1103)
   ```

### Why it's special:

- Ramanujan's series converges **extremely fast** — each additional term adds ~8 correct decimal places.
- Using just **n = 0** already yields **8 correct decimal places** of pi (3.14159265...).
- This series was used by the Chudnovsky brothers to compute hundreds of billions of digits of pi.

## Requirements

- Python 3.6 or higher

## How to Run

```bash
python calculate_pi.py
```

### Expected Output

```
==================================================
  Pi Calculation using Ramanujan's Formula
  Term: n = 0
==================================================

  Calculated pi: 3.141592730011...
  Actual   pi:   3.141592653590...

  Difference:  7.64e-08

  Correct decimal places: 7
==================================================
```

## Files

| File | Description |
|------|-------------|
| `calculate_pi.py` | Main Python script that calculates pi |
| `README.md` | This file — explains the algorithm and usage |

## References

- Ramanujan, S. (1914). "Modular Equations and Approximations to π". Quarterly Journal of Mathematics.
- https://en.wikipedia.org/wiki/Ramanujan%27s_pi_formula
