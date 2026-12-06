# Data quality report

Checks: **16 PASS, 0 FAIL, 23 INFO**

| Check | Status | Detail |
|---|---|---|
| SECOM rows = 1567 | PASS | 1567 |
| SECOM sensors = 590 | PASS | 590 |
| SECOM failures = 104 | PASS | 104 |
| SECOM time range Jul-Oct 2008 | PASS | 2008-07-19 11:55:00 -> 2008-10-17 06:07:00 |
| SECOM sorted by time | PASS |  |
| SECOM no infinite values | PASS |  |
| SECOM original file order == time order | INFO | True |
| SECOM duplicate timestamps | INFO | 33 |
| SECOM fully duplicated sensor rows | INFO | 0 |
| SECOM cells missing (all data) | INFO | 4.54% |
| SECOM rows with >=1 missing | INFO | 1567 / 1567 |
| SECOM sensors >50% missing (train) | INFO | 24 |
| SECOM constant sensors (train) | INFO | 122 |
| SECOM constant in train but varying later | INFO | 6 |
| SECOM co-missing blocks (>=2 sensors, identical NaN rows) | INFO | 11 blocks, sizes [36, 12, 12, 8, 8, 7, 4, 4, 4, 4, 4] |
| SECOM train | INFO | n=1097 fails=78 rate=7.1% 2008-07-19 -> 2008-09-26 |
| SECOM val | INFO | n=235 fails=17 rate=7.2% 2008-09-26 -> 2008-10-05 |
| SECOM test | INFO | n=235 fails=9 rate=3.8% 2008-10-05 -> 2008-10-17 |
| SECOM splits are time-disjoint | PASS |  |
| WM rows = 811,457 | PASS | 811,457 |
| WM labeled = 172,950 | PASS | 172,950 |
| WM all map values in {0,1,2} | PASS |  |
| WM labels in known 9 classes | PASS | ['Center', 'Donut', 'Edge-Loc', 'Edge-Ring', 'Loc', 'Near-full', 'Random', 'Scratch', 'none'] |
| WM resized maps aligned with labels | PASS |  |
| WM resized values in {0,1,2} | PASS |  |
| WM wafer_index in 1..25 | PASS | 1..25 |
| WM maps with zero dies | INFO | 0 |
| WM distinct original shapes | INFO | 632 |
| WM duplicate (lot, wafer_index) pairs | INFO | 0 |
| WM labeled lots | INFO | 10,762 |
| WM no lot appears in two splits | PASS | violations=0 |
| WM train size | INFO | 120,395 (69.6%) |
| WM val size | INFO | 26,508 (15.3%) |
| WM test size | INFO | 26,047 (15.1%) |
| WM every class present in every split | PASS |  |
| WM labeled maps sharing an identical map with another | INFO | 6,507 |
| WM identical maps with DIFFERENT labels (label noise) | INFO | 14 |
| WM identical maps spread across splits | INFO | 1607 |
|   ...of which involve a defect class (not 'none') | INFO | 48 |
