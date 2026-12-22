#!/usr/bin/env python3
"""机器人评测底表：成交价（公告原文逐条核对）+ 真机成绩 + 模型适配 → src/data/robots.json
用法：python3 scripts/build_robots.py [抓取目录，默认 ~/SinanLab/robot-eval-raw]
规则：每条成交价必须能在公告原文里找到同一个数字，找不到就报错退出；不补值、不猜。"""
import json,re,sys,html,statistics as st,datetime
from collections import defaultdict
from pathlib import Path
S=Path(sys.argv[1] if len(sys.argv)>1 else Path.home()/'SinanLab/robot-eval-raw'); ROOT=Path(__file__).resolve().parent.parent; G=ROOT/'src/content/generated'
J=lambda p:json.load(open(p,encoding='utf-8'))
N=J(S/'deals/notices.json')
def page(f):
    t=open(S/'deals'/f,'rb').read()
    try:t=t.decode('utf-8')
    except UnicodeDecodeError:t=t.decode('gb18030','ignore')
    return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t)))
X={ # 单独取的公告：短名 → (网址, 文件)
 'heu':('https://www.ccgp.gov.cn/cggg/zygg/cjgg/202506/t20250620_24817889.htm','heu.html'),
 'shu':('http://www.dav01.com/bid/2024/08/b892978.html','shu.html'),
 'suat':('https://suat-sz.edu.cn/info/1071/4739.htm','suat1.html'),
 'tongji':('https://xxgk.tongji.edu.cn/index.php?classid=4577&newsid=19791&t=show','tj1.html'),
 'buaa':('https://zbcg.buaa.edu.cn/info/1048/47269.htm','buaa.html'),
 'szu':('https://bidding.szu.edu.cn/info/1023/31190.htm','szu.html'),
 'hust':('http://cgzx.hust.edu.cn/jgfscg/22646.chtml','hust.html'),
 'ccut':('https://www.zsjypt.cn/artical/55/220196','ccut.html'),
 'paper':('https://www.tmtpost.com/8099369.html','tmt.html')}
def src(k):
    if k in X: return X[k][0],page(X[k][1])
    h=[(u,t) for u,t in N.items() if k in u]
    assert len(h)==1,(k,len(h)); return h[0]
D=[l.split('|') for l in open(ROOT/'data/robots/deals.txt',encoding='utf-8').read().splitlines() if l.strip() and not l.startswith('#')]
deals=defaultdict(list); bad=[]
for rid,ver,price,qty,buyer,date,key,*fl in D:
    u,t=src(key); p=float(price); flat=re.sub(r'[,，]','',t)
    ok=any(s in flat for s in (str(int(p)),f'{p:.2f}',f'{p/10000:g}万'))
    if not ok or (buyer[:4] not in t and key not in('szu',)): bad.append((rid,price,buyer,key,ok))
    deals[rid].append(dict(ver=ver,price=int(p),qty=int(qty),buyer=buyer,date=date,url=u,kit=bool(fl)))
if bad: print('对不上原文：',*bad,sep='\n  '); sys.exit(1)
for v in deals.values():
    base=[d['price'] for d in v if not d['kit']]; m=st.median(base) if base else 0
    for d in v: d['bundle']=d['kit'] or (len(base)>=3 and d['price']>2*m)   # 高于同款中位两倍：多半含软件/培训/配套，不进中位数
    v.sort(key=lambda d:d['price'])
R=J(ROOT/'data/robots/robots.json'); C=J(G/'compat.json'); M={m['id']:m for m in J(G/'models.json')}; A={a['id']:a for a in J(G/'activity.json')}
for r in R:
    ds=deals.get(r['id'],[]); r['deals']=ds; cl=[d['price'] for d in ds if not d['bundle']]
    r['deal_mid']=int(st.median(cl)) if len(cl)>=3 else None; r['deal_lo']=min(cl) if cl else None; r['deal_hi']=max(cl) if cl else None
    r['units']=sum(d['qty'] for d in ds)
    r['models']=None
    if r.get('emb'):
        L=[]
        for c in C:
            if c['embodiment_id'] in r['emb'] and c['status'] in('official','community_verified'):
                m=M[c['model_id']]; dd=((A.get(m['id']) or {}).get('github') or {}).get('days_since_push')
                if m['id'] not in [x['id'] for x in L]: L.append(dict(id=m['id'],name=m['name'],org=m['org'],days=dd,comm=m['commercial_ok']))
        L.sort(key=lambda x:(x['days'] is None,x['days'] or 0)); r['models']=L
