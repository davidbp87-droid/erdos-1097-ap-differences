# Erdős Problem #1097 — improved lower bounds for M_17..M_20 (finite partial result)

## Problem
For a finite set A of integers let P(A) = {d > 0 : a, a+d, a+2d ∈ A for some a}
and M_n = max_{|A|=n} |P(A)|. Erdős #1097 asks how many distinct common
differences of three-term arithmetic progressions an n-element set of integers
can have; in particular whether O(n^{3/2}) always suffices. The O(n^{3/2})
part is false; the correct exponent (known between about 1.77898 and 11/6)
remains open. This package does not address the exponent.

## Result (partial, finite)
Explicit sets (data/witnesses.json) giving

| n | lower bound here | previous interval (Dec 2026 submission) |
|---|---|---|
| 17 | M_17 ≥ 32 | 31 ≤ M_17 ≤ 34 |
| 18 | M_18 ≥ 36 | 34 ≤ M_18 ≤ 40 |
| 19 | M_19 ≥ 39 | 38 ≤ M_19 ≤ 47 |
| 20 | M_20 ≥ 43 | 41 ≤ M_20 ≤ 55 |
| 21 | M_21 ≥ 47 | — |
| 22 | M_22 ≥ 50 | — |
| 23 | M_23 ≥ 53 | — |
| 24 | M_24 ≥ 57 | — |
| 25 | M_25 ≥ 61 | — |
| 26 | M_26 ≥ 65 | — |
| 27 | M_27 ≥ 69 | — |
| 28 | M_28 ≥ 73 | — |
| 29 | M_29 ≥ 77 | — |
| 30 | M_30 ≥ 81 | — |

So the intervals narrow to 32 ≤ M_17 ≤ 34, 36 ≤ M_18 ≤ 40,
39 ≤ M_19 ≤ 47, 43 ≤ M_20 ≤ 55 (upper bounds are those of the cited
December 2026 submission, not reproved here). No exact value is claimed
for n ≥ 17, the asymptotic question is untouched, and no prize is claimed
(none is recorded for this problem in the sources checked).

Witnesses: n=17: {11,53,75,79,83,95,96,97,105,111,113,115,126,139,147,155,199};
n=18: {65,109,117,125,138,149,151,153,159,160,167,168,169,181,185,189,211,253};
n=19 is an extension of the n=18 set; the n=20 witness
{0,84,128,136,144,157,168,170,172,186,187,188,200,204,208,230,256,272,288,376}
was found by a parallel search in the same project on 2026-12-25 and
n=21..30 are nested greedy extensions of it (see data/witnesses.json).

## Method
Simulated annealing (single-point replacements, midpoint-pair scoring)
seeded from the extremal/lower-bound sets of the December 2026 submission,
followed by greedy best-point extension for n ≥ 19. code/search.py is the
search; it is heuristic and proves nothing by itself — the claim rests only
on the explicit witnesses.

## Verification
`python3 code/verify.py` (standard library only, seconds) recomputes P(A)
by direct enumeration of triples a, a+d, a+2d — a different method from the
search scoring — and checks every witness size and |P(A)|. Controls: the
interval {0..16} gives |P|=8; the published extremal 16-set gives 28
(= M_16); moving one point of the n=17 witness (199→200) drops |P| to 27,
so the check can fail. Output in logs/verify.log.

## Novelty check (2026-12-25)
Checked before computing: Erdős Problem a Day problem/report/submission
pages for #1097 (exact M_8..M_16 = 8,10,13,15,18,20,23,25,28 and the
intervals above, submission reviewed December 2026, Zenodo
10.5281/zenodo.25512852); Zenodo/DataCite-style web search by problem
number and "M_17 M_18"; OEIS search by the M_n terms (no sequence found
for this function); December 2026 claims. No lower bound above
31/34/38/41 for n=17..20 was found. This is a search report, not proof
of priority; erdosproblems.com was not read directly.

## References
- Erdős Problem a Day, submission on #1097 (PARTIAL, Dec 2026):
  https://erdosproblemaday.com/submission/vutzas — exact M_8..M_16,
  intervals for 17..20, extremal sets used as seeds.
- Erdős Problem a Day, working report #1097 (27 Jul 2026):
  https://erdosproblemaday.com/report/1097 — exact M_1..M_7.
- T. F. Bloom, Erdős Problem #1097, https://www.erdosproblems.com/1097
  (statement and exponent bounds, via search snippet).
