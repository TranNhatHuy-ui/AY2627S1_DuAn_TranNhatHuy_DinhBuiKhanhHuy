# Ablation results (medians over repetitions)

Cells are `runtime (s) / join calls`; for HAEIMiner the second number is database scans. `timeout` = the run did not finish within the time limit.


## Pruning variants - chess

| Variant | minae 50 | minae 20 | minae 10 | minae 5 |
|---|---|---|---|---|
| *HAEIs found* | 158 | 474 | 1,155 | 3,248 |
| FULL | 0.29 / 277 | 0.45 / 880 | 0.82 / 2,489 | 2.57 / 10,301 |
| NO_EAECP | 0.28 / 312 | 0.41 / 934 | 0.76 / 2,890 | 2.50 / 12,019 |
| NO_MAEP | 0.40 / 949 | 0.96 / 4,106 | 3.59 / 18,151 | 24.70 / 127,325 |
| NEITHER | 0.39 / 1,167 | 0.95 / 4,505 | 3.55 / 19,603 | 23.93 / 137,098 |
| HAEIMiner_mem | 0.17 / 8 | 0.34 / 9 | 1.20 / 10 | 8.37 / 12 |
| HAEIMiner_disk | 0.60 / 8 | 0.65 / 9 | 1.64 / 10 | 8.82 / 12 |

## Pruning variants - mushroom

| Variant | minae 10 | minae 5 | minae 3 | minae 2 | minae 1 |
|---|---|---|---|---|---|
| *HAEIs found* | 121 | 286 | 581 | 1,158 | 5,494 |
| FULL | 0.73 / 249 | 0.85 / 1,141 | 1.49 / 3,852 | 2.72 / 10,693 | 9.42 / 54,423 |
| NO_EAECP | 0.51 / 1,065 | 1.00 / 3,937 | 1.75 / 9,697 | 3.41 / 22,483 | 9.75 / 103,063 |
| NO_MAEP | 0.66 / 482 | 1.29 / 3,014 | 3.27 / 12,176 | 7.65 / 37,745 | 29.69 / 234,350 |
| NEITHER | 0.72 / 2,412 | 1.68 / 9,074 | 3.90 / 28,660 | 8.70 / 79,251 | 28.99 / 472,660 |
| HAEIMiner_mem | 0.22 / 6 | 0.46 / 7 | 0.98 / 8 | 2.21 / 10 | 9.59 / 13 |
| HAEIMiner_disk | 0.53 / 6 | 0.79 / 7 | 1.45 / 8 | 2.70 / 10 | 11.49 / 13 |

## Pruning variants - foodmart

| Variant | minae 5 | minae 2 | minae 1 | minae 0.5 | minae 0.2 |
|---|---|---|---|---|---|
| *HAEIs found* | 592 | 1,923 | 2,629 | 3,387 | 5,433 |
| FULL | 0.13 / 688 | 0.11 / 1,757 | 0.14 / 2,203 | 0.18 / 2,944 | 0.24 / 6,041 |
| NO_EAECP | 0.13 / 47,911 | 0.14 / 106,203 | 0.25 / 270,732 | 0.48 / 791,067 | 0.56 / 1,342,412 |
| NO_MAEP | 0.11 / 877 | 0.12 / 2,115 | 0.16 / 2,480 | 0.20 / 3,515 | 0.24 / 7,938 |
| NEITHER | 0.14 / 125,298 | 0.25 / 312,765 | 0.35 / 601,879 | 0.55 / 1,231,684 | 0.62 / 1,993,861 |
| HAEIMiner_mem | 0.15 / 5 | 0.17 / 6 | 0.28 / 6 | 0.47 / 6 | 0.56 / 7 |
| HAEIMiner_disk | 0.29 / 5 | 0.25 / 6 | 0.38 / 6 | 0.55 / 6 | 0.66 / 7 |

## Pruning variants - accidents