# 没写明支持、但有人在这台真机上跑过并公布了成绩的模型
LB='https://arxiv.org/html/2601.18692'; GO='https://arxiv.org/pdf/2503.06669'
RAN={'unitree-g1':[('gr00t-n1.5-3b','https://research.nvidia.com/labs/gear/gr00t-n1_5/')],
 'agibot-genie-g1':[('pi0',GO),('rdt-1b',GO)]+[(m,LB) for m in('pi0.5','gr00t-n1.6-3b','wall-oss','lingbot-vla-4b')],
 **{k:[(m,LB) for m in('pi0.5','gr00t-n1.6-3b','wall-oss','lingbot-vla-4b')] for k in('cobot-magic','galaxea-r1pro','leju-kuavo')}}
for r in R:
    for mid,url in RAN.get(r['id'],[]):
        r['models']=r['models'] or []
        if mid in [x['id'] for x in r['models']]: continue
        m=M[mid]; dd=((A.get(mid) or {}).get('github') or {}).get('days_since_push'); r['models'].append(dict(id=mid,name=m['name'],org=m['org'],days=dd,comm=m['commercial_ok'],ran=url))
    if r['models']: r['models'].sort(key=lambda x:(x['days'] is None,x['days'] or 0))
extra=set(deals)-{r['id'] for r in R}; assert not extra,extra
# —— 桌面活：老题库 30 项，只取把 30 项全跑完的 22 支队伍 ——
T={t['task_id']:t for t in J(S/'rc/v1-bench.json')[0]['tasks']}; full={(x['display_name'],x['user_name']):x for x in J(S/'rc/v1-leaderboard_all.json')}
g=defaultdict(dict)
for a in J(S/'rc/v1-leaderboard_task_all.json'):
    k=(a['display_name'],a['user_name'])
    if k in full: g[a['task_id']][k[0]]=max(a['success_ratio'],g[a['task_id']].get(k[0],0))
zh=J(ROOT/'data/robots/tasks_zh.json'); BOT={'ALOHA':'cobot-magic','ARX5':'arx-x5','UR5':'ur5','Franka':'franka-panda'}
tasks=[]
for tid,v in g.items():
    t=T[tid]; z=zh[t['task_name']]; tag=next(x for x in t['task_tag'] if x in BOT)
    b=max(v.values()); tasks.append(dict(id=t['task_name'],zh=z[0],kind=z[1],bot=BOT[tag],best=round(b*100),best_by=[k for k,x in v.items() if x==b][:3],mid=round(st.median_low(v.values())*100),ge50=sum(x>=.5 for x in v.values()),n=len(v),all=sorted(round(x*100) for x in v.values())))
tasks.sort(key=lambda t:(-t['mid'],-t['best']))
teams=sorted((dict(name=x['display_name'],org=x['user_name'],sr=round(x['success_ratio']*100,1)) for x in full.values()),key=lambda x:-x['sr'])
v2=[dict(name=x['display_name'],sr=round(x['success_ratio']*100,1),n=x['task_count'],d=max(r['running_end_time'] for r in x['task_results'])[:10]) for x in J(S/'rc/v2-leaderboard_table30_v2.json') if x['task_count']>=29]
# —— 通用大模型直接指挥机器人：成绩 × 我们算力账本里的参考价 ——
P={m['id'].replace('.','-'):m for m in J(Path.home()/'SinanLab/compass/site/data_v2.json')['models']}; fx=J(Path.home()/'SinanLab/compass/site/data_v2.json')['fx']; fx=fx['rate']
ZT={t['task_id']:zh['zero_'+t['task_name']] for t in J(S/'rc/zero-bench.json')[0]['tasks']}; zero=[]
for x in J(S/'rc/zero-leaderboard_zero.json'):
    p=P.get(x['display_name'].replace('.','-')); f=(p or {}).get('floor') or {}
    # 站方口径：input_tokens 等是每次尝试的平均（含失败）。试一次 = 用量 × 标价；干成一次 = 试一次 ÷ 成功率。没算缓存折扣。
    one=done=None
    if f.get('in') is not None and f.get('out') is not None and x.get('input_tokens'):
        one=(x['input_tokens']*f['in']+x['output_tokens']*f['out'])/1e6*fx; done=round(one/x['success_ratio'],1) if x['success_ratio'] else None; one=round(one,1)
    zero.append(dict(name=x['display_name'],sr=round(x['success_ratio']*100,1),one=one,done=done,min=round(x['duration']/60,1) if x.get('duration') else None,tasks={ZT[r['task_id']]:round(r['success_ratio']*100) for r in x['task_results']},cid=(p or {}).get('id'),d=x['last_submit_time'][:10]))
