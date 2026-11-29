#!/usr/bin/env python3
"""Hand-coded taxonomy of Gritty Industry's 40 titles (analyst judgement, labelled as such) + group statistics from measured Studio metrics."""
import json, os, statistics
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# format: id: (format, subject_category, named_rival_brand, us_market_hook, scale_or_number_in_title)
T={
'GCp-r15Up8A':('what_if_threat','supply_chain_pharma',None,True,False),
'JRe8NwKptjQ':('china_vs_america_comparison','shipbuilding_naval',None,True,False),
'f0KT2yOiESI':('china_built_the_x','port_cranes',None,True,False),
'mkx3UMdgLRk':('how_china_went_from','automotive_industry',None,False,True),
'dEWRiTz0-cY':('china_quietly_taking_over','semiconductors',None,False,False),
'YG1AUL1AHic':('china_vs_west_comparison','nuclear_energy',None,False,True),
'2jTOpL00puc':('x_killer','heavy_machinery_excavator','Caterpillar',False,True),
'pX7oq0xUEmo':('china_quietly_built','rail_transit',None,True,False),
'hNELwzw2wAg':('china_just_took_over','machine_tools',None,False,False),
'Ic5shpd1wEE':('x_killer','agricultural_machinery','John Deere',False,True),
'CLZXEsMwzAs':('x_killer','heavy_machinery_electric','Diesel (generic)',False,False),
'Yf0kvBEMacA':('x_killer','mining_truck_electric','Diesel (generic)',False,True),
'guRL6Nk1SR4':('china_just_started','ev_charging',None,False,True),
'4XxrU67Jv1o':('x_killer','pickup_truck','Ford F-150',True,False),
'LUfa5IANbUw':('china_built_a_city','civic_infrastructure_waste',None,False,False),
'j9SXNB26pA8':('china_built_a_city','civic_infrastructure_traffic',None,False,False),
'EnwI4U8WQRk':('x_killer','diesel_engine','Cummins',False,False),
'ld_r7RHehlE':('china_overtook_x','home_appliances','Whirlpool',True,False),
'V2pP6q9nVX8':('china_overtook_x','smartphones','Apple',False,False),
'nEOYT-X6Vdg':('x_killer','home_appliances','Dyson',False,True),
'MEhjNrhgEKo':('x_killer','semi_truck','Peterbilt',True,False),
'cGVCTBYi8RI':('x_killer','school_bus','School bus (Blue Bird implied)',True,False),
'dMcTEWngyGk':('x_destroying_y_empire','heavy_machinery_excavator','Caterpillar',False,True),
'0lwaxsGlmJQ':('just_landed_in_america','heavy_machinery_electric_excavator',None,True,True),
'J-gy681zfJA':('x_killer','semi_truck','Mack',True,False),
'hLziKN3tpWM':('heres_what_happened','mining_autonomous_trucks',None,False,True),
'uRGscccxZRk':('listicle','electric_trucks',None,False,True),
'-uLE03vGx3o':('america_said_impossible','mega_machine',None,True,True),
'ZnQcA4JoH8g':('leave_you_speechless','construction_robots',None,False,False),
'QWWUKaZOPrM':('x_is_losing_everything','agricultural_machinery','John Deere',True,False),
'QEK_6ztwU_s':('insane_shocked_clickbait','electric_trucks','BYD',False,True),
'3WgBhrafeFU':('inside_chinas_x_factory','heavy_machinery_excavator','Caterpillar',False,False),
'-9ilQEypkVE':('x_killer','compact_equipment','Bobcat',True,False),
'268nS51TlTk':('china_just_built_number_ton','mega_crane',None,False,True),
'Xss7aMVLFIU':('inside_chinas_x_factory','mining_truck','Caterpillar',False,True),
'3sASRqQW53I':('why_chinese_x_so_cheap','agricultural_machinery',None,True,False),
'930-eUHTeOI':('x_killer','trailers',None,True,True),
'Z_miulWocjg':('this_video_will_change','heavy_machinery_excavator','Caterpillar',False,False),
'9m-AXlwPIFE':('inside_chinas_x_factory','electric_motors',None,False,False),
'16inwmDECAI':('america_waits_x_years','fire_truck',None,True,True),
}
d=json.load(open(os.path.join(ROOT,'data','own_video_analytics.json')))
vids={v['video_id']:v for v in d['videos']}
missing=set(vids)-set(T); extra=set(T)-set(vids)
if missing or extra: print('ID MISMATCH',missing,extra)
# attach
for vid,(fmt,subj,brand,us,scale) in T.items():
    if vid in vids:
        vids[vid]['taxonomy']={'_source':'analyst classification 2026-11-29 (judgement, not measured)','format':fmt,'subject_category':subj,
          'named_rival_brand':brand,'us_market_hook_in_title':us,'number_or_scale_in_title':scale,
          'macro_subject':('heavy_machinery_vehicles' if any(k in subj for k in ['machinery','truck','excavator','engine','bus','pickup','crane','trailer','fire','compact','mega_machine','mining','equipment']) else
                           'consumer_tech' if any(k in subj for k in ['appliance','smartphone','semiconductor']) else
                           'infrastructure_energy_civic' if any(k in subj for k in ['infrastructure','nuclear','ev_charging','rail','port','ship']) else 'industry_macro')}