| Variant | minae 800 | minae 400 | minae 200 | minae 100 |
|---|---|---|---|---|
| *HAEIs found* | 3 | 19 | 144 | 1,656 |
| FULL | 8.00 / 0 | 16.36 / 296 | 64.74 / 2,111 | 327.18 / 15,360 |
| NO_EAECP | 5.57 / 0 | 14.35 / 375 | 64.59 / 2,582 | 334.36 / 16,957 |
| NO_MAEP | 8.94 / 28 | 99.64 / 3,159 | 637.76 / 30,684 | timeout |
| NEITHER | 18.67 / 524 | 108.53 / 4,135 | 653.56 / 33,375 | timeout |
| HAEIMiner_mem | 4.16 / 4 | 24.71 / 6 | 212.99 / 8 | timeout |
| HAEIMiner_disk | 10.20 / 4 | 34.48 / 6 | 226.36 / 8 | timeout |

## Stand-alone contribution of each pruning strategy (join calls, % change vs NEITHER)

| Dataset | minae | NEITHER | MAEP only (NO_EAECP) | EAECP only (NO_MAEP) | Both (FULL) |
|---|---|---|---|---|---|
| chess | 50 | 1,167 | 312 (-73%) | 949 (-19%) | 277 (-76%) |
| chess | 20 | 4,505 | 934 (-79%) | 4,106 (-9%) | 880 (-80%) |
| chess | 10 | 19,603 | 2,890 (-85%) | 18,151 (-7%) | 2,489 (-87%) |
| chess | 5 | 137,098 | 12,019 (-91%) | 127,325 (-7%) | 10,301 (-92%) |
| mushroom | 10 | 2,412 | 1,065 (-56%) | 482 (-80%) | 249 (-90%) |
| mushroom | 5 | 9,074 | 3,937 (-57%) | 3,014 (-67%) | 1,141 (-87%) |
| mushroom | 3 | 28,660 | 9,697 (-66%) | 12,176 (-58%) | 3,852 (-87%) |
| mushroom | 2 | 79,251 | 22,483 (-72%) | 37,745 (-52%) | 10,693 (-87%) |
| mushroom | 1 | 472,660 | 103,063 (-78%) | 234,350 (-50%) | 54,423 (-88%) |
| foodmart | 5 | 125,298 | 47,911 (-62%) | 877 (-99%) | 688 (-99%) |
| foodmart | 2 | 312,765 | 106,203 (-66%) | 2,115 (-99%) | 1,757 (-99%) |
| foodmart | 1 | 601,879 | 270,732 (-55%) | 2,480 (-100%) | 2,203 (-100%) |
| foodmart | 0.5 | 1,231,684 | 791,067 (-36%) | 3,515 (-100%) | 2,944 (-100%) |
| foodmart | 0.2 | 1,993,861 | 1,342,412 (-33%) | 7,938 (-100%) | 6,041 (-100%) |
| accidents | 800 | 524 | 0 (-100%) | 28 (-95%) | 0 (-100%) |
| accidents | 400 | 4,135 | 375 (-91%) | 3,159 (-24%) | 296 (-93%) |
| accidents | 200 | 33,375 | 2,582 (-92%) | 30,684 (-8%) | 2,111 (-94%) |

## Runtime ratios per threshold

`NO_EAECP / FULL` above 1: EAECP pays for building EAECS; below 1: it does not. `HAEIMiner_mem / FULL` above 1: MAEI is faster than the two-phase baseline. `timeout` = the baseline did not finish.

| Dataset | minae | NO_EAECP / FULL | HAEIMiner_mem / FULL |
|---|---|---|---|
| chess | 50 | 0.97 | 0.59 |
| chess | 20 | 0.91 | 0.76 |
| chess | 10 | 0.93 | 1.46 |
| chess | 5 | 0.97 | 3.25 |
| mushroom | 10 | 0.69 | 0.30 |
| mushroom | 5 | 1.17 | 0.54 |
| mushroom | 3 | 1.18 | 0.66 |
| mushroom | 2 | 1.25 | 0.81 |
| mushroom | 1 | 1.04 | 1.02 |
| foodmart | 5 | 0.95 | 1.15 |
| foodmart | 2 | 1.33 | 1.55 |
| foodmart | 1 | 1.78 | 2.05 |
| foodmart | 0.5 | 2.63 | 2.58 |
| foodmart | 0.2 | 2.31 | 2.33 |
| accidents | 800 | 0.70 | 0.52 |
| accidents | 400 | 0.88 | 1.51 |
| accidents | 200 | 1.00 | 3.29 |
| accidents | 100 | 1.02 | timeout |