# —— 巡检、接待两个场景：手工核对的资料 + 回原文再对一遍 ——
PT=J(ROOT/'data/robots/patrol.json'); RC=J(ROOT/'data/robots/reception.json')
def sc(f): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>',' ',open(S/'scene'/f,encoding='utf-8',errors='ignore').read()))))
need=[]; t=sc('mbp.html')
for row in PT['gauge']['rows']:
    m=re.search(re.escape(row[0])+r' ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)',t); g_=[float(m[i]) for i in(1,4,5,6,7)] if m else None
    if g_!=row[2:]: need.append((row[0],g_,row[2:]))
v=open(S/'scene/vectara.md',encoding='utf-8').read(); H=RC['halu']; rows=[]
for k,pid,rate in H['rows']:
    if not re.search(r'\|'+re.escape(k)+r'\|'+re.escape(f'{rate} %')+r'\|',v): need.append((k,rate))
    f=(next((m for m in J(Path.home()/'SinanLab/compass/site/data_v2.json')['models'] if m['id']==pid),None) or {}); q=f.get('floor') or {}
    rows.append(dict(id=pid,name=f.get('name') or pid,rate=rate,cost=round((H['tin']*q['in']+H['tout']*q['out'])/1e3*fx,2) if q.get('in') is not None and q.get('out') is not None else None))   # 每 1,000 个问题的模型费（元）
H['rows']=rows
for f,ws in {'g1.html':['39.12','4.43','132 original training images and 43 test images'],'zdx.html':['5000台','15亿元'],'sgcc_36kr.html':['50至80万元'],'auto_gap.html':['外扩了三米'],'ex1.html':['Ex db eb IIB T4 Gb'],'ex2.html':['Ex IIC T6 Gb','>99%'],'ex3.html':['普遍超过150万元','普遍低于120万元'],
 'rent_hz.html':['2000元左右','300元/天','操作员也需加300元/天','跌幅已超七成'],'rent_bj.html':['2199元','包含工程师人工费和差旅费'],'rent_nbd.html':['20%—30%','2至3小时','配备一名技术人员'],'wj_deal.html':['630000.00'],'wj_req.html':['双足展厅导览机器人'],'x2.html':['约 2 小时','≤1.5 小时'],
 'dp1.html':['IP66','IP67','-30°C','30cm','35 kg'],'dp6.html':['20cm','IP67'],'dp7.html':['15cm','0°C ~ 40°C'],'ua2.html':['IP56','30cm','>3 hours'],'ub2.html':['20~25cm','autonomous charging','> 4h'],'ugo2.html':['About 16cm']}.items():
    x=sc(f).replace(' ',''); need+=[(f,w) for w in ws if w.replace(' ','') not in x]
for q in RC['rent']:
    c=[d['price'] for d in deals[q['id']] if d['ver']==q['buy'] and not d['bundle']]; assert c,q; q['price']=min(c); q['src']=next(d for d in deals[q['id']] if d['price']==q['price'])
    r0=next(r for r in R if r['id']==q['id']); q['mid']=r0['deal_mid']
if need: print('场景资料对不上原文：',*need,sep='\n  '); sys.exit(1)
asof=re.search(r'^# 截至 (\d{4}-\d\d-\d\d)',open(ROOT/'data/robots/deals.txt',encoding='utf-8').read(),re.M).group(1)   # 成交价最后一次整理的日期，手工改，不随每天重算变
out=dict(generated=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date().isoformat(),deals_at=asof,n_models=len(M),robots=R,tasks=tasks,teams=teams,v2=v2,zero=zero,fx=fx,pairs=J(ROOT/'data/robots/pairs.json'),market=J(ROOT/'data/robots/market.json'),patrol=PT,reception=RC)
(ROOT/'src/data').mkdir(exist_ok=True); json.dump(out,open(ROOT/'src/data/robots.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('机器人',len(R),'| 成交记录',sum(map(len,deals.values())),'| 其中含配套或偏高',sum(d['bundle'] for v in deals.values() for d in v),'| 任务',len(tasks),'| 大模型',len(zero),'有价',sum(z['one'] is not None for z in zero),'| 汇率',fx)
for r in R: print(' ',r['name'],'|',len(r['deals']),'条','中位',r['deal_mid'],r['deal_lo'],r['deal_hi'],'| 模型',None if r['models'] is None else (len(r['models']),sum((m['days'] or 999)<=180 for m in r['models'])))