json.dump(d,open(os.path.join(ROOT,'data','own_video_analytics.json'),'w'),indent=1,ensure_ascii=False)
def grp(key):
    g={}
    for v in d['videos']:
        k=v['taxonomy'][key]; g.setdefault(k,[]).append(v)
    rows=[]
    for k,vs in g.items():
        s=[x['studio_metrics'] for x in vs]
        rows.append((k,len(vs),statistics.median(x['views'] for x in s),round(statistics.median(x['ctr_pct'] for x in s),2),statistics.median(x['impressions'] for x in s),round(statistics.median(x['avg_pct_viewed'] for x in s),1),round(statistics.median(x['rpm_usd'] for x in s),2)))
    rows.sort(key=lambda r:-r[2]); return rows
for key in ['format','macro_subject','us_market_hook_in_title','number_or_scale_in_title']:
    print(f'\n== by {key}: (n, median views, median CTR%, median impressions, median %viewed, median RPM)')
    for r in grp(key): print(f'  {str(r[0]):42} n={r[1]:<2} views={r[2]:>7} ctr={r[3]:>5} imp={r[4]:>8} pct={r[5]:>5} rpm={r[6]}')
print('\n== named rival brand present vs absent')
for flag in [True,False]:
    vs=[v['studio_metrics'] for v in d['videos'] if (v['taxonomy']['named_rival_brand'] is not None)==flag]
    print(f'  brand={flag}: n={len(vs)} median views={statistics.median(x["views"] for x in vs)} median ctr={round(statistics.median(x["ctr_pct"] for x in vs),2)} median imp={statistics.median(x["impressions"] for x in vs)}')
print('\n== x_killer series in publish order (views, impressions, ctr, %viewed)')
for v in d['videos']:
    if v['taxonomy']['format']=='x_killer':
        s=v['studio_metrics']; print(f"  {v['publish_date']} {s['views']:>7} {s['impressions']:>8} {s['ctr_pct']:>5} {s['avg_pct_viewed']:>5}  {str(v['taxonomy']['named_rival_brand']):<28} {v['title'][:60]}")
# CTR vs impressions correlation
import math
xs=[math.log10(v['studio_metrics']['impressions']) for v in d['videos']]; ys=[v['studio_metrics']['ctr_pct'] for v in d['videos']]; zs=[v['studio_metrics']['avg_pct_viewed'] for v in d['videos']]
def corr(a,b):
    ma,mb=statistics.mean(a),statistics.mean(b); return round(sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b)),3)
print('\ncorr(log impressions, CTR)=',corr(xs,ys),' corr(log impressions, %viewed)=',corr(xs,zs),' corr(CTR, %viewed)=',corr(ys,zs))