## Item ordering (FULL, middle threshold) - join calls / runtime (s)

| Order | chess | mushroom | foodmart | accidents |
|---|---|---|---|---|
| AEUB_ASC | 880 / 0.44 | 1,141 / 0.84 | 1,757 / 0.11 | 296 / 18.22 |
| AEUB_DESC | 5,677 / 1.08 | 3,557 / 1.44 | 1,913 / 0.13 | 1,983 / 101.21 |
| INVESTMENT_ASC | 4,861 / 0.98 | 2,237 / 1.01 | 1,914 / 0.12 | 511 / 31.39 |
| RANDOM | 1,861 / 0.58 | 2,485 / 1.29 | 1,872 / 0.12 | 825 / 46.84 |

## DFS vs BFS (FULL, middle threshold) - join calls / runtime (s) / extra heap (MB)

| Traversal | chess | mushroom | foodmart | accidents |
|---|---|---|---|---|
| DFS | 880 / 0.44 / 67.5 | 1,141 / 0.84 / 78.5 | 1,757 / 0.11 / 19.6 | 296 / 18.43 / 993.5 |
| BFS | 880 / 0.44 / 68.0 | 1,141 / 1.00 / 103.6 | 1,757 / 0.11 / 19.6 | 296 / 24.41 / 3126.2 |

## Extra peak heap (MB) at each dataset's lowest tested threshold

| Variant | chess | mushroom | foodmart | accidents |
|---|---|---|---|---|
| FULL | 77.5 | 105.5 | 59.2 | 1932.1 |
| NO_EAECP | 77.2 | 98.9 | 68.4 | 2011.9 |
| NO_MAEP | 122.0 | 136.5 | 60.6 | 1928.2 |
| NEITHER | 131.7 | 147.0 | 69.8 | 2038.5 |
| HAEIMiner_mem | 69.5 | 75.6 | 195.8 | 326.1 |
| HAEIMiner_disk | 73.7 | 76.8 | 222.9 | 481.3 |

## Scalability (fraction of transactions used) - runtime (s) / extra heap (MB)


**chess** (minae 20)

| Variant | 20% | 40% | 60% | 80% | 100% |
|---|---|---|---|---|---|
| FULL | 0.08 / 15.5 | 0.15 / 36.0 | 0.25 / 62.0 | 0.33 / 67.5 | 0.45 / 67.6 |
| NEITHER | 0.10 / 21.0 | 0.25 / 63.4 | 0.42 / 68.4 | 0.63 / 72.4 | 0.87 / 74.6 |
| HAEIMiner_mem | 0.06 / 7.3 | 0.11 / 12.8 | 0.17 / 18.2 | 0.24 / 23.7 | 0.40 / 29.2 |
| HAEIMiner_disk | 0.14 / 34.6 | 0.24 / 67.5 | 0.35 / 67.5 | 0.46 / 68.8 | 0.60 / 68.0 |

**mushroom** (minae 5)

| Variant | 20% | 40% | 60% | 80% | 100% |
|---|---|---|---|---|---|
| FULL | 0.11 / 23.7 | 0.30 / 68.4 | 0.47 / 70.7 | 0.61 / 70.9 | 0.87 / 79.1 |
| NEITHER | 0.12 / 23.7 | 0.41 / 67.5 | 0.80 / 74.7 | 1.10 / 77.3 | 1.73 / 78.9 |
| HAEIMiner_mem | 0.06 / 10.0 | 0.13 / 18.2 | 0.21 / 27.8 | 0.31 / 36.0 | 0.48 / 44.2 |
| HAEIMiner_disk | 0.15 / 42.9 | 0.29 / 67.5 | 0.46 / 68.4 | 0.56 / 69.0 | 0.81 / 71.4 |

**foodmart** (minae 2)

