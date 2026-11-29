# Outlier Analysis

**Generated:** 2026-11-29T20:57:24Z from `data/outlier_video_database.json` (500 scored videos; 468 niche-relevant after excluding false positives; 327 flagged outliers). Method and score components are stored with every record.

## Method (verbatim from the scoring script)
```
Transparent outlier scoring over data/video_database.json -> data/outlier_video_database.json
Every record stores the underlying measurements; the score is a documented combination, not a probability.

Measurements (null when not computable):
  views_to_subs            = views / channel_subscribers_at_collection          (needs subs >= 1000)
  views_to_channel_median  = views / median views of ALL listed channel videos  (needs >= 8 listed videos)
  views_per_day            = views / age_days
  vpd_percentile           = percentile of views_per_day within this database
  channel_outlier_rate     = share of the channel's listed videos with views >= 3x channel median (repeatability)
Score (0-100):
  absolute_reach   0-30 : log10 scale, 10K views -> 0, 1M views -> 30 (capped)
  channel_multiple 0-30 : log10 scale, 1x median -> 0, 10x -> 30 (capped)   [15 if median unavailable and views>=100K, else 0]
  subs_ratio       0-20 : log10 scale, 0.5x subs -> 0, 5x subs -> 20 (capped)  [0 if unavailable]
  recency          0-10 : <=90d 10, <=180d 7, <=365d 4, else 0
  velocity         0-10 : vpd_percentile/10
Tier: 1M+, 500K+, 250K+, 100K+, <100K
Flag outlier=True when score >= 55, or (views >= 100K and channel_multiple >= 3x), or (views >= 50K and subs_ratio >= 3x and age <= 365d).
Caveat: a high views/subs ratio on a channel with < 1,000 subs or < 8 videos is NOT treated as evidence.
```

## View tiers (all scored videos)

| Tier | Count |
|---|---|
| 1M+ | 121 |
| 500K+ | 85 |
| 250K+ | 94 |
| 100K+ | 169 |
| <100K | 31 |

## Top 60 niche-relevant videos by outlier score

