# Data Diagnostics — hc-tax-paper-2
Generated: 2026-04-29 11:29:46

## 1. Panel Dimensions
- Observations: 46,201
- Unique institutions: 3,104
- Years: 2001-2021 (21 years)
- Balance: Unbalanced

## 2. Treatment Group Sizes
- Institutions in treated states (eventual repealers): 492
- Institutions in control states: 2,616

### Treated states — institution counts
```
stabbr
OH    151
IN     92
NC     92
TN     84
NJ     64
DE      9
```

### All states — institution counts (top 20)
```
stabbr
CA    309
NY    245
FL    196
TX    181
OH    151
IL    119
GA    104
VA    104
MO     99
MA     96
NC     92
IN     92
MN     87
TN     84
WA     79
WI     77
CO     70
AZ     65
NJ     64
KY     55
```

## 3. Tuition Summary by Year
```
         mean   median  count
year                         
2001  11873.0  10912.0   1853
2002  12578.0  11726.0   1939
2003  13326.0  12299.0   2006
2004  14253.0  13460.0   1998
2005  14978.0  13998.0   2060
2006  15708.0  14757.0   2102
2007  16507.0  15506.0   2140
2008  17366.0  16255.0   2181
2009  18001.0  16682.0   2228
2010  18509.0  16942.0   2314
2011  19002.0  17478.0   2384
2012  19586.0  17796.0   2435
2013  20023.0  17856.0   2471
2014  20592.0  18048.0   2443
2015  21103.0  18048.0   2444
2016  21851.0  18508.0   2301
2017  22410.0  19009.0   2285
2018  23046.0  19467.0   2226
2019  23711.0  19978.0   2149
2020  24107.0  20381.0   2125
2021  24415.0  20450.0   2117
```

## 4. Tuition by Selectivity (tier <= 3)
```
              mean   median  count
selective                         
0          18205.0  16075.0  44704
1          39262.0  39545.0   1497
```

## 5. Missing Data Summary
```
                n_missing  pct_missing
pell_share          46201        100.0
repeal_year         38813         84.0
time_to_repeal      38813         84.0
et_threshold_M      27984         60.6
tier                27431         59.4
tier_name           27431         59.4
par_top1pc          27431         59.4
par_top10pc         27431         59.4
par_q1              27431         59.4
mr_kq5_pq1          27431         59.4
```

## 6. Tier Distribution (unique institutions)
```
tier
1.0      11
2.0      50
3.0      12
4.0      56
5.0     246
6.0     409
7.0      59
8.0      55
9.0      41
10.0     16
11.0      1
```