| Variant | 20% | 40% | 60% | 80% | 100% |
|---|---|---|---|---|---|
| FULL | 0.04 / 7.3 | 0.06 / 10.0 | 0.07 / 12.8 | 0.09 / 15.5 | 0.11 / 19.6 |
| NEITHER | 0.06 / 10.0 | 0.09 / 21.0 | 0.12 / 30.5 | 0.16 / 38.7 | 0.26 / 47.0 |
| HAEIMiner_mem | 0.07 / 15.5 | 0.09 / 25.1 | 0.11 / 33.3 | 0.15 / 44.2 | 0.17 / 56.1 |
| HAEIMiner_disk | 0.09 / 22.3 | 0.13 / 36.0 | 0.16 / 48.3 | 0.20 / 64.7 | 0.25 / 68.4 |

**accidents** (minae 400)

| Variant | 20% | 40% | 60% | 80% | 100% |
|---|---|---|---|---|---|
| FULL | 0.97 / 76.7 | 3.51 / 194.1 | 5.32 / 308.0 | 14.03 / 743.8 | 20.59 / 1079.7 |
| NEITHER | 0.96 / 72.3 | 6.82 / 389.1 | 20.24 / 728.7 | 59.64 / 1093.0 | 127.03 / 1449.8 |
| HAEIMiner_mem | 0.61 / 80.9 | 1.56 / 110.5 | 4.72 / 142.8 | 11.43 / 221.1 | 29.81 / 315.6 |
| HAEIMiner_disk | 1.74 / 103.0 | 4.23 / 221.0 | 10.76 / 242.5 | 22.48 / 260.5 | 42.64 / 412.1 |

## Efficiency values of the mined itemsets

`ae(X)` is the average efficiency, `e(X) = ae(X)·|X|` the efficiency (utility / investment). "Agree" means that every configuration compared found exactly the same set of itemsets (same fingerprint) and the same total of ae(X) (relative difference below 1e-9).

| Dataset | minae | Itemsets | ae min | ae mean | ae max | e(X) mean | e(X) max | Mean size (max) | Configurations compared | Agree? |
|---|---|---|---|---|---|---|---|---|---|---|
| chess | 50 | 158 | 50.17 | 136.4 | 908.8 | 336.8 | 908.8 | 3.01 (6) | 6 | yes |
| chess | 20 | 474 | 20.01 | 65.37 | 908.8 | 189.1 | 908.8 | 3.61 (7) | 10 | yes |
| chess | 10 | 1,155 | 10.01 | 34.79 | 908.8 | 112.4 | 908.8 | 4.07 (7) | 6 | yes |
| chess | 5 | 3,248 | 5 | 16.66 | 908.8 | 60.09 | 908.8 | 4.48 (8) | 6 | yes |
| foodmart | 5 | 592 | 5 | 46.4 | 1038 | 49.24 | 1038 | 1.42 (3) | 6 | yes |
| foodmart | 2 | 1,923 | 2 | 16.48 | 1038 | 19.73 | 1038 | 1.90 (4) | 10 | yes |
| foodmart | 1 | 2,629 | 1 | 12.45 | 1038 | 15.28 | 1038 | 1.95 (5) | 6 | yes |
| foodmart | 0.5 | 3,387 | 0.5 | 9.821 | 1038 | 12.13 | 1038 | 1.90 (5) | 6 | yes |
| foodmart | 0.2 | 5,433 | 0.2001 | 6.24 | 1038 | 7.807 | 1038 | 2.00 (5) | 6 | yes |
| mushroom | 10 | 121 | 10.24 | 137.2 | 3880 | 209 | 3880 | 2.29 (4) | 6 | yes |
| mushroom | 5 | 286 | 5.014 | 61.92 | 3880 | 98.32 | 3880 | 2.44 (4) | 10 | yes |
| mushroom | 3 | 581 | 3 | 32.4 | 3880 | 53.9 | 3880 | 2.66 (5) | 6 | yes |
| mushroom | 2 | 1,158 | 2.001 | 17.44 | 3880 | 30.86 | 3880 | 2.95 (6) | 6 | yes |
| mushroom | 1 | 5,494 | 1 | 4.706 | 3880 | 10.59 | 3880 | 3.80 (7) | 6 | yes |

