# Outlier Analysis

**Generated:** 2026-11-30T07:19:48Z from `data/outlier_video_database.json` (1268 scored videos; 1258 niche-relevant after excluding false positives; 703 flagged outliers). Method and score components are stored with every record.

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
| 1M+ | 238 |
| 500K+ | 136 |
| 250K+ | 154 |
| 100K+ | 198 |
| <100K | 542 |

## Top 60 niche-relevant videos by outlier score

| # | Score | Views | ×channel median | ×subs | Age (d) | Len | Channel | Title |
|---|---|---|---|---|---|---|---|---|
| 1 | 100.0 | 1,589,866 | 51.29 | 14.2 | 3 | 27m | Prime Insights | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=qTgOK9NrYjg) |
| 2 | 99.9 | 3,203,275 | 460.9 | 8.7 | 29 | 158m | Machines TV | [WOW!! 😱 EXTREME LAND FILLING SUCCESS! KOMATSU Bulldozer & Heavy Dump T](https://www.youtube.com/watch?v=HS51IziSUwY) |
| 3 | 99.8 | 3,487,785 | 20.4 | 9.91 | 47 | 21m | Miracle Process | [Inside a Chinese PC Power Supply Factory How It's Made](https://www.youtube.com/watch?v=vU8Xr4NVeww) |
| 4 | 99.3 | 1,849,721 | 59.67 | 16.52 | 86 | 26m | Prime Insights | [These 10 Chinese Megacities Are 100 Years Ahead of New York City](https://www.youtube.com/watch?v=YkOvwzZSCPk) |
| 5 | 99.2 | 1,107,694 | 35.73 | 9.89 | 56 | 28m | Prime Insights | [China Just Revealed 10 New EVs With Unmatched Luxury & Technology (202](https://www.youtube.com/watch?v=tFqEr4pDB6o) |
| 6 | 98.8 | 947,592 | 49.87 | 33.37 | 52 | 29m | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=qNMnH8qXyB0) |
| 7 | 97.8 | 1,103,491 | 29.43 | 4.43 | 84 | 33m | Captain Discovery | [How It’s Made: Army Food, Shake N Bake & A1 Sauce](https://www.youtube.com/watch?v=4zdMfZQt-TE) |
| 8 | 97.2 | 1,355,641 | 195.06 | 3.68 | 8 | 68m | Machines TV | [WOW! Massive Earthmoving Operation! SHANTUI Bulldozer & 25 Ton Dump Tr](https://www.youtube.com/watch?v=2aPk8o5HzUE) |
| 9 | 97.0 | 791,037 | 163.1 | 32.29 | 85 | 24m | The China Reporter | [China’s Latest Invention Could Replace Televisions Forever](https://www.youtube.com/watch?v=xVNE4glu_OU) |
| 10 | 96.9 | 758,921 | 19.46 | 5.84 | 68 | 27m | Snap Shift | [BYD’s 2027 Lineup Is INSANE — Entire Car Industry Is SHOCKED!](https://www.youtube.com/watch?v=ODiadSAAm-w) |
| 11 | 96.7 | 6,646,781 | 37.24 | 37.77 | 145 | 16m | NextGen Manufacturin | [How Japan Built the Impossible 400 km Great Wall that You've Never Hea](https://www.youtube.com/watch?v=tJ6G2lTo6xA) |
| 12 | 96.7 | 770,054 | 24.84 | 6.88 | 88 | 22m | Prime Insights | [TOP 10 Chinese Cars Arriving in Canada That America CAN’T HAVE](https://www.youtube.com/watch?v=Q3QBuYxCMmI) |
| 13 | 96.5 | 2,827,725 | 16.54 | 8.03 | 100 | 86m | Miracle Process | [4 Incredible Chinese Mega Factories You Must See](https://www.youtube.com/watch?v=hk3S71ViRJo) |
| 14 | 96.4 | 2,884,196 | 72.1 | 28.84 | 113 | 32m | Frengen Engineering | [I Bought 20 Tons of Mini Excavators from China, and THIS Arrived!](https://www.youtube.com/watch?v=MhABdAVExhA) |
| 15 | 96.4 | 711,929 | 22.97 | 6.36 | 71 | 22m | Prime Insights | [5 Ultra Realistic Humanoids You Can Actually Buy in 2026](https://www.youtube.com/watch?v=3G4YGaFuddM) |
| 16 | 96.3 | 3,032,960 | 16.99 | 17.23 | 137 | 16m | NextGen Manufacturin | [How the Netherlands Built a Country Below Sea Level that Shouldn't Exi](https://www.youtube.com/watch?v=PwOdkmgGdvc) |
| 17 | 96.3 | 618,921 | 127.61 | 25.26 | 24 | 21m | The China Reporter | [China's $55 Amplifiers Just Crushed Denon & Marantz's $1 Billion Empir](https://www.youtube.com/watch?v=uhIcONxjMtY) |
| 18 | 96.2 | 2,769,406 | 15.51 | 15.74 | 152 | 18m | NextGen Manufacturin | [How Dubai Built the $1B Impossible Burj Al Arab on Open Water](https://www.youtube.com/watch?v=U9vvpjUezn4) |
| 19 | 96.1 | 1,880,592 | 89.55 | 5.7 | 121 | 12m | TESLA CAR WORLD | [Tesla Bot Gen 3 $1/Hour Is Coming, Cooking, Cleaning & More!](https://www.youtube.com/watch?v=SRVdIDQRgiw) |
| 20 | 96.0 | 835,012 | 253.03 | 4.0 | 55 | 18m | TodayMachine | [Inside America's Border Wall: Heavy Machinery on Extreme Mountain Clif](https://www.youtube.com/watch?v=VMQJkdsJ5xY) |
| 21 | 96.0 | 556,832 | 17.96 | 4.97 | 5 | 29m | Prime Insights | [China's New Humanoid Robot Is Shocking The Entire World!](https://www.youtube.com/watch?v=5iFsRHIfTUQ) |
| 22 | 95.6 | 1,150,994 | 12.31 | 22.31 | 115 | 67m | Tech Vibe | [155 Ingenious Farming Tools and Machines That Are Changing Agriculture](https://www.youtube.com/watch?v=tyBuYLiAlSo) |
| 23 | 95.5 | 1,702,731 | 9.54 | 9.67 | 110 | 16m | NextGen Manufacturin | [How Egypt is Building the Impossible 310 KM River that Turns the Sahar](https://www.youtube.com/watch?v=04z9DQTZ6SA) |
| 24 | 95.5 | 1,436,598 | 46.34 | 12.83 | 151 | 24m | Prime Insights | [The New Chinese Motorhome That Outclasses Every Luxury Mansion](https://www.youtube.com/watch?v=fsRhs_tkyc0) |
| 25 | 95.5 | 1,268,586 | 874.89 | 38.44 | 134 | 31m | Hidden World Docs | [China Built an Underwater Tunnel So Insane Even Americans Can't Believ](https://www.youtube.com/watch?v=y7GFrNHSZ4E) |
| 26 | 95.5 | 1,241,852 | 51.74 | 18.84 | 130 | 14m | Military Factory | [Inside Tokyo Bay’s Impossible Highway – How Japan Built Roads Beneath ](https://www.youtube.com/watch?v=vS9yTdOfmNo) |
| 27 | 95.5 | 520,083 | 107.23 | 21.31 | 10 | 22m | The China Reporter | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=31DGbn2w7zo) |
| 28 | 95.4 | 1,491,052 | 87.71 | 5.65 | 165 | 50m | Agriculture Insight | [South African Farming on Another Level – 55 Million Tons Harvested on ](https://www.youtube.com/watch?v=Z-WPt6DlzlY) |
| 29 | 95.4 | 1,474,441 | 61.44 | 22.37 | 175 | 17m | Military Factory | [How China Built a $50M Glass Bridge 1,500ft Above the Ground – The Dan](https://www.youtube.com/watch?v=-Ti4uQMKXvg) |
| 30 | 95.4 | 520,763 | 81.37 | 24.56 | 14 | 27m | True Machines | [10 Abandoned Farm Giants Rusting Away](https://www.youtube.com/watch?v=4EyAHqcwmrw) |
| 31 | 95.1 | 1,078,313 | 155.15 | 2.93 | 27 | 141m | Machines TV | [OMG!! MASSIVE Landfill Project Begins! Shantui Bulldozer & 25 Ton Dump](https://www.youtube.com/watch?v=OyJXn7jNAyo) |
| 32 | 95.0 | 1,968,922 | 20.51 | 2.9 | 57 | 24m | BuildWitt | [Inside America's Biggest Emergency Highway Project](https://www.youtube.com/watch?v=APR4qSB0W9c) |
| 33 | 95.0 | 1,114,493 | 768.62 | 33.77 | 165 | 34m | Hidden World Docs | [Japan Built a Future So Advanced Even Americans Admit They're Behind](https://www.youtube.com/watch?v=KWiWgB97M4Y) |
| 34 | 94.9 | 1,932,850 | 20.13 | 2.85 | 36 | 21m | BuildWitt | [The 210 Tonne Truck Driving 24/7/365 Across Australia](https://www.youtube.com/watch?v=mTtAl5uINtU) |
| 35 | 94.7 | 571,734 | 63.53 | 7.49 | 72 | 16m | Mandarin Tech | [China Is “Taking Over” the Future of the Global Food Industry With Sma](https://www.youtube.com/watch?v=JzCL2bp5jwo) |
| 36 | 94.3 | 952,218 | 30.72 | 8.5 | 180 | 21m | Prime Insights | [China's 106 MPG Car Engine Shakes The Entire Car Industry](https://www.youtube.com/watch?v=YIz-mDPusrI) |
| 37 | 94.1 | 576,462 | 14.78 | 4.43 | 51 | 26m | Snap Shift | [China Is Mass-Producing Classic Cars... With INSANE EV Tech Inside](https://www.youtube.com/watch?v=uZ8Zgl9WDvg) |
| 38 | 94.0 | 497,116 | 26.16 | 17.5 | 50 | 139m | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=gvo1jA-buxc) |
| 39 | 93.9 | 1,592,659 | 707.85 | 2.52 | 14 | 5m | ShanghaiEye魔都眼 | [First-Hand Footage! China flies first electric aircraft, co-made by CO](https://www.youtube.com/watch?v=qRguerrkY_g) |
| 40 | 93.7 | 12,085,783 | 1738.96 | 32.84 | 269 | 71m | Machines TV | [WOW!! Amazingly Excavator Clearing Forest Hit Big Snake, Excavator KOB](https://www.youtube.com/watch?v=lxDNrvxNWe8) |
| 41 | 93.7 | 786,802 | 65.57 | 7.87 | 95 | 25m | Our Life In Trees | [I Ordered a MONSTER Remote-Controlled Flail Mower Online](https://www.youtube.com/watch?v=a4dWakE9iHQ) |
| 42 | 93.5 | 5,145,703 | 214.4 | 78.08 | 197 | 22m | Military Factory | [How Japan Built an Underwater Bullet Train Tunnel Beneath the Ocean (F](https://www.youtube.com/watch?v=SXMUX6PCQMA) |
| 43 | 93.1 | 372,030 | 76.71 | 15.18 | 13 | 22m | The China Reporter | [Nobody Saw China's New Digital Cameras Coming - Now They're Selling Li](https://www.youtube.com/watch?v=_2r-aEVcGF8) |
| 44 | 92.8 | 3,917,336 | 435.26 | 51.34 | 333 | 17m | Mandarin Tech | [How Saudi Arabia Pumps Billions Liters Of Seawater Through Giant Pipel](https://www.youtube.com/watch?v=_Ie0QbaBgzw) |
| 45 | 92.7 | 2,233,038 | 93.04 | 33.89 | 213 | 17m | Military Factory | [Inside the Impossible Kansai Airport – Japan’s $20B Floating Mega Proj](https://www.youtube.com/watch?v=yKH1lWV_sfE) |
| 46 | 92.6 | 2,460,767 | 13.79 | 13.98 | 255 | 15m | NextGen Manufacturin | [How Japan is Building a $72B Train that Flies Through a Mountain](https://www.youtube.com/watch?v=eeBWwfN0148) |
| 47 | 92.6 | 1,999,631 | 83.32 | 30.34 | 199 | 17m | Military Factory | [The Impossible Airport – How Bhutan Built Paro Airport at 2,200m in th](https://www.youtube.com/watch?v=7yZMxxuw7t0) |
| 48 | 92.3 | 2,749,075 | 15.4 | 15.62 | 332 | 16m | NextGen Manufacturin | [How the White House was Built🇺🇸: Burnt, Gutted, Reborn, Inside the 5 L](https://www.youtube.com/watch?v=k6QatJburjw) |
| 49 | 92.2 | 1,983,094 | 220.34 | 25.99 | 255 | 15m | Mandarin Tech | [Spain Finally Completes Sagrada Familia After 144 Years Of Impossible ](https://www.youtube.com/watch?v=RCKBcSnQ25I) |
| 50 | 92.1 | 2,057,713 | 108.3 | 72.45 | 286 | 31m | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=xmoce97yH88) |
| 51 | 92.1 | 1,006,177 | 5.64 | 5.72 | 33 | 15m | NextGen Manufacturin | [How China Built the Impossible Underwater Hotel that Goes 88 Metres Un](https://www.youtube.com/watch?v=X75zy6j-p4w) |
| 52 | 92.0 | 1,397,279 | 58.22 | 21.2 | 204 | 16m | Military Factory | [Inside Japan’s $40B Ocean Bridge – The Impossible Sea Crossing (Full P](https://www.youtube.com/watch?v=DNTveaFi33c) |
| 53 | 92.0 | 651,457 | 16.7 | 5.01 | 112 | 28m | Snap Shift | [China's BYD Is Taking Over the World's Shipping Lanes — And Nobody Kno](https://www.youtube.com/watch?v=NKQTGKkX3tw) |
| 54 | 91.8 | 656,277 | 72.92 | 8.6 | 131 | 17m | Mandarin Tech | [Australia Built a Giant Transcontinental Fence to Stop the Invasion of](https://www.youtube.com/watch?v=mnvPQQGQM40) |
| 55 | 91.7 | 1,769,683 | 93.14 | 62.31 | 317 | 19m | Industrial Nexus | [Icy Road Madness Caught On Camera - Winter Crash #1](https://www.youtube.com/watch?v=FF2edIRnik4) |
| 56 | 91.7 | 1,730,343 | 9.69 | 9.83 | 236 | 14m | NextGen Manufacturin | [How China Built an Impossible Bridge Above the Clouds](https://www.youtube.com/watch?v=OojAbcSArJU) |
| 57 | 91.6 | 1,954,225 | 102.85 | 68.81 | 360 | 20m | Industrial Nexus | [Idiots With Chainsaws: Tree Cutting Fails | Extreme Dangerous Logging ](https://www.youtube.com/watch?v=mzJmXHxEs48) |
| 58 | 91.5 | 1,597,686 | 50.72 | 23.43 | 317 | 23m | Extreme Machines | [The BIGGEST INDUSTRIAL MACHINES ever built by mankind — MUST-SEE!](https://www.youtube.com/watch?v=iVjEOVhxE1Q) |
| 59 | 91.4 | 676,519 | 17.35 | 5.2 | 174 | 21m | Snap Shift | [China's Insane Breakthrough Could Replaced Concrete — Engineers Are Ca](https://www.youtube.com/watch?v=aBXqHZgFBoo) |
| 60 | 91.3 | 1,300,255 | 41.28 | 19.07 | 280 | 29m | Extreme Machines | [The 10 BIGGEST and Most LUXURIOUS Sleeper Cabs Ever Built — This Is IN](https://www.youtube.com/watch?v=eXU8mnNF_fE) |

## Small-channel outliers (1K–50K subs, views ≥ 3× subs, uploaded ≤ 365 days)

| Views | ×subs | Subs | Age (d) | Channel | Title |
|---|---|---|---|---|---|
| 957,299 | 268.9 | 3,560 | 256 | Jahomes | [Life Inside The World's LARGEST Fish Factory Ship](https://www.youtube.com/watch?v=_mp_wD-2b1A) |
| 1,278,279 | 241.18 | 5,300 | 233 | ZOOMLION Mobile Cran | [🚀Witness ZOOMLION's 4,000-ton giant crane in action!](https://www.youtube.com/watch?v=5F-uXBzIepA) |
| 406,007 | 221.86 | 1,830 | 351 | Hominid Dawn | [Inside the Gold Mining Factory: How Raw Gold Is Extracted from Stone (](https://www.youtube.com/watch?v=DDAHj9XjGtU) |
| 165,671 | 156.29 | 1,060 | 22 | Roy Harwick | [CANADA JUST DROPPED A BOMBSHELL: A TRACTOR WITH NO COMPUTER WILL SHAKE](https://www.youtube.com/watch?v=Ym2eba3XD9Y) |
| 318,429 | 142.16 | 2,240 | 78 | Titan Span | [China Built an Impossible 1,860-Meter Mega Bridge With 4 Main Cables](https://www.youtube.com/watch?v=kXP5JthW4Is) |
| 157,242 | 105.53 | 1,490 | 115 | Gritty Industry | [China Built a Caterpillar Killer — And It Costs Half as Much](https://www.youtube.com/watch?v=2jTOpL00puc) |
| 319,492 | 91.28 | 3,500 | 348 | NovaProcess Hub | [Inside the World’s Largest Ri Chicken Factory: Full Industrial Process](https://www.youtube.com/watch?v=sGTEtzVITME) |
| 172,691 | 90.89 | 1,900 | 20 | CarReports | [Australian Engineers Tore Down the BYD Shark 6 and Found What Nobody E](https://www.youtube.com/watch?v=cXA1ZZi5mME) |
| 179,382 | 90.14 | 1,990 | 29 | Work Time | [China is building GIANT ROBOTS that are Shocking the World!](https://www.youtube.com/watch?v=uOLWQ9d0YYg) |
| 187,450 | 87.59 | 2,140 | 79 | Highway Iron | [China Just Became the World's Largest Truck Maker — America Never Saw ](https://www.youtube.com/watch?v=ew0qTWCSlsI) |
| 972,437 | 83.11 | 11,700 | 320 | FactoryFlow | [Inside the Largest High-Tech Banana Factory: How Banana Leaves and Blo](https://www.youtube.com/watch?v=RaOzCeXKBEo) |
| 1,954,388 | 78.81 | 24,800 | 98 | Amazing Business Ski | [TOP 5 Mind-Blowing Recycling & Manufacturing Processes You Won't Belie](https://www.youtube.com/watch?v=78LAu6wsdgk) |
| 109,593 | 75.06 | 1,460 | 52 | Shift Atlas | [Nobody Saw China's XCMG Coming — Now It Outsells Mercedes, Volvo & Sca](https://www.youtube.com/watch?v=nZpeFq_nr-w) |
| 2,057,713 | 72.45 | 28,400 | 286 | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=xmoce97yH88) |
| 1,954,225 | 68.81 | 28,400 | 360 | Industrial Nexus | [Idiots With Chainsaws: Tree Cutting Fails | Extreme Dangerous Logging ](https://www.youtube.com/watch?v=mzJmXHxEs48) |
| 742,314 | 65.69 | 11,300 | 360 | 5.0 Industry | [Inside The World’s BIGGEST Copper Factory! How Raw Rock Becomes 99.99%](https://www.youtube.com/watch?v=V-duzy6vZyU) |
| 246,818 | 63.45 | 3,890 | 296 | Amped Up | [BYD Shark After 30,000KM... Was This a Mistake?](https://www.youtube.com/watch?v=PfoYEY5fuJc) |
| 1,769,683 | 62.31 | 28,400 | 317 | Industrial Nexus | [Icy Road Madness Caught On Camera - Winter Crash #1](https://www.youtube.com/watch?v=FF2edIRnik4) |
| 104,413 | 62.15 | 1,680 | 26 | Jay's Truck Life | [I'm 30, I Live in My Truck in China — I Finally Paid Off My Loan](https://www.youtube.com/watch?v=OSTqDyvblTQ) |
| 158,794 | 62.03 | 2,560 | 35 | Elliot Harrow | [China Copied the Legendary 12-Valve Cummins — Then Made It BETTER](https://www.youtube.com/watch?v=BnIKrcU2yOQ) |
| 291,493 | 62.02 | 4,700 | 148 | Haraldssons Gård | [Köpt hjullastare! Import från Kina! Bought a wheel loader! Import from](https://www.youtube.com/watch?v=jpa17E41VVo) |
| 329,095 | 60.94 | 5,400 | 74 | China Next | [China's New Invention Could Replace Wheelchairs Forever](https://www.youtube.com/watch?v=hO3oJsMNFYM) |
| 315,489 | 58.42 | 5,400 | 55 | China Next | [China's Huawei Mate 90 BLOWS UP The Flagship Playbook — Even After The](https://www.youtube.com/watch?v=fXIzeJ_G-mk) |
| 60,884 | 56.37 | 1,080 | 155 | Mechanical Zone 99 | [Brand-New Wheel Loader from China Assembled in Pakistan | Full Step-by](https://www.youtube.com/watch?v=usssmX3xDIU) |
| 394,301 | 54.24 | 7,270 | 234 | Zoomlion Global | [Chinese-Manufactured 4,000-Ton Monster Crane: Conquering the Gobi Dese](https://www.youtube.com/watch?v=RWFHGwjzPXw) |
| 79,239 | 53.9 | 1,470 | 42 | Beyond The Farm | [Nobody Expected a Bamboo Forest on China's Barren Rocky Hills — Until ](https://www.youtube.com/watch?v=TYnV1rlDA1k) |
| 89,690 | 52.76 | 1,700 | 171 | eTechvolution | [What the World’s Largest Electric Truck Charging Site Looks Like - 100](https://www.youtube.com/watch?v=oJdm4y80u-g) |
| 1,057,093 | 49.63 | 21,300 | 257 | Overscaled | [The Biggest Machines Ever Built Explained](https://www.youtube.com/watch?v=42ys7tqwdEM) |
| 1,374,848 | 48.41 | 28,400 | 308 | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=c5WpEz3vgg0) |
| 235,739 | 43.66 | 5,400 | 61 | China Next | [China's $15,000 Smart Tractor Just Destroyed John Deere's Monopoly](https://www.youtube.com/watch?v=eM3SygETyyg) |
| 68,543 | 42.57 | 1,610 | 229 | Easy Bloom Tips | [KILLS EVERYTHING in 13 SECONDS! Aphids, Mealybugs, Caterpillars, Flies](https://www.youtube.com/watch?v=bZL32Xa3XMk) |
| 300,572 | 41.34 | 7,270 | 4 | Zoomlion Global | [Momentum keeps rising! ZOOMLION shines at bauma CHINA 2026](https://www.youtube.com/watch?v=jCsC8OWIEM8) |
| 102,249 | 39.94 | 2,560 | 34 | Elliot Harrow | [China's “Diesel Killer” Just Arrived in Texas — And America Can't Stop](https://www.youtube.com/watch?v=BKr3E9hjUOc) |
| 102,001 | 39.84 | 2,560 | 39 | Elliot Harrow | [This Country Let Chinese Trucks In With ZERO Tariffs — Here's What Hap](https://www.youtube.com/watch?v=OTHhX774TBc) |
| 1,268,586 | 38.44 | 33,000 | 134 | Hidden World Docs | [China Built an Underwater Tunnel So Insane Even Americans Can't Believ](https://www.youtube.com/watch?v=y7GFrNHSZ4E) |
| 166,860 | 38.18 | 4,370 | 62 | Arthur Bennett | [British Engineers Stripped Down a Chinese Tractor (What They Found Ins](https://www.youtube.com/watch?v=AdA4C15kKd8) |
| 887,220 | 37.44 | 23,700 | 71 | The Asian Works | [Top 6 INSANE Giant Hot Steel Rolling Factory Processes | Extreme Manuf](https://www.youtube.com/watch?v=GZpJYX9wqsY) |
| 864,791 | 35.3 | 24,500 | 15 | Machine Activities | [Heavy SANY spreading crusher run gravel to build a road through the fi](https://www.youtube.com/watch?v=niuYHMegWdU) |
| 1,114,493 | 33.77 | 33,000 | 165 | Hidden World Docs | [Japan Built a Future So Advanced Even Americans Admit They're Behind](https://www.youtube.com/watch?v=KWiWgB97M4Y) |
| 947,592 | 33.37 | 28,400 | 52 | Industrial Nexus | [Idiots with Fast Trucks: Heavy Equipment Fails | Extreme Oversized Tru](https://www.youtube.com/watch?v=qNMnH8qXyB0) |

## Recently published with strong early velocity (≤ 45 days, ≥ 2,000 views/day)

| Views/day | Views | Age (d) | Channel | Title |
|---|---|---|---|---|
| 1,770,536.5 | 21,246,438 | 12 | Mrwhosetheboss | [The Dark Side of China’s Perfect Cars](https://www.youtube.com/watch?v=awjlMCCdqXw) |
| 529,955.3 | 1,589,866 | 3 | Prime Insights | [China's New TV Technology Could Make Traditional Televisions Obsolete](https://www.youtube.com/watch?v=qTgOK9NrYjg) |
| 242,359.0 | 242,359 | 1 | BuildWitt | [How Aluminum is Made: From Dirt to Metal?](https://www.youtube.com/watch?v=Oe3gzQ6G_l0) |
| 211,518.5 | 423,037 | 2 | Money & Macro | [Is China becoming the next Japan after all?](https://www.youtube.com/watch?v=VMRX0lGeSTQ) |
| 203,576.2 | 814,305 | 4 | Megaprojects | [Russia Has Finally Given Up on Its Only Aircraft Carrier](https://www.youtube.com/watch?v=iiA1WzIjxWE) |
| 186,570.4 | 2,052,274 | 11 | Joe Bartolozzi | [The Life Of A Chinese Factory Worker](https://www.youtube.com/watch?v=u427OvG0REk) |
| 185,885.0 | 185,885 | 1 | TESLA CAR WORLD | [Elon Musk's The Boring Company Just Shocked Everyone](https://www.youtube.com/watch?v=wGfCFSauZQ4) |
| 179,301.5 | 358,603 | 2 | Megaprojects | [Starliner: How Boeing Turned $4.2 Billion Into Nothing](https://www.youtube.com/watch?v=ERcQTRcls9A) |
| 169,455.1 | 1,355,641 | 8 | Machines TV | [WOW! Massive Earthmoving Operation! SHANTUI Bulldozer & 25 Ton Dump Tr](https://www.youtube.com/watch?v=2aPk8o5HzUE) |
| 135,026.0 | 135,026 | 1 | Enes Yilmazer | [Inside a Castle like MEGA MANSION in Phuket, Thailand](https://www.youtube.com/watch?v=0qMZ5dJzWys) |
| 130,480.1 | 3,392,482 | 26 | New China TV | [New China TV: Discover more about China](https://www.youtube.com/watch?v=YrNVm5oHVwc) |
| 115,779.0 | 115,779 | 1 | BradenBuildz | [I BOUGHT A CHEAP Chinese Excavator To Help An Old Lady, It Didn’t Go W](https://www.youtube.com/watch?v=h-2sNMfyzgI) |
| 113,761.4 | 1,592,659 | 14 | ShanghaiEye魔都眼 | [First-Hand Footage! China flies first electric aircraft, co-made by CO](https://www.youtube.com/watch?v=qRguerrkY_g) |
| 111,366.4 | 556,832 | 5 | Prime Insights | [China's New Humanoid Robot Is Shocking The Entire World!](https://www.youtube.com/watch?v=5iFsRHIfTUQ) |
| 110,457.8 | 3,203,275 | 29 | Machines TV | [WOW!! 😱 EXTREME LAND FILLING SUCCESS! KOMATSU Bulldozer & Heavy Dump T](https://www.youtube.com/watch?v=HS51IziSUwY) |
| 103,110.8 | 927,997 | 9 | Bloomberg Originals | [How China’s Export Machine Is Beating Tariffs](https://www.youtube.com/watch?v=C4-e_p8SRZo) |
| 95,580.0 | 95,580 | 1 | Harvey on China | [China’s new fighter jet doesn’t make any sense.. until you look closel](https://www.youtube.com/watch?v=s2QWHpP3LbQ) |
| 94,387.0 | 471,935 | 5 | New China TV | [New China TV: Discover more about China](https://www.youtube.com/watch?v=glg_2QQSg3E) |
| 75,143.0 | 300,572 | 4 | Zoomlion Global | [Momentum keeps rising! ZOOMLION shines at bauma CHINA 2026](https://www.youtube.com/watch?v=jCsC8OWIEM8) |
| 73,371.4 | 1,687,543 | 23 | Laura Farms | [I Bought A MINI Tractor From China And THIS Arrived](https://www.youtube.com/watch?v=e98yVF7nFUQ) |
| 67,845.5 | 135,691 | 2 | Unique vision skills | [How High-Quality PCP Air Rifles Are Made | Inside a Modern Factory](https://www.youtube.com/watch?v=Q65quY1k7hI) |
| 63,801.8 | 765,622 | 12 | ShanghaiEye魔都眼 | [Skis, slopes... Kim Jong Un and his daughter tour mountain resort](https://www.youtube.com/watch?v=WHgL4rkby68) |
| 62,979.3 | 818,731 | 13 | Bloomberg Originals | [The Technology Transforming China’s Factories | Bloomberg Primer](https://www.youtube.com/watch?v=iDJGz9NHZP4) |
| 62,541.0 | 62,541 | 1 | Stanley "Dirt Monkey | [The Most Insane Tools I found at Sema 2026](https://www.youtube.com/watch?v=K6I6MS9SVng) |
| 57,652.7 | 864,791 | 15 | Machine Activities | [Heavy SANY spreading crusher run gravel to build a road through the fi](https://www.youtube.com/watch?v=niuYHMegWdU) |

## Channels by repeatability (share of all listed videos ≥ 3× the channel's median)

| Channel | Subs | Outlier rate (listing) | DB videos | DB outliers |
|---|---|---|---|---|
| Technology Future | 27,000 | 0.386 | 12 | 8 |
| Military Factory | 65,900 | 0.366 | 15 | 10 |
| Machine Eye | 335,000 | 0.361 | 18 | 10 |
| Massive Machina | 5,460 | 0.344 | 11 | 8 |
| Tech Vibe | 51,600 | 0.333 | 13 | 9 |
| TITAN STUDIO  | 146,000 | 0.327 | 11 | 2 |
| The China Reporter | 24,500 | 0.321 | 11 | 9 |
| Civil Mentors | 213,000 | 0.314 | 16 | 10 |
| Mandarin Tech | 76,300 | 0.313 | 17 | 11 |
| Digforge | 61 | 0.312 | 9 | 0 |
| Miracle Process | 352,000 | 0.31 | 24 | 14 |
| Elliot Harrow | 2,560 | 0.308 | 15 | 12 |
| Hidden World Docs | 33,000 | 0.306 | 13 | 9 |
| Scale & Steel | 105 | 0.303 | 10 | 0 |
| Amazing Technology | 559,000 | 0.302 | 13 | 7 |
| Newman Tractor | 26,700 | 0.299 | 10 | 7 |
| Agriculture Insight | 264,000 | 0.297 | 14 | 10 |
| SatisFactory Process | 365,000 | 0.296 | 13 | 10 |
| Prime Insights | 112,000 | 0.295 | 12 | 9 |
| WheelFactor | 62,400 | 0.29 | 18 | 10 |
| Hank Mercer | 4,410 | 0.288 | 11 | 7 |
| D.Machinery | 1,010,000 | 0.278 | 13 | 12 |
| Frengen Engineering | 100,000 | 0.275 | 10 | 8 |
| NextGen Manufacturing | 176,000 | 0.271 | 17 | 11 |
| Extreme Machines | 68,200 | 0.262 | 12 | 8 |
| How To Make Things | 128,000 | 0.255 | 20 | 11 |
| Farm Iron Report | 126 | 0.255 | 10 | 0 |
| BuildWitt | 678,000 | 0.251 | 16 | 13 |
| YouCanDo TV | 261,000 | 0.248 | 19 | 7 |
| EbikeSchool.com | 437,000 | 0.247 | 13 | 11 |

## Reading the table
- `×channel median` is the strongest single signal: it asks whether the *channel's own audience* over-responded to this video.
- `×subs` is only reported for channels with ≥ 1,000 subscribers; a huge ratio on a 100-sub channel is noise.
- Age-adjusted velocity (views/day) favours recent uploads; cross-check with `×channel median` before treating velocity as an outlier.
- Compilations, fails and children's content were excluded from this table but remain in the JSON with their scores.
