# RSA factoring, state of the art — filed 2026-12-06

Question that produced this note: *"how long would the world's best computer need to break RSA today?"*
Every number below came from a live source on 2026-12-06, and the extrapolations are recomputed here
from the GNFS complexity function — no hand-waving.

## The public record: RSA-260 fell on 2026-09-03

- **RSA-260 = 260 decimal digits = 862 bits** (each prime 130 digits / 431 bits). It had been open since
  the RSA Factoring Challenge began in 1991; the previous record was RSA-250 (829 bits), factored
  2020-02-28 in about **2,700–2,900 core-years** on 2.1 GHz Xeon Gold 6130 CPUs.
- Factored by Eric Lu (Cognition) with **GNFS on GPUs** — a modified CADO-NFS whose lattice siever
  (`glas`) was written and tuned by the Devin agent. Lu reports **no algorithmic advance**, only
  performance engineering.
- Cost: **~4,900 GPU-days (13.5 GPU-years) ≈ $400k** at market GPU prices, on B200/GB200/GB300.
  Breakdown: 3,813 GPU-days sieving, 643 polynomial selection (self-described as anomalous),
  467 linear algebra (656M rows, 98e9 non-zero entries). It ran on idle cluster capacity.
- Sources: <https://cognition.com/blog/factoring-rsa-260>,
  <https://postquantum.com/security-pqc/sa-260-factored-gpu-devin/>

## Fastest machines (TOP500, November 2026 — 68th list)

| # | System | Rmax | Cores |
|---|---|---|---|
| 1 | LineShine (NSCS Shenzhen, LingKun/LX2, Kylin OS) | 2.198 EF | 13,789,440 |
| 2 | El Capitan (LLNL, MI300A) | 1.809 EF | 11,340,000 |
| 3 | Frontier (ORNL) | 1.353 EF | 9,066,176 |
| 4 | Aurora (Argonne, Intel) | 1.012 EF | — |
| 5 | JUPITER Booster (FZJ Jülich) | 1.000 EF | — |

Source: <https://top500.org/lists/top500/2026/11/highs/>

## Extrapolation to 1024 and 2048 bits

GNFS cost scales as `L_n[1/3, 1.9229] = exp(1.9229 · (ln n)^(1/3) · (ln ln n)^(2/3))`, with `n` in bits.

```python
import math
def L(bits, c=1.9229):
    n = bits * math.log(2)
    return math.exp(c * n**(1/3) * math.log(n)**(2/3))

L(1024)/L(862)   # 77.7x   — Lu states 78x
L(2048)/L(862)   # 9.04e10 — secondary source states ~91e9
```

Both cross-checks land on the published factors, so the same ratio applied to the measured cost:

- **RSA-1024**: 78 × 4,900 GPU-days ≈ **1.1e6 GPU-days ≈ $30M** at market prices. Lu: a hyperscaler or
  frontier lab can do it *today*, and optimisations should cut it further. **1024-bit RSA is dead.**
- **RSA-2048** (617 digits): 9.04e10 × 4,900 ≈ **4.43e14 GPU-days**.
  - on 44,000 GPUs (El Capitan-scale fleet, ~27.6M years)
  - on 1,000,000 GPUs (~1.2M years)
  - at $3.50/GPU-hour: **~$3.7e16** — i.e. not a budget, a fantasy.
  - Linear scaling of wall clock vs. money is the standard trade-off
    (<https://eprint.iacr.org/2015/1000>), but neither end of it is reachable.

**Conclusion:** classical factoring of RSA-2048 is out of reach by ~7 orders of magnitude in time,
not by a factor of a few. What changes the picture is Shor's algorithm: Gidney–Ekerå (Quantum 2021)
put RSA-2048 at **~20 million noisy physical qubits in ~8 hours**; current hardware is ~10^3 qubits
with error rates far from what surface-code overhead needs.

Practical rule of thumb for a 2026 audit: 1024-bit → migrate now; 2048-bit → migrate on the NIST PQC
timeline (hybrid X25519MLKEM768 / ML-DSA), not in panic.