Agreement checked in 14 groups (dataset, threshold, fraction of the data): 14 agree, 0 do not.

## Runtime spread and significance (pruning experiment, FULL vs another variant)

Cells are `mean ± std` of runtime in seconds over the repetitions (n = number of repetitions). `t` and `p` come from Welch's t-test (p < 0.05: the difference is unlikely to be random noise). `-` = fewer than 2 repetitions, so no test is possible.

| Dataset | minae | FULL (s) | NEITHER (s) | t | p | HAEIMiner_mem (s) | t | p |
|---|---|---|---|---|---|---|---|---|
| chess | 50 | 0.29 (n=1) | 0.39 (n=1) | - | - | 0.17 (n=1) | - | - |
| chess | 20 | 0.45 ± 0.00 (n=2) | 0.95 ± 0.03 (n=2) | 24.8 | 0.0214 | 0.34 ± 0.01 (n=2) | -14.6 | 0.0124 |
| chess | 10 | 0.82 ± 0.00 (n=2) | 3.55 ± 0.03 (n=2) | 129.6 | 0.00469 | 1.20 ± 0.01 (n=2) | 35.6 | 0.0156 |
| chess | 5 | 2.58 ± 0.02 (n=3) | 24.16 ± 0.43 (n=3) | 86.1 | 0.00013 | 8.43 ± 0.13 (n=3) | 76.0 | 0.000118 |
| mushroom | 10 | 0.73 (n=1) | 0.72 (n=1) | - | - | 0.22 (n=1) | - | - |
| mushroom | 5 | 0.85 ± 0.01 (n=2) | 1.68 ± 0.03 (n=2) | 33.1 | 0.0119 | 0.46 ± 0.02 (n=2) | -21.5 | 0.0134 |
| mushroom | 3 | 1.49 ± 0.05 (n=2) | 3.90 ± 0.10 (n=2) | 31.2 | 0.00515 | 0.98 ± 0.01 (n=2) | -14.8 | 0.0302 |
| mushroom | 2 | 2.75 ± 0.07 (n=3) | 8.72 ± 0.25 (n=3) | 39.3 | 0.000241 | 2.19 ± 0.03 (n=3) | -12.0 | 0.00188 |
| mushroom | 1 | 9.44 ± 0.13 (n=3) | 29.38 ± 0.86 (n=3) | 39.8 | 0.000476 | 9.56 ± 0.06 (n=3) | 1.5 | 0.236 |
| foodmart | 5 | 0.13 (n=1) | 0.14 (n=1) | - | - | 0.15 (n=1) | - | - |
| foodmart | 2 | 0.11 ± 0.00 (n=2) | 0.25 ± 0.02 (n=2) | 8.2 | 0.0769 | 0.17 ± 0.00 (n=2) | 19.7 | 0.0323 |
| foodmart | 1 | 0.14 ± 0.00 (n=2) | 0.35 ± 0.02 (n=2) | 17.9 | 0.0301 | 0.28 ± 0.01 (n=2) | 17.7 | 0.0258 |
| foodmart | 0.5 | 0.18 ± 0.00 (n=3) | 0.55 ± 0.01 (n=3) | 69.8 | 0.000137 | 0.47 ± 0.00 (n=3) | 107.4 | 1.28e-05 |
| foodmart | 0.2 | 0.24 ± 0.01 (n=3) | 0.63 ± 0.00 (n=3) | 62.5 | 3.81e-05 | 0.56 ± 0.00 (n=3) | 54.5 | 0.000226 |
| accidents | 800 | 8.00 (n=1) | 18.67 (n=1) | - | - | 4.16 (n=1) | - | - |
| accidents | 400 | 16.36 (n=1) | 108.53 (n=1) | - | - | 24.71 (n=1) | - | - |
| accidents | 200 | 64.74 (n=1) | 653.56 (n=1) | - | - | 212.99 (n=1) | - | - |
| accidents | 100 | 327.18 (n=1) | - | - | - | - | - | - |