| # | Score | Views | ×channel median | ×subs | Age (d) | Len | Channel | Title |
|---|---|---|---|---|---|---|---|---|
| 1 | 100.0 | 19,722,587 | 17.93 | 26.44 | 35 | 137m | Lifeder | [CHINESE MEGASTRUCTURES | Wonders of Engineering](https://www.youtube.com/watch?v=7wLhJ7q7By4) |
| 2 | 99.9 | 1,589,866 | 51.29 | 14.2 | 3 | 27m | Prime Insights | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=qTgOK9NrYjg) |
| 3 | 99.8 | 3,203,275 | 460.9 | 8.7 | 29 | 158m | Machines TV | [WOW!! 😱 EXTREME LAND FILLING SUCCESS! KOMATSU Bulldozer & Heavy Dump T](https://www.youtube.com/watch?v=HS51IziSUwY) |
| 4 | 99.6 | 3,487,785 | 20.4 | 9.91 | 47 | 21m | Miracle Process | [Inside a Chinese PC Power Supply Factory How It's Made](https://www.youtube.com/watch?v=vU8Xr4NVeww) |
| 5 | 96.2 | 2,827,725 | 16.54 | 8.03 | 100 | 86m | Miracle Process | [4 Incredible Chinese Mega Factories You Must See](https://www.youtube.com/watch?v=hk3S71ViRJo) |
| 6 | 96.0 | 2,884,196 | 72.1 | 28.84 | 113 | 32m | Frengen Engineering | [I Bought 20 Tons of Mini Excavators from China, and THIS Arrived!](https://www.youtube.com/watch?v=MhABdAVExhA) |
| 7 | 95.9 | 556,832 | 17.96 | 4.97 | 5 | 29m | Prime Insights | [China's New Humanoid Robot Is Shocking The Entire World!](https://www.youtube.com/watch?v=5iFsRHIfTUQ) |
| 8 | 95.2 | 520,083 | 107.23 | 21.31 | 10 | 22m | The China Reporter | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=31DGbn2w7zo) |
| 9 | 95.1 | 1,268,586 | 874.89 | 38.44 | 134 | 31m | Hidden World Docs | [China Built an Underwater Tunnel So Insane Even Americans Can't Believ](https://www.youtube.com/watch?v=y7GFrNHSZ4E) |
| 10 | 93.7 | 497,116 | 26.16 | 17.5 | 50 | 139m | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=gvo1jA-buxc) |
| 11 | 93.4 | 12,085,783 | 1738.96 | 32.84 | 269 | 71m | Machines TV | [WOW!! Amazingly Excavator Clearing Forest Hit Big Snake, Excavator KOB](https://www.youtube.com/watch?v=lxDNrvxNWe8) |
| 12 | 91.8 | 1,006,177 | 5.64 | 5.72 | 33 | 15m | NextGen Manufacturin | [How China Built the Impossible Underwater Hotel that Goes 88 Metres Un](https://www.youtube.com/watch?v=X75zy6j-p4w) |
| 13 | 91.7 | 2,057,713 | 108.3 | 72.45 | 286 | 31m | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=xmoce97yH88) |
| 14 | 91.3 | 1,730,343 | 9.69 | 9.83 | 236 | 14m | NextGen Manufacturin | [How China Built an Impossible Bridge Above the Clouds](https://www.youtube.com/watch?v=OojAbcSArJU) |
| 15 | 91.0 | 1,597,686 | 50.72 | 23.43 | 317 | 23m | Extreme Machines | [The BIGGEST INDUSTRIAL MACHINES ever built by mankind — MUST-SEE!](https://www.youtube.com/watch?v=iVjEOVhxE1Q) |
| 16 | 90.9 | 613,775 | 423.29 | 18.6 | 121 | 34m | Hidden World Docs | [China Built a Highway That Disappears Into the Sea Even Americans Can'](https://www.youtube.com/watch?v=-0j6EVvAzHg) |
| 17 | 90.6 | 1,402,945 | 8.2 | 3.99 | 145 | 19m | Miracle Process | [Inside China's Giant Electric Motor Factory](https://www.youtube.com/watch?v=TVEPni8WJOg) |
| 18 | 90.4 | 1,109,924 | 11.87 | 21.51 | 276 | 68m | Tech Vibe | [Heavy Machinery At Another Level | Extreme Logging Operations](https://www.youtube.com/watch?v=HZ3qElALX-E) |
| 19 | 90.2 | 1,004,984 | 41.87 | 15.27 | 265 | 19m | Military Factory | [How China Built an Impossible Highway Along Vertical Cliffs (Full Proc](https://www.youtube.com/watch?v=_HuxxJmgwl0) |
| 20 | 90.0 | 1,201,729 | 30.04 | 12.02 | 331 | 30m | Frengen Engineering | [Inside One of China’s Largest Mini Excavator Factories – How They Do I](https://www.youtube.com/watch?v=uzPrIa75Ga4) |
| 21 | 89.7 | 1,075,997 | 11.51 | 20.85 | 336 | 44m | Tech Vibe | [100 Most Dangerous And Biggest Heavy Equipment Machines Working At Ano](https://www.youtube.com/watch?v=G3PRr4v9s4U) |
| 22 | 89.6 | 933,284 | 5.23 | 5.3 | 79 | 17m | NextGen Manufacturin | [How Elon Musk is Building the World’s Most Impossible Chip Factory](https://www.youtube.com/watch?v=4JLHUHkOC5s) |
| 23 | 89.3 | 852,000 | 39.63 | 6.98 | 218 | 11m | History Expoxed | [China’s Mega Machines Are Redefining Modern Engineering](https://www.youtube.com/watch?v=vyrp03YGrdA) |
| 24 | 89.2 | 11,178,474 | 10.16 | 14.98 | 394 | 70m | Lifeder | [CHINESE FUTURISTIC ENGINEERING: The most amazing wonders](https://www.youtube.com/watch?v=e0gzOU6O-jI) |
| 25 | 88.6 | 5,613,948 | 140.35 | 56.14 | 401 | 18m | Frengen Engineering | [I Bought a Mini Excavator From China and THIS Arrived!](https://www.youtube.com/watch?v=mJ8kgZoNGjg) |
| 26 | 88.5 | 523,873 | 361.29 | 15.87 | 169 | 35m | Hidden World Docs | [China Built the World's Best Ideas So Big Even Americans Can't Believe](https://www.youtube.com/watch?v=YSyyHL2WQlI) |
| 27 | 88.4 | 8,238,910 | 48.18 | 23.41 | 724 | 19m | Miracle Process | [Inside the Chinese Factory The Fascinating Mass Production Journey of ](https://www.youtube.com/watch?v=RIk2X0GPnqI) |
| 28 | 88.3 | 3,389,909 | 10.97 | 2.09 | 139 | 28m | Megaprojects | [3D-Printed Houses Are Already Failing](https://www.youtube.com/watch?v=nRLqld_jD_g) |
| 29 | 88.0 | 6,065,224 | 42.71 | 10.57 | 723 | 50m | Free Documentary - E | [Caterpillar Manufacturing: Inside the Factories Building Behemoths | F](https://www.youtube.com/watch?v=6I6D3TT5Vmk) |
| 30 | 88.0 | 4,686,296 | 33.0 | 8.16 | 546 | 50m | Free Documentary - E | [Construction of the Largest Container Ship Ever Built | Mega Projects ](https://www.youtube.com/watch?v=xTr39yYKFu0) |
| 31 | 87.3 | 373,937 | 9.35 | 3.74 | 71 | 25m | Frengen Engineering | [Another 20 Tons From China! This 3-Ton Excavator Is Seriously Impressi](https://www.youtube.com/watch?v=QERQMVpLHuI) |
| 32 | 87.2 | 3,860,617 | 12.22 | 10.58 | 696 | 151m | SatisFactory Process | [Made in China 2.0: Top 10 Factory Processes You Must See](https://www.youtube.com/watch?v=RKMaXcA0ISk) |
| 33 | 86.8 | 235,739 | 347.95 | 43.66 | 61 | 19m | China Next | [China's $15,000 Smart Tractor Just Destroyed John Deere's Monopoly](https://www.youtube.com/watch?v=eM3SygETyyg) |
| 34 | 86.6 | 4,782,622 | 93.78 | 4.16 | 484 | 17m | FRAME | [Inside Factory Producing World's Largest European Aircraft](https://www.youtube.com/watch?v=EWbEXCrdRYk) |
| 35 | 86.5 | 3,040,619 | 21.41 | 5.3 | 707 | 53m | Free Documentary - E | [Inside Liebherr: Creating the Largest Mobile Cranes in the World | FD ](https://www.youtube.com/watch?v=fxm9NCe4anc) |
| 36 | 86.4 | 754,320 | 8.77 | 1.73 | 29 | 25m | EbikeSchool.com | [What 5 Years Did to My $2,000 Chinese Electric Truck](https://www.youtube.com/watch?v=JIPXsvWPcGI) |
| 37 | 86.2 | 229,743 | 54.7 | 21.27 | 69 | 10m | JEFFSCAVATOR | [The Real Reason China Can Sell a $4,000 Excavator](https://www.youtube.com/watch?v=s8ZxURYGaUo) |
| 38 | 85.9 | 486,169 | 12.47 | 3.74 | 131 | 24m | Snap Shift | [China Is Printing Entire Buildings Like Lego — Then Stacking Them In 2](https://www.youtube.com/watch?v=cyh2UimDWjw) |
| 39 | 85.8 | 504,460 | 12.93 | 3.88 | 169 | 20m | Snap Shift | [China Built The World's Largest Building — And Put A Beach Inside It](https://www.youtube.com/watch?v=XVywvmCp4Ng) |
| 40 | 85.7 | 2,193,688 | 23.46 | 42.51 | 707 | 40m | Tech Vibe | [70 Most Expensive Heavy Equipment Machines Working At Another Level ▶4](https://www.youtube.com/watch?v=u0WD6ApD7fI) |
| 41 | 85.4 | 1,142,275 | 6.4 | 6.49 | 204 | 16m | NextGen Manufacturin | [How China Built the World’s Biggest Train Station on Top of a Mountain](https://www.youtube.com/watch?v=F9e5RlfHfbw) |
| 42 | 85.2 | 321,692 | 76.59 | 29.79 | 104 | 8m | JEFFSCAVATOR | [How a $4,000 Chinese Excavator Changed an Entire Industry](https://www.youtube.com/watch?v=lm4UVGU6qBY) |
| 43 | 85.0 | 6,866,893 | 5.49 | 6.8 | 313 | 24m | D.Machinery | [30 Minutes Of Amazing Continuous Production Machinery & Most Admirable](https://www.youtube.com/watch?v=seS7xDj9fq4) |
| 44 | 84.7 | 7,433,203 | n/a | 8.64 | 79 | 27m | Maxinomics | [China Found Something Better Than Oil](https://www.youtube.com/watch?v=BXLGV0Sj0n8) |
| 45 | 84.7 | 2,555,424 | n/a | 104.73 | 32 | 24m | Dentro del Mecanismo | [Las 5 Máquinas Más Gigantes de China que No Existen en Ningún Otro Lug](https://www.youtube.com/watch?v=ZW2sv8qJAzE) |
| 46 | 84.6 | 158,794 | 19.37 | 62.03 | 35 | 28m | Elliot Harrow | [China Copied the Legendary 12-Valve Cummins — Then Made It BETTER](https://www.youtube.com/watch?v=BnIKrcU2yOQ) |
| 47 | 84.5 | 6,337,861 | 5.07 | 6.28 | 201 | 29m | D.Machinery | [30 Minutes Satisfying Video Working & Exciting Factory Machines, Ingen](https://www.youtube.com/watch?v=pKK2IFTRNpA) |
| 48 | 84.4 | 1,071,026 | n/a | 7.99 | 26 | 49m | the JaYoe Nation | [I Saw the Future of 3D Printing in Shenzhen, China](https://www.youtube.com/watch?v=3mgCDEhX_B4) |
| 49 | 84.1 | 253,056 | 28.12 | 3.32 | 54 | 16m | Mandarin Tech | [This Automated 3D House-Printing Machine Could Put Millions of Constru](https://www.youtube.com/watch?v=bVxwCGai5nM) |
| 50 | 84.0 | 1,447,024 | 18.09 | 4.67 | 688 | 20m | Mike festiva | [Chinese mini Excavator 1 Year 50 Hour Review Rippa R319 #miniexcavator](https://www.youtube.com/watch?v=Z_yJ6gCdSPQ) |
| 51 | 83.6 | 864,791 | n/a | 35.3 | 15 | 44m | Machine Activities | [Heavy SANY spreading crusher run gravel to build a road through the fi](https://www.youtube.com/watch?v=niuYHMegWdU) |
| 52 | 83.1 | 457,927 | 286.2 | 8.36 | 243 | 23m | Engineering & Machin | [🔥 20 MACHINES that NOBODY imports from CHINA because they do NOT know ](https://www.youtube.com/watch?v=Dz-vUGHWUtM) |
| 53 | 83.1 | 127,017 | 14.11 | 27.43 | 30 | 19m | China's Biggest Mach | [China’s New Railway Construction Method Is Shocking Everyone](https://www.youtube.com/watch?v=7gKCVbalcT4) |
| 54 | 83.0 | 515,102 | 24.53 | 1.56 | 85 | 28m | TESLA CAR WORLD | [$119B Elon Musk's Terafab Inside Is Impossible!](https://www.youtube.com/watch?v=JVFhi5nQRNM) |
| 55 | 82.7 | 887,220 | n/a | 37.44 | 71 | 91m | The Asian Works | [Top 6 INSANE Giant Hot Steel Rolling Factory Processes | Extreme Manuf](https://www.youtube.com/watch?v=GZpJYX9wqsY) |
| 56 | 81.2 | 368,775 | 98.34 | 9.48 | 240 | 25m | Tech In Check | [Inside BYD’s Megafactory — The World’s Most Advanced Car Factory](https://www.youtube.com/watch?v=CSgPYcwYD-w) |
| 57 | 81.1 | 783,505 | 4.39 | 4.45 | 131 | 17m | NextGen Manufacturin | [How China Is Building the Impossible $167B Dams that Triples Three Gor](https://www.youtube.com/watch?v=wjL7r4NglPA) |
| 58 | 81.0 | 2,392,604 | n/a | 6.09 | 94 | 31m | HappilyEverHanks | [You Can Buy a $535 Mini Excavator from China...](https://www.youtube.com/watch?v=gW8foxXtMNo) |
| 59 | 80.8 | 1,954,388 | n/a | 78.81 | 98 | 62m | Amazing Business Ski | [TOP 5 Mind-Blowing Recycling & Manufacturing Processes You Won't Belie](https://www.youtube.com/watch?v=78LAu6wsdgk) |
| 60 | 80.8 | 926,970 | 5.42 | 2.63 | 118 | 24m | Miracle Process | [How Concrete Houses Are Built In Just 10 Days](https://www.youtube.com/watch?v=t0TlZVIWY0M) |

## Small-channel outliers (1K–50K subs, views ≥ 3× subs, uploaded ≤ 365 days)

| Views | ×subs | Subs | Age (d) | Channel | Title |
|---|---|---|---|---|---|
| 554,166 | 290.14 | 1,910 | 17 | Mastodonte | [La Cosechadora Más Grande Del Mundo: Cómo Cosecha 100 Hectáreas En Un ](https://www.youtube.com/watch?v=UqZzRT02kg4) |
| 957,299 | 268.9 | 3,560 | 256 | Jahomes | [Life Inside The World's LARGEST Fish Factory Ship](https://www.youtube.com/watch?v=_mp_wD-2b1A) |
| 1,278,279 | 241.18 | 5,300 | 233 | ZOOMLION Mobile Cran | [🚀Witness ZOOMLION's 4,000-ton giant crane in action!](https://www.youtube.com/watch?v=5F-uXBzIepA) |
| 406,007 | 221.86 | 1,830 | 351 | Hominid Dawn | [Inside the Gold Mining Factory: How Raw Gold Is Extracted from Stone (](https://www.youtube.com/watch?v=DDAHj9XjGtU) |
| 351,649 | 184.11 | 1,910 | 14 | Mastodonte | [El Bulldozer Chino Más Grande Del Mundo. ¿De Qué Es Capaz Este Monstru](https://www.youtube.com/watch?v=9LcGy6tEKtA) |
| 318,429 | 142.16 | 2,240 | 78 | Titan Span | [China Built an Impossible 1,860-Meter Mega Bridge With 4 Main Cables](https://www.youtube.com/watch?v=kXP5JthW4Is) |
| 157,242 | 105.53 | 1,490 | 115 | Gritty Industry | [China Built a Caterpillar Killer — And It Costs Half as Much](https://www.youtube.com/watch?v=2jTOpL00puc) |
| 2,555,424 | 104.73 | 24,400 | 32 | Dentro del Mecanismo | [Las 5 Máquinas Más Gigantes de China que No Existen en Ningún Otro Lug](https://www.youtube.com/watch?v=ZW2sv8qJAzE) |
| 319,492 | 91.28 | 3,500 | 348 | NovaProcess Hub | [Inside the World’s Largest Ri Chicken Factory: Full Industrial Process](https://www.youtube.com/watch?v=sGTEtzVITME) |
| 172,691 | 90.89 | 1,900 | 20 | CarReports | [Australian Engineers Tore Down the BYD Shark 6 and Found What Nobody E](https://www.youtube.com/watch?v=cXA1ZZi5mME) |
| 179,382 | 90.14 | 1,990 | 29 | Work Time | [China is building GIANT ROBOTS that are Shocking the World!](https://www.youtube.com/watch?v=uOLWQ9d0YYg) |
| 187,450 | 87.59 | 2,140 | 79 | Highway Iron | [China Just Became the World's Largest Truck Maker — America Never Saw ](https://www.youtube.com/watch?v=ew0qTWCSlsI) |
| 972,437 | 83.11 | 11,700 | 320 | FactoryFlow | [Inside the Largest High-Tech Banana Factory: How Banana Leaves and Blo](https://www.youtube.com/watch?v=RaOzCeXKBEo) |
| 1,954,388 | 78.81 | 24,800 | 98 | Amazing Business Ski | [TOP 5 Mind-Blowing Recycling & Manufacturing Processes You Won't Belie](https://www.youtube.com/watch?v=78LAu6wsdgk) |
| 109,593 | 75.06 | 1,460 | 52 | Shift Atlas | [Nobody Saw China's XCMG Coming — Now It Outsells Mercedes, Volvo & Sca](https://www.youtube.com/watch?v=nZpeFq_nr-w) |
| 2,057,713 | 72.45 | 28,400 | 286 | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=xmoce97yH88) |
| 742,314 | 65.69 | 11,300 | 360 | 5.0 Industry | [Inside The World’s BIGGEST Copper Factory! How Raw Rock Becomes 99.99%](https://www.youtube.com/watch?v=V-duzy6vZyU) |
| 246,818 | 63.45 | 3,890 | 296 | Amped Up | [BYD Shark After 30,000KM... Was This a Mistake?](https://www.youtube.com/watch?v=PfoYEY5fuJc) |
| 104,413 | 62.15 | 1,680 | 26 | Jay's Truck Life | [I'm 30, I Live in My Truck in China — I Finally Paid Off My Loan](https://www.youtube.com/watch?v=OSTqDyvblTQ) |
| 158,794 | 62.03 | 2,560 | 35 | Elliot Harrow | [China Copied the Legendary 12-Valve Cummins — Then Made It BETTER](https://www.youtube.com/watch?v=BnIKrcU2yOQ) |
| 291,493 | 62.02 | 4,700 | 148 | Haraldssons Gård | [Köpt hjullastare! Import från Kina! Bought a wheel loader! Import from](https://www.youtube.com/watch?v=jpa17E41VVo) |
| 394,301 | 54.24 | 7,270 | 234 | Zoomlion Global | [Chinese-Manufactured 4,000-Ton Monster Crane: Conquering the Gobi Dese](https://www.youtube.com/watch?v=RWFHGwjzPXw) |
| 89,690 | 52.76 | 1,700 | 171 | eTechvolution | [What the World’s Largest Electric Truck Charging Site Looks Like - 100](https://www.youtube.com/watch?v=oJdm4y80u-g) |
| 1,057,093 | 49.63 | 21,300 | 257 | Overscaled | [The Biggest Machines Ever Built Explained](https://www.youtube.com/watch?v=42ys7tqwdEM) |
| 235,739 | 43.66 | 5,400 | 61 | China Next | [China's $15,000 Smart Tractor Just Destroyed John Deere's Monopoly](https://www.youtube.com/watch?v=eM3SygETyyg) |
| 300,572 | 41.34 | 7,270 | 4 | Zoomlion Global | [Momentum keeps rising! ZOOMLION shines at bauma CHINA 2026](https://www.youtube.com/watch?v=jCsC8OWIEM8) |
| 102,249 | 39.94 | 2,560 | 34 | Elliot Harrow | [China's “Diesel Killer” Just Arrived in Texas — And America Can't Stop](https://www.youtube.com/watch?v=BKr3E9hjUOc) |
| 1,268,586 | 38.44 | 33,000 | 134 | Hidden World Docs | [China Built an Underwater Tunnel So Insane Even Americans Can't Believ](https://www.youtube.com/watch?v=y7GFrNHSZ4E) |
| 166,860 | 38.18 | 4,370 | 62 | Arthur Bennett | [British Engineers Stripped Down a Chinese Tractor (What They Found Ins](https://www.youtube.com/watch?v=AdA4C15kKd8) |
| 887,220 | 37.44 | 23,700 | 71 | The Asian Works | [Top 6 INSANE Giant Hot Steel Rolling Factory Processes | Extreme Manuf](https://www.youtube.com/watch?v=GZpJYX9wqsY) |
| 864,791 | 35.3 | 24,500 | 15 | Machine Activities | [Heavy SANY spreading crusher run gravel to build a road through the fi](https://www.youtube.com/watch?v=niuYHMegWdU) |
| 150,818 | 31.75 | 4,750 | 127 | Builds Stuff Out Of  | [I´ve transformed my Chinese excavator to High and Wide : Episode 1](https://www.youtube.com/watch?v=zw0EpcBtk5A) |
| 321,692 | 29.79 | 10,800 | 104 | JEFFSCAVATOR | [How a $4,000 Chinese Excavator Changed an Entire Industry](https://www.youtube.com/watch?v=lm4UVGU6qBY) |
| 535,942 | 28.21 | 19,000 | 330 | Inside Factories | [Inside Ducati Factory in Italy🏍️Production line of Record-Breaking Mot](https://www.youtube.com/watch?v=pg503gZLuto) |
| 127,017 | 27.43 | 4,630 | 30 | China's Biggest Mach | [China’s New Railway Construction Method Is Shocking Everyone](https://www.youtube.com/watch?v=7gKCVbalcT4) |
| 659,640 | 27.03 | 24,400 | 131 | Green Modern Making  | [4K led tv manufacturing in China Factory | Led tv making idea | tv man](https://www.youtube.com/watch?v=KogYWY4Ycw4) |
| 912,142 | 26.99 | 33,800 | 262 | Pure Engine | [Inside Caterpillar’s Mega Factories: Manufacturing a Monster](https://www.youtube.com/watch?v=RC0Iu2X7_uo) |
| 387,190 | 25.47 | 15,200 | 35 | LS Skills | [Amazing Old but Gold Factory Processes You Won’t Believe | Incredible ](https://www.youtube.com/watch?v=N4BZCTCYdsE) |
| 117,904 | 23.44 | 5,030 | 214 | China Expo And Sourc | [China CNC Machine And Tool Expo 2026 Walkthrough | +100 Suppliers and ](https://www.youtube.com/watch?v=h9RutWf9kWM) |
| 85,012 | 23.16 | 3,670 | 137 | Unseen Earth  | [Impossible China | Inside China's Ultra-Scale Engineering Future That'](https://www.youtube.com/watch?v=AjcRTXFrlGA) |

## Recently published with strong early velocity (≤ 45 days, ≥ 2,000 views/day)

| Views/day | Views | Age (d) | Channel | Title |
|---|---|---|---|---|
| 2,664,964.5 | 10,659,858 | 4 | Joe HaTTab | [الصين تصدم أمريكا من جديد: روبوتات بشرية ومصانع ذكية وسيارات خارقة! 🇨🇳](https://www.youtube.com/watch?v=A2VEnUUEB8c) |
| 1,770,536.5 | 21,246,438 | 12 | Mrwhosetheboss | [The Dark Side of China’s Perfect Cars](https://www.youtube.com/watch?v=awjlMCCdqXw) |
| 563,502.5 | 19,722,587 | 35 | Lifeder | [CHINESE MEGASTRUCTURES | Wonders of Engineering](https://www.youtube.com/watch?v=7wLhJ7q7By4) |
| 529,955.3 | 1,589,866 | 3 | Prime Insights | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=qTgOK9NrYjg) |
| 292,545.1 | 7,606,173 | 26 | MR. INDIAN HACKER | [Finally...Our Tractor Is Modified 😍 | हमारे John Deere का New Look](https://www.youtube.com/watch?v=xvlFGRv-Pxw) |
| 211,518.5 | 423,037 | 2 | Money & Macro | [Is China becoming the next Japan after all?](https://www.youtube.com/watch?v=VMRX0lGeSTQ) |
| 186,570.4 | 2,052,274 | 11 | Joe Bartolozzi | [The Life Of A Chinese Factory Worker](https://www.youtube.com/watch?v=u427OvG0REk) |
| 135,026.0 | 135,026 | 1 | Enes Yilmazer | [Inside a Castle like MEGA MANSION in Phuket, Thailand](https://www.youtube.com/watch?v=0qMZ5dJzWys) |
| 115,779.0 | 115,779 | 1 | BradenBuildz | [I BOUGHT A CHEAP Chinese Excavator To Help An Old Lady, It Didn’t Go W](https://www.youtube.com/watch?v=h-2sNMfyzgI) |
| 111,366.4 | 556,832 | 5 | Prime Insights | [China's New Humanoid Robot Is Shocking The Entire World!](https://www.youtube.com/watch?v=5iFsRHIfTUQ) |
| 110,457.8 | 3,203,275 | 29 | Machines TV | [WOW!! 😱 EXTREME LAND FILLING SUCCESS! KOMATSU Bulldozer & Heavy Dump T](https://www.youtube.com/watch?v=HS51IziSUwY) |
| 103,110.8 | 927,997 | 9 | Bloomberg Originals | [How China’s Export Machine Is Beating Tariffs](https://www.youtube.com/watch?v=C4-e_p8SRZo) |
| 95,580.0 | 95,580 | 1 | Harvey on China | [China’s new fighter jet doesn’t make any sense.. until you look closel](https://www.youtube.com/watch?v=s2QWHpP3LbQ) |
| 87,899.0 | 1,670,081 | 19 | Lifeder | [CHINESE TECHNOLOGIES | Wonders of the Future](https://www.youtube.com/watch?v=sJWoyYrT6Kw) |
| 79,857.0 | 2,555,424 | 32 | Dentro del Mecanismo | [Las 5 Máquinas Más Gigantes de China que No Existen en Ningún Otro Lug](https://www.youtube.com/watch?v=ZW2sv8qJAzE) |
| 75,143.0 | 300,572 | 4 | Zoomlion Global | [Momentum keeps rising! ZOOMLION shines at bauma CHINA 2026](https://www.youtube.com/watch?v=jCsC8OWIEM8) |
| 73,371.4 | 1,687,543 | 23 | Laura Farms | [I Bought A MINI Tractor From China And THIS Arrived](https://www.youtube.com/watch?v=e98yVF7nFUQ) |
| 67,845.5 | 135,691 | 2 | Unique vision skills | [How High-Quality PCP Air Rifles Are Made | Inside a Modern Factory](https://www.youtube.com/watch?v=Q65quY1k7hI) |
| 62,979.3 | 818,731 | 13 | Bloomberg Originals | [The Technology Transforming China’s Factories | Bloomberg Primer](https://www.youtube.com/watch?v=iDJGz9NHZP4) |
| 57,652.7 | 864,791 | 15 | Machine Activities | [Heavy SANY spreading crusher run gravel to build a road through the fi](https://www.youtube.com/watch?v=niuYHMegWdU) |
| 52,008.3 | 520,083 | 10 | The China Reporter | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=31DGbn2w7zo) |
| 46,186.3 | 138,559 | 3 | Science Channel | [GIVING THANKS That These Products Were Made! | How it's Made | Science](https://www.youtube.com/watch?v=ySDpjzXY7_I) |
| 41,193.3 | 1,071,026 | 26 | the JaYoe Nation | [I Saw the Future of 3D Printing in Shenzhen, China](https://www.youtube.com/watch?v=3mgCDEhX_B4) |
| 40,675.0 | 976,199 | 24 | Ludwin | [The Reality of a Chinese Factory Worker is Crazy](https://www.youtube.com/watch?v=fdo4tkeg_ZM) |
| 32,598.0 | 554,166 | 17 | Mastodonte | [La Cosechadora Más Grande Del Mundo: Cómo Cosecha 100 Hectáreas En Un ](https://www.youtube.com/watch?v=UqZzRT02kg4) |

## Channels by repeatability (share of all listed videos ≥ 3× the channel's median)

| Channel | Subs | Outlier rate (listing) | DB videos | DB outliers |
|---|---|---|---|---|
| WELT Documentary | 1,270,000 | 0.381 | 1 | 1 |
| Military Factory | 65,800 | 0.366 | 4 | 4 |
| Machine Eye | 335,000 | 0.361 | 4 | 3 |
| Lifeder | 746,000 | 0.349 | 3 | 3 |
| Tech Vibe | 51,600 | 0.333 | 3 | 3 |
| History Expoxed | 122,000 | 0.33 | 1 | 1 |
| The China Reporter | 24,400 | 0.321 | 1 | 1 |
| Civil Mentors | 213,000 | 0.314 | 3 | 3 |
| Mandarin Tech | 76,300 | 0.313 | 3 | 3 |
| Miracle Process | 352,000 | 0.31 | 14 | 8 |
| Elliot Harrow | 2,560 | 0.308 | 2 | 2 |
| Hidden World Docs | 33,000 | 0.306 | 3 | 3 |
| Amazing Technology | 559,000 | 0.302 | 2 | 0 |
| Agriculture Insight | 264,000 | 0.297 | 3 | 3 |
| SatisFactory Process | 365,000 | 0.296 | 3 | 2 |
| Prime Insights | 112,000 | 0.295 | 3 | 3 |
| WheelFactor | 62,400 | 0.29 | 5 | 4 |
| Andresito | 288,000 | 0.29 | 3 | 3 |
| Free Documentary - Engin | 574,000 | 0.283 | 11 | 9 |
| D.Machinery | 1,010,000 | 0.278 | 6 | 4 |
| Frengen Engineering | 100,000 | 0.275 | 4 | 4 |
| NextGen Manufacturing | 176,000 | 0.271 | 7 | 5 |
| Extreme Machines | 68,200 | 0.262 | 2 | 2 |
| How To Make Things | 128,000 | 0.255 | 5 | 4 |
| BuildWitt | 678,000 | 0.251 | 6 | 4 |
| YouCanDo TV | 261,000 | 0.248 | 8 | 1 |
| EbikeSchool.com | 437,000 | 0.247 | 3 | 2 |
| Tech In Check | 38,900 | 0.242 | 2 | 2 |
| Industrial Nexus | 28,400 | 0.238 | 3 | 3 |
| Science Channel | 5,380,000 | 0.233 | 4 | 4 |

## Reading the table
- `×channel median` is the strongest single signal: it asks whether the *channel's own audience* over-responded to this video.
- `×subs` is only reported for channels with ≥ 1,000 subscribers; a huge ratio on a 100-sub channel is noise.
- Age-adjusted velocity (views/day) favours recent uploads; cross-check with `×channel median` before treating velocity as an outlier.
- Compilations, fails and children's content were excluded from this table but remain in the JSON with their scores.
