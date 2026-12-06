import statistics as st
# id, channel, views, subs, age_days, niche(machines/industry=1), features
# features: twist=short twist/verdict text; neg="NO/CAN'T" negation; brand=US brand named in text; num=number in text;
# list=top+bottom list sandwich; pair=two machines on one ground; scale=small person for scale; circle=red circle/arrow pointer;
# bright=bright daylight/lit; notext; face=politician/presenter/reaction face; news=BREAKING NEWS banner; q=question mark
D=[
('BnIKrcU2yOQ','Elliot Harrow',170006,2590,30,1,'twist pair bright'),
('BKr3E9hjUOc','Elliot Harrow',108808,2590,30,1,'twist bright'),
('ew0qTWCSlsI','Highway Iron',187522,2140,60,1,'twist bright'),
('2_FQQBp3AT4','Robert MacKenzie',222158,4700,60,1,'face news bright'),
('ehYGARyyS9M','Robert MacKenzie',16545,4700,60,1,'face num pair circle bright q'),
('IVUYv3gv9zE','Pruitt Engineered',120937,8950,30,1,'face num circle bright'),
('a1sYdQkPwng','Pruitt Engineered',3332,8950,21,1,'face bright'),
('rvDSC47HfSA','China Engineered Docs',126643,5380,21,1,'face news num twist'),
('IJU-cVUZuRM','China Engineered Docs',30031,5380,21,1,'face news num brand'),
('gwFr9ACo8O8','Hank Mercer',79905,4430,60,1,'face brand twist bright'),
('EQQ_ZNjnmZw','Hank Mercer',13545,4430,60,1,'face brand bright q'),
('KR0QQcmPeJE','Henry Calloway',78234,1060,21,1,'list num twist pair bright'),
('StFdBPOfv5g','Henry Calloway',1484,1060,5,1,'num circle bright'),
('ebVa-k1E4HA','Machine Beasts',46910,1480,60,1,'notext scale bright'),
('hdH5ahBULWA','Machine Beasts',35336,1480,7,1,'notext scale bright'),
('z8cK-2-5mRQ','Shop Floor Record',47903,570,21,1,'num bright'),
('8Mc7yexn1lE','Shop Floor Record',1719,570,4,1,'twist brand'),
('yyG5N9GxgXs','Age of Rails',244270,443,14,1,'twist circle'),
('qwVTU27zXno','The Last Factory Shift',311678,1190,28,1,'notext scale'),
('WFiW0KXDTXE','Farming Machinery US',175297,4950,21,1,'twist neg bright'),
('ti_QqCJQYEI','Manual dos Caminhoes',68100,1650,3,1,'twist neg circle'),
('tOjFFLc3RZY','Shaft Alley',114267,2710,6,1,'twist neg circle bright'),
('8xjX77uv000','Imperios de Ferro',117569,5180,21,1,'face q'),
('EbXwLTu_2-E','Istoriya',359512,5430,21,1,'face'),
('viyJHIBQBbs','When America Made Everything',97057,9930,21,1,'twist bright'),
('31DGbn2w7zo','The China Reporter',524815,26300,14,0,'face circle q bright'),
('ODiadSAAm-w','Snap Shift',760112,131000,60,0,'notext bright'),
('pYgJ97-WIEg','Teclyra',119088,9930,21,0,'face circle bright'),
('-xGUOvy9MyU','INGENIUM',89996,10200,28,0,'q'),
('Ab1NZiOZ_FU','Rides Exposed',46790,4320,4,0,'list twist bright'),
('92nPVU9Cgzw','Rides Exposed',27561,4320,28,0,'face num'),
]
rows=[]
for vid,ch,v,s,a,n,f in D:
    rows.append(dict(vid=vid,ch=ch,v=v,ratio=v/s,vpd=v/max(a,1),f=set(f.split())))
F=['twist','neg','list','pair','scale','circle','brand','num','notext','face','news','q','bright']
print(f"{'feature':8} {'n':>3} {'med ratio with':>15} {'without':>8} {'med views/day with':>19} {'without':>8}")
for k in F:
    w=[r for r in rows if k in r['f']]; o=[r for r in rows if k not in r['f']]
    if not w: continue
    print(f"{k:8} {len(w):3} {st.median(r['ratio'] for r in w):15.1f} {st.median(r['ratio'] for r in o):8.1f} {st.median(r['vpd'] for r in w):19,.0f} {st.median(r['vpd'] for r in o):8,.0f}")
