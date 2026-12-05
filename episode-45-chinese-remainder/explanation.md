# Episode 45 — Reconstruct a Number from Three Remainders

## The Hook
Three tiny remainders can uniquely identify any integer from 0 to 104 without searching through the candidates.

## The Logic
Suppose a mystery number leaves remainders 2, 3 and 2 when divided by 3, 5 and 7 respectively.

The Chinese remainder theorem guarantees a unique solution modulo 105 = 3 × 5 × 7 because the three moduli are pairwise coprime.

Build three coefficients:

| Coefficient | Mod 3 | Mod 5 | Mod 7 |
|---|---:|---:|---:|
| 70 | 1 | 0 | 0 |
| 21 | 0 | 1 | 0 |
| 15 | 0 | 0 | 1 |

Each coefficient preserves one remainder and vanishes in the other two modular systems. Add the weighted coefficients and reduce modulo 105:

`(70 × 2 + 21 × 3 + 15 × 2) mod 105 = 23`.

Indeed, 23 leaves remainders 2, 3 and 2. Any two solutions differ by a multiple of all three moduli, hence by a multiple of 105. This proves uniqueness within the specified range.

## The Result
A number can be represented by independent modular residues and reconstructed with arithmetic alone. This is useful in residue number systems and modular computation. Outside the range 0–104, the residues identify a congruence class, not a unique integer.

The Java example uses fixed moduli and canonical residues (0–2, 0–4, 0–6), so its reconstruction takes a constant number of operations and cannot overflow an int for these inputs.

## Run
```bash
javac code.java && java code
```

Expected output:
```text
23
All 105 values recovered.
```

The program exhaustively checks every integer in the supported range.
