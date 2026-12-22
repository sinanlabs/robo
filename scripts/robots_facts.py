#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""机器人资料（人工核对、每条带出处）→ data/robots/*.json。改资料改这里，再跑 build_robots.py。"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent/'data/robots'
def W(f,d): (P/f).write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
UT='https://static.sse.com.cn/stock/disclosure/announcement/c/202603/002178_20260320_OE27.pdf'
YS='https://static.sse.com.cn/stock/disclosure/announcement/c/202605/002190_20260518_G44F.pdf'
LJ='https://pdf.dfcfw.com/pdf/H2_AN202605191822449150_1.pdf'
u='https://www.unitree.com/'
def r(id,name,maker,form,emb=None,lst=None,lu=None,avg=None,av=None,au=None,ship=None,su=None,eol=False,note=None):
    return dict(id=id,name=name,maker=maker,form=form,emb=emb,list=lst,list_url=lu,avg=avg,avg_v=av,avg_url=au,ship=ship,ship_url=su,eol=eol,note=note)
W('robots.json',[
r('unitree-g1','G1','宇树科技','biped',['unitree-g1'],'官网 1.35 万美元起（标准版，不含税和运费）',u+'g1',ship='2025 年 1–9 月销售 3,395 台，2024 年全年 257 台',su=UT,note='学校买的多是 EDU 教育版，官网不标价。'),
r('unitree-r1','R1','宇树科技','biped',None,'官网 4,900 美元起，R1 为 5,900 美元（不含税和运费）',u+'R1'),
r('unitree-h1','H1 / H1-2','宇树科技','biped',['unitree-h1']),
r('unitree-h2','H2','宇树科技','biped',None,'官网 2.99 万美元（不含税和运费），EDU 版询价',u+'H2'),
r('leju-kuavo','夸父 KUAVO','乐聚','biped',None,avg='2025 年平均每台 30.81 万元，2024 年 41.39 万元',av=308100,au=LJ,ship='2025 年销售 577 台，2024 年 32 台',su=LJ,note='同一系列的采购公告从 29.7 万元到 80.6 万元都有，媒体还统计到一笔 164.8 万元。签约前要问清包含哪些软件、培训和配套。'),
r('agibot-x2','灵犀 X2','智元','biped'),
r('agibot-a2','远征 A2 / A3','智元','biped'),
r('tiangong','天工（TK2201 / 3.0）','优必选 / 北京人形','biped'),
r('ubtech-walker-s2','Walker S2 EDU','优必选','biped'),
r('booster-t2','BOOSTER T2','加速进化','biped'),
r('noetix-e1','E1','松延动力','biped'),
r('noetix-bumi','Bumi','松延动力','biped'),
r('fourier-gr','GR-2','傅利叶','biped',['fourier-gr'],'只卖给企业和机构，官网未标价'),
r('fourier-n1','N1','傅利叶','biped'),
r('agibot-genie-g1','精灵 G1','智元','wheeled',['agibot-genie-g1']),
r('agibot-g2','精灵 G2','智元','wheeled'),
r('unitree-g1d','G1-D','宇树科技','wheeled'),
r('galaxea-r1pro','R1 Pro','星海图','wheeled',['galaxea-r1pro'],'官网未标价'),
r('galaxea-r1lite','R1 Lite','星海图','wheeled'),
r('cobot-magic','Cobot Magic（ALOHA 双臂）','松灵','wheeled',['aloha-2']),
r('dos-w1','DOS-W1 双臂','原力灵机','arm',note='RoboChallenge 新题库和大模型测试用的双臂机器人。'),
r('agilex-piper','PiPER','松灵','arm',['agilex-piper'],'官网 1,999 美元'),
r('so-101','SO-101','LeRobot 开源','arm',['so-101'],'自己买零件组装，从动臂约 122 美元，主从一对约 230 美元'),
r('arx-x5','ARX X5','方舟无限','arm'),
r('ur5','UR5 / UR5e','优傲','arm'),
r('franka-fr3','FR3','Franka','arm',['franka-fr3'],'官网未标价'),
r('franka-panda','Panda','Franka','arm',['franka-panda'],eol=True,note='已停产，由 FR3 接替。'),
r('widowx-250s','WidowX 250 S','Trossen','arm',['widowx-250s'],eol=True,note='已停产。'),
r('realman-rm65','RM65','睿尔曼','arm'),
r('dobot-cr','CR / Nova 系列','越疆','arm'),
r('unitree-go2','Go2','宇树科技','dog',None,'官网 1,600 / 2,800 / 4,500 美元三档（不含税和运费），EDU 版询价',u+'go2'),
r('unitree-go2w','Go2-W（轮足）','宇树科技','dog'),
r('unitree-b2','B2 / B2-W','宇树科技','dog'),
r('unitree-a2','A2 / A2-W','宇树科技','dog'),
r('deep-x30','绝影 X 系列','云深处','dog',None,avg='2025 年平均每台 28.75 万元，2024 年 26.28 万元',av=287500,au=YS,ship='2025 年销售 681 台，2024 年 266 台',su=YS),
r('deep-m20','山猫 M 系列（轮足）','云深处','dog',None,avg='2025 年平均每台 19.76 万元',av=197600,au=YS,ship='2025 年销售 377 台',su=YS),
r('deep-lite3','绝影 Lite 系列','云深处','dog',None,avg='2025 年平均每台 2.77 万元，2024 年 2.93 万元',av=27700,au=YS,ship='2025 年销售 1,850 台，2024 年 630 台',su=YS),
])
W('tasks_zh.json',{
'pour_fries_into_plate':['开盒把薯条倒进盘子','用工具'],'stack_bowls':['把三只碗叠起来','摆放叠放'],'make_vegetarian_sandwich':['做一份素三明治','精细活'],
'clean_dining_table':['收拾餐桌，废物和餐具分开','分拣归类'],'place_shoes_on_rack':['把一双鞋放上鞋架','摆放叠放'],'put_pen_into_pencil_case':['把笔放进笔袋','收纳装盒'],
'stick_tape_to_box':['撕胶带贴到盒子上','精细活'],'scan_QR_code':['拿扫码枪扫药盒','用工具'],'arrange_paper_cups':['把纸杯叠好放上架','摆放叠放'],
'open_the_drawer':['拉开抽屉','开关按压'],'put_cup_on_coaster':['把杯子放到杯垫上','摆放叠放'],'arrange_flowers':['把三枝花插进花瓶','精细活'],
'fold_dishcloth':['把抹布对折两次','软的东西'],'water_potted_plant':['拿水壶浇花','用工具'],'sort_electronic_products':['四件电子产品分类放好','分拣归类'],
'sweep_the_rubbish':['用扫帚把碎屑扫进簸箕','用工具'],'arrange_fruits_in_basket':['把四个水果放进篮子','收纳装盒'],'shred_scrap_paper':['把纸送进碎纸机','软的东西'],
'put_opener_in_drawer':['把开罐器收进抽屉','收纳装盒'],'search_green_boxes':['从一堆积木里挑出绿色的','分拣归类'],'wipe_the_table':['抽纸巾把桌子擦干净','软的东西'],
'set_the_plates':['把三个盘子立上盘架','摆放叠放'],'stack_color_blocks':['把黄积木叠到橙积木上','摆放叠放'],'hang_toothbrush_cup':['把牙刷杯挂上杯架','精细活'],
'turn_on_light_switch':['按开关开灯','开关按压'],'sort_books':['三本书归到对应书区','分拣归类'],'turn_on_faucet':['打开水龙头','开关按压'],
'press_three_buttons':['按顺序按三个按钮','开关按压'],'plug_in_network_cable':['把网线插进主机','精细活'],'move_objects_into_box':['把桌上杂物收进盒子','收纳装盒'],
'zero_knock_over_bottles':'按高矮推倒两个水瓶','zero_place_block':'把大积木放到盘子上','zero_pick_up_doll':'把穿蓝衣服的玩偶放进盒子',
'zero_fix_equation':'移动一根小棒让算式成立','zero_write_z0':'一手扶纸一手写字','zero_untangle_cable':'解开缠住的数据线'})
W('pairs.json',[
{'title':'2026 年 1 月：四台机器人，同样 100 个任务','by':'LingBot 团队（表中 LingBot 模型的开发方）自己测的，每台每个任务 15 次','url':'https://arxiv.org/html/2601.18692','models':['WALL-OSS','GR00T N1.6','π0.5','LingBot-VLA（带深度）'],
 'rows':[['agibot-genie-g1','智元 G1（轮式）',[2.99,5.23,7.77,11.98]],['cobot-magic','松灵 AgileX（轮式）',[2.26,3.26,17.20,18.93]],['galaxea-r1pro','星海图 R1 Pro（轮式）',[6.89,14.29,14.10,20.98]],['leju-kuavo','乐聚 KUAVO 4 Pro（双足）',[3.26,6.45,12.91,15.60]]]},
{'title':'2026 年 7 月：两台机器人，换了新一代模型','by':'LingBot 团队自己测的，没写每个任务测了几次','url':'https://github.com/robbyant/lingbot-vla-v2','models':['GR00T N1.7','π0.5','LingBot-VLA 1.0','LingBot-VLA 2.0'],
 'rows':[['cobot-magic','松灵 Cobot Magic',[17.8,32.2,30.0,34.4]],['galaxea-r1pro','星海图 R1 Pro',[5.6,8.9,15.6,15.6]]]}])
W('market.json',{
'price':{'url':UT,'name':'宇树科技上市申报文件','years':['2022','2023','2024','2025 前三季度'],'dog':[3.86,3.83,3.23,2.72],'dog_n':[2403,3121,7136,17946],'bot':[None,59.34,26.07,16.76],'bot_n':[None,5,410,3551]},
'ship':[{'who':'IDC','v':'约 2.5 万台','n':25000,'url':'https://www.idc.com/?p=121156','det':'只公布了总量'},{'who':'Counterpoint','v':'超 2.2 万台','n':22000,'url':'https://news.qq.com/rain/a/20260820A06HTR00','det':'智元约 9,700 台，宇树超 7,000 台'},{'who':'SAG','v':'约 1.91 万台','n':19100,'url':'https://stock.10jqka.com.cn/20260812/c678891578.shtml','det':'智元 8,400 台，宇树 5,900 台'}],
'ship_dog':[{'who':'IDC','v':'超 4.9 万台','n':49000,'url':'https://www.idc.com/?p=120909','det':'只公布了总量'},{'who':'Counterpoint','v':'约 3.5 万台','n':35000,'url':'https://finance.eastmoney.com/a/202610103891953071.html','det':'宇树占 37%，智元酷拓占 16.3%'}],
'buyers':{'url':'https://www.tmtpost.com/8099369.html','by':'媒体统计：2025 年春节后至 2026 年 6 月，302 个采购了人形机器人的公开招采项目','total':'18.38 亿元','school_n':205,'school_pct':68,'soe_pct':74}})
# ———— 工厂巡检 ————
OK,NO,UNK='ok','no','unk'; dp='https://www.deeprobotics.cn/index.php/products/detail/'
def dog(id,name,wheel,run,url,**v): return dict(id=id,name=name,wheel=wheel,run=run,url=url,v=v)
EXN=[NO,'官网没写有防爆认证']
W('patrol.json',{
'conds':[['stair','有 20 厘米高的台阶'],['rain','会淋雨、要冲洗'],['cold','冬天低于零下 20 度'],['nav','没人遥控，自己走路线'],['charge','没人换电池，自己回去充'],['ex','有易燃易爆气体']],
'dogs':[
dog('unitree-b2','宇树 B2',False,'带 20 公斤能走 4 小时以上',u+'b2',stair=[OK,'连续爬 20–25 厘米台阶'],rain=[OK,'IP67'],cold=[NO,'最低到零下 20 度'],nav=[UNK,'官网没单列'],charge=[OK,'自动充电是选配'],ex=EXN),
dog('unitree-a2','宇树 A2',False,'带 25 公斤能走 3 小时以上',u+'A2',stair=[OK,'单级最高 30 厘米'],rain=[OK,'标准版 IP56'],cold=[NO,'最低到零下 20 度'],nav=[UNK,'官网没单列'],charge=[UNK,'参数表没写'],ex=EXN),
dog('deep-x30','云深处 X30 Pro',False,'带 20 公斤约 2.5 小时',dp+'6.html',stair=[OK,'最高 20 厘米，刚好够'],rain=[OK,'IP67'],cold=[NO,'最低到零下 20 度'],nav=[OK,'带自主导航'],charge=[OK,'带自主充电'],ex=EXN),
dog('deep-m20','云深处 M20 Pro',True,'带 15 公斤约 2.5 小时',dp+'1.html',stair=[OK,'最高 25 厘米'],rain=[OK,'IP66'],cold=[NO,'最低到零下 20 度'],nav=[OK,'带自主导航'],charge=[OK,'带自主充电'],ex=EXN),
dog('deep-m20','云深处 M20S',True,'带 35 公斤 2.5–3.5 小时',dp+'1.html',stair=[OK,'最高 30 厘米'],rain=[OK,'IP67'],cold=[OK,'最低到零下 30 度'],nav=[OK,'带自主导航'],charge=[OK,'带自主充电'],ex=EXN),
dog('unitree-go2','宇树 Go2',False,'约 1–2 小时，长续航版 2–4 小时',u+'go2',stair=[NO,'最高约 16 厘米'],rain=[UNK,'官网没写防护等级'],cold=[UNK,'官网没写工作温度'],nav=[OK,'建图后能指定路线'],charge=[UNK,'参数表没写'],ex=EXN),
dog('deep-lite3','云深处 Lite3',False,'空载约 1.5–2 小时',dp+'7.html',stair=[NO,'最高 15 厘米'],rain=[UNK,'防护等级一栏空着'],cold=[NO,'最低到 0 度'],nav=[NO,'不带自主导航'],charge=[NO,'不带自主充电'],ex=EXN)],
'ex':{'a':{'n':'具微科技 MOVENEW-P1-ExR','c':'Ex db eb IIB T4 Gb','url':'https://mtz.china.com/touzi/2026/0421/228856.html'},'b':{'n':'量子智能 Q-Quadruped Pro','c':'Ex IIC T6 Gb','url':'https://m.tech.china.com/hea/articles/20260521/202605211874267.html'}},
# MeasureBench 真实照片子集：总分、指针、数字、刻度、组合（%）
'gauge':{'url':'https://flageval-baai.github.io/MeasureBenchPage/','types':[['dial','指针表',711],['dig','数字表',96],['lin','刻度、液位',361],['com','组合表',104]],
 'rows':[['Doubao-Seed-2.0-Pro','豆包 Seed 2.0 Pro',41.7,48.0,76.0,31.6,1.9],['Gemini-3.1-Pro','Gemini 3.1 Pro',36.1,41.8,74.0,24.9,1.0],['GPT-5.4','GPT-5.4',32.9,39.5,60.4,19.4,9.6],['Qwen3-VL-235B','Qwen3-VL 235B',22.6,23.5,64.6,15.2,2.9],['Claude-Sonnet-4.6','Claude Sonnet 4.6',20.1,17.6,61.5,18.3,5.8],['Claude-Opus-4.6','Claude Opus 4.6',18.7,17.3,63.5,13.3,5.8],['Qwen3-VL-8B','Qwen3-VL 8B',15.3,14.5,53.1,11.3,0.0]]},
'tune':{'url':'https://arxiv.org/abs/2608.17723','model':'Qwen2.5-VL-7B','before':39.12,'after':4.43,'train':132,'test':43},
'dyn':{'url':'https://arxiv.org/abs/2604.22829'},'er':{'url':'https://deepmind.google/blog/gemini-robotics-er-1-6','v':93},
'grid':{'url':'https://zhidx.com/p/552717.html','n':5000,'yi':15,'url2':'https://eu.36kr.com/zh/p/3780742359243776'},
'fence':'https://cj.sina.com.cn/articles/view/6187452898/170cd09e200101dnba','exprice':'https://finance.ifeng.com/c/8x4uFf8hkcG','ys':YS})
# ———— 展厅接待 ————
HZ='https://hznews.hangzhou.com.cn/jingji/content/2026-10/14/content_9337309.htm'
W('reception.json',{
'rent':[
 {'id':'agibot-x2','name':'灵犀 X2 青春版','day':2199,'buy':'青春版','by':'擎天租平台价，含工程师人工和差旅，有平台补贴','d':'2026 年 2 月','url':'https://www.bjnews.com.cn/detail/1770110986129876.html','staff':True},
 {'id':'unitree-g1','name':'宇树 G1','day':2000,'buy':'基础版','by':'租赁平台上的常见报价，没写含不含人','d':'2026 年 10 月','url':HZ,'staff':False},
 {'id':'unitree-go2','name':'宇树 Go2 机器狗','day':300,'buy':'AIR','by':'杭州一位租赁商的报价，操作员一天另加 300 元','d':'2026 年 10 月','url':HZ,'staff':False}],
'hz':HZ,'nbd':'https://www.nbd.com.cn/articles/2026-03-13/4292096.html','ut':UT,'lj':LJ,
'wj':{'url':'https://www.wujiang.gov.cn/zgwj/xezbxx/202408/77291774471340c6a15dc5d88da086ec.shtml','req':'https://www.wujiang.gov.cn/zgwj/xezbxx/202408/6bfbe1cfb9124c56844d74b9f0ca6729.shtml','price':630000},
'nx':'https://www.stdaily.com/web/gdxw/2026-11/18/content_615152.html','x2':'https://www.zhiyuan-robot.com/products/X2',
'halu':{'url':'https://github.com/vectara/hallucination-leaderboard','d':'2026-11-30','tin':3000,'tout':200,
 'rows':[['deepseek-ai/DeepSeek-V4.1-Flash','deepseek-v4.1-flash',4.2],['deepseek-ai/DeepSeek-V4-Flash','deepseek-v4-flash',6.4],['openai/gpt-6-sol','gpt-6-sol',6.5],['zai-org/GLM-5.3-Flash','glm-5.3-flash',8.5],['deepseek-ai/DeepSeek-V4-Pro','deepseek-v4-pro',8.6],['openai/gpt-6-astra','gpt-6-astra',8.7],['anthropic/claude-opus-5-5','claude-opus-5.5',9.9],['anthropic/claude-sonnet-4-6','claude-sonnet-4.6',10.6],['MiniMaxAI/minimax-m3.1-flash','minimax-m3.1-flash',11.0],['anthropic/claude-opus-4-7','claude-opus-4.7',12.0],['google/gemini-4-argon','gemini-4-argon',12.1],['anthropic/claude-opus-4-6','claude-opus-4.6',12.2],['openai/gpt-5.6-sol','gpt-5.6-sol',12.4],['qwen/qwen3.8-flash','qwen3.8-flash',13.3]]}})
