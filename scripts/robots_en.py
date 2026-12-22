#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""机器人评测的数据词条：中文 → 英文，写到 src/data/robots_en.json。
页面里的整句文案直接写在 src/views/robots/*.astro（中英并排），这里只放数据里的名称、版本、采购方、任务名和备注。
robots.json 里出现了这里没有的中文，build 时会列出来（英文页暂时显示中文原文）。"""
import json,re
from pathlib import Path
R=Path(__file__).resolve().parent.parent
P='''
夸父 KUAVO|KUAVO
灵犀 X2|Lingxi X2
远征 A2 / A3|A2 / A3
天工（TK2201 / 3.0）|Tiangong (TK2201 / 3.0)
精灵 G1|Genie G1
精灵 G2|Genie G2
Cobot Magic（ALOHA 双臂）|Cobot Magic (dual-arm ALOHA)
DOS-W1 双臂|DOS-W1 (dual-arm)
CR / Nova 系列|CR / Nova series
Go2-W（轮足）|Go2-W (wheel-legged)
绝影 X 系列|Jueying X series
山猫 M 系列（轮足）|Lynx M series (wheel-legged)
绝影 Lite 系列|Jueying Lite series
宇树科技|Unitree
乐聚|Leju Robotics
智元|AgiBot
优必选 / 北京人形|UBTECH / Beijing Humanoid
优必选|UBTECH
加速进化|Booster Robotics
松延动力|Noetix Robotics
傅利叶|Fourier
星海图|Galaxea
松灵|AgileX
原力灵机|Dexmal
LeRobot 开源|LeRobot (open source)
方舟无限|ARX
优傲|Universal Robots
睿尔曼|RealMan
越疆|Dobot
云深处|DEEP Robotics
官网 1.35 万美元起（标准版，不含税和运费）|From US$13,500 on the maker's site (standard version, before tax and shipping)
官网 4,900 美元起，R1 为 5,900 美元（不含税和运费）|From US$4,900 on the maker's site; the R1 itself is US$5,900 (before tax and shipping)
官网 2.99 万美元（不含税和运费），EDU 版询价|US$29,900 on the maker's site (before tax and shipping); EDU version on request
只卖给企业和机构，官网未标价|Sold to companies and institutions only; no list price
官网未标价|No list price
官网 1,999 美元|US$1,999 on the maker's site
自己买零件组装，从动臂约 122 美元，主从一对约 230 美元|Self-assembled from parts: about US$122 for the follower arm, about US$230 for a leader-follower pair
官网 1,600 / 2,800 / 4,500 美元三档（不含税和运费），EDU 版询价|US$1,600 / 2,800 / 4,500 for three versions on the maker's site (before tax and shipping); EDU version on request
2025 年平均每台 30.81 万元，2024 年 41.39 万元|¥308,100 per unit on average in 2025, ¥413,900 in 2024
2025 年平均每台 28.75 万元，2024 年 26.28 万元|¥287,500 per unit on average in 2025, ¥262,800 in 2024
2025 年平均每台 19.76 万元|¥197,600 per unit on average in 2025
2025 年平均每台 2.77 万元，2024 年 2.93 万元|¥27,700 per unit on average in 2025, ¥29,300 in 2024
2025 年 1–9 月销售 3,395 台，2024 年全年 257 台|3,395 sold in Jan–Sep 2025, 257 in all of 2024
2025 年销售 577 台，2024 年 32 台|577 sold in 2025, 32 in 2024
2025 年销售 681 台，2024 年 266 台|681 sold in 2025, 266 in 2024
2025 年销售 377 台|377 sold in 2025
2025 年销售 1,850 台，2024 年 630 台|1,850 sold in 2025, 630 in 2024
学校买的多是 EDU 教育版，官网不标价。|Schools mostly buy the EDU versions, which have no list price.
同一系列的采购公告从 29.7 万元到 80.6 万元都有，媒体还统计到一笔 164.8 万元。签约前要问清包含哪些软件、培训和配套。|Notices for this one series run from ¥297k to ¥806k, and one press tally lists a purchase at ¥1.65M. Before signing, ask which software, training and extras are included.
RoboChallenge 新题库和大模型测试用的双臂机器人。|The dual-arm robot used in RoboChallenge's newer task set and its large-model test.
已停产，由 FR3 接替。|Discontinued; replaced by the FR3.
已停产。|Discontinued.
基础版|Base
未写明版本|Version not stated
EDU 标准|EDU Standard
EDU 进阶|EDU Advanced
EDU-U1 基础|EDU-U1 Base
EDU 旗舰-S|EDU Flagship-S
EDU-U2 进阶|EDU-U2 Advanced
EDU 旗舰 B1|EDU Flagship B1
EDU 标准（警用项目）|EDU Standard (police project)
EDU 旗舰 C|EDU Flagship C
EDU 旗舰|EDU Flagship
EDU U8-ZL 旗舰 F|EDU U8-ZL Flagship F
仿生人形机器人系统|Bionic humanoid system
旗舰|Flagship
研创套件|R&D kit
EDU-U2 训练平台|EDU-U2 training platform
EDU 智能|EDU Smart
EDU 专业 F|EDU Pro F
EDU 专业 C|EDU Pro C
EDU 专业 C，含运动控制系统|EDU Pro C, with motion-control system
H1-2 高配 U1|H1-2 high-spec U1
Kuavo 4 Pro（媒体统计）|Kuavo 4 Pro (press tally)
青春版|Youth edition
旗舰版|Flagship edition
旗舰款|Flagship model
旗舰，含灵创平台|Flagship, with LinkCraft platform
A2 旗舰|A2 Flagship
A2 旗舰，含灵心平台|A2 Flagship, with LinkSoul platform
A2 旗舰，含数采平台|A2 Flagship, with data-collection platform
TK2201（含机械臂）|TK2201 (with arms)
TK2201 无界|TK2201 Wujie
天工 3.0，含灵巧手|Tiangong 3.0, with dexterous hands
教育版|Education
精灵 G2，含数采平台|Genie G2, with data-collection platform
旗舰 A|Flagship A
旗舰 E|Flagship E
R1 Lite 一体机|R1 Lite all-in-one
套装|Kit
标准版|Standard
视觉分拣套件|Vision sorting kit
UR5E（医疗科研项目）|UR5E (medical research project)
RM65-B，含五指灵巧手和电源|RM65-B, with five-finger hand and power supply
CR10（拟成交公告，没写品牌）|CR10 (preliminary award notice, brand not stated)
ent-U6（气体检测）|ent-U6 (gas detection)
EDU 激光智能|EDU LiDAR Smart
EDU 旗舰 U1|EDU Flagship U1
EDU-U2 电力巡检训练平台|EDU-U2 power-inspection training platform
智能版|Smart
定制版|Custom
旗舰 U1|Flagship U1
B2-SLAM 激光雷达版|B2-SLAM LiDAR version
B2 旗舰-S|B2 Flagship-S
B2 旗舰 U1|B2 Flagship U1
B2-W 定制|B2-W custom
B2 / B2-W 消防搜救开发平台|B2 / B2-W fire-rescue development platform
A2 标准|A2 Standard
A2-W 标准|A2-W Standard
A2W-DZ01（警用）|A2W-DZ01 (police)
Lite3 激光版|Lite3 LiDAR version
宁波大学|Ningbo University
四川省成都市石室中学|Chengdu Shishi High School
勐腊县教师进修学校|Mengla County Teacher Training School
丽江职业技术学院|Lijiang Vocational and Technical College
暨南大学|Jinan University
楚雄师范学院|Chuxiong Normal University
广州市技师学院|Guangzhou Technician College
鄂尔多斯生态环境职业学院|Ordos Vocational College of Eco-Environment
襄阳市科技馆|Xiangyang Science and Technology Museum
长治市职业高级中学|Changzhi Vocational High School
宜昌市科技高中|Yichang Science and Technology High School
广西壮族自治区文化和旅游厅|Guangxi Department of Culture and Tourism
五邑大学|Wuyi University
长春市机械工业学校|Changchun Machinery Industry School
阿拉善盟中等职业学校|Alxa League Secondary Vocational School
赤峰大学|Chifeng University
河南应用技术职业学院|Henan Vocational College of Applied Technology
上海大学|Shanghai University
台州市公安局|Taizhou Public Security Bureau
浙江科技大学|Zhejiang University of Science and Technology
中南民族大学|South-Central Minzu University
深圳理工大学|Shenzhen University of Advanced Technology
山西大学|Shanxi University
湖南第一师范学院|Hunan First Normal University
深圳河套学院|Shenzhen Loop Area Institute
东南大学|Southeast University
同济大学|Tongji University
长春理工大学|Changchun University of Science and Technology
上海体育大学|Shanghai University of Sport
青岛幼儿师范高等专科学校|Qingdao Preschool Education College
浙江大学|Zhejiang University
哈尔滨职业技术大学|Harbin Vocational and Technical University
浙江理工大学|Zhejiang Sci-Tech University
镇雄县科学技术协会|Zhenxiong County Association for Science and Technology
漳州高新职业技术学校|Zhangzhou High-tech Vocational School
南宁职业技术大学|Nanning Vocational and Technical University
广东科学技术职业学院|Guangdong Institute of Science and Technology
复旦大学|Fudan University
南京大学|Nanjing University
哈尔滨工业大学（深圳）|Harbin Institute of Technology, Shenzhen
北京邮电大学|Beijing University of Posts and Telecommunications
丽江师范学院|Lijiang Normal University
武汉软件工程职业学院|Wuhan Vocational College of Software and Engineering
柳州职业技术大学|Liuzhou Polytechnic University
浙江工商职业技术学院|Zhejiang Business Technology Institute
成都市技师学院|Chengdu Technician College
青岛健康科技职业学院|Qingdao Vocational College of Health Technology
成都职业技术学院|Chengdu Polytechnic
广州大学|Guangzhou University
台州职业技术学院|Taizhou Vocational and Technical College
连云港职业技术学院|Lianyungang Technical College
南京林业大学|Nanjing Forestry University
眉山职业技术学院|Meishan Vocational and Technical College
长治学院|Changzhi University
温州技师学院|Wenzhou Technician College
长春理工大学中山研究院|Zhongshan Institute, Changchun University of Science and Technology
华中科技大学|Huazhong University of Science and Technology
北京航空航天大学|Beihang University
深圳大学|Shenzhen University
哈尔滨工程大学|Harbin Engineering University
分拣归类|Sorting
收纳装盒|Putting away
摆放叠放|Placing, stacking
开关按压|Switches, buttons
用工具|Using tools
软的东西|Soft items
精细活|Fine work
开盒把薯条倒进盘子|Open a box and pour fries onto a plate
把三只碗叠起来|Stack three bowls
做一份素三明治|Make a vegetarian sandwich
收拾餐桌，废物和餐具分开|Clear a table, trash and dishes apart
把一双鞋放上鞋架|Put a pair of shoes on a rack
把笔放进笔袋|Put a pen in a pencil case
撕胶带贴到盒子上|Tear off tape and stick it on a box
拿扫码枪扫药盒|Scan a medicine box with a barcode gun
把纸杯叠好放上架|Stack paper cups on a shelf
拉开抽屉|Open a drawer
把杯子放到杯垫上|Put a cup on a coaster
把三枝花插进花瓶|Put three flowers in a vase
把抹布对折两次|Fold a dishcloth twice
拿水壶浇花|Water a potted plant
四件电子产品分类放好|Sort four electronic items
用扫帚把碎屑扫进簸箕|Sweep crumbs into a dustpan
把四个水果放进篮子|Put four fruits in a basket
把纸送进碎纸机|Feed paper into a shredder
把开罐器收进抽屉|Put a can opener in a drawer
从一堆积木里挑出绿色的|Pick the green blocks from a pile
抽纸巾把桌子擦干净|Pull a tissue and wipe the table
把三个盘子立上盘架|Stand three plates in a rack
把黄积木叠到橙积木上|Stack a yellow block on an orange one
把牙刷杯挂上杯架|Hang a toothbrush cup on its holder
按开关开灯|Press a switch to turn on a light
三本书归到对应书区|Sort three books by section
打开水龙头|Turn on a faucet
按顺序按三个按钮|Press three buttons in order
把网线插进主机|Plug a network cable into a PC
把桌上杂物收进盒子|Put desk clutter into a box
按高矮推倒两个水瓶|Knock over two bottles by height
把大积木放到盘子上|Put the large block on a plate
把穿蓝衣服的玩偶放进盒子|Put the doll in blue into a box
移动一根小棒让算式成立|Move one stick to fix an equation
一手扶纸一手写字|Write with one hand, hold the paper with the other
解开缠住的数据线|Untangle a data cable
2026 年 1 月：四台机器人，同样 100 个任务|January 2026: four robots, the same 100 tasks
LingBot 团队（表中 LingBot 模型的开发方）自己测的，每台每个任务 15 次|Tested by the LingBot team, who develop the LingBot model in this table; 15 tries per task on each robot
LingBot-VLA（带深度）|LingBot-VLA (with depth)
智元 G1（轮式）|AgiBot G1 (wheeled)
松灵 AgileX（轮式）|AgileX (wheeled)
星海图 R1 Pro（轮式）|Galaxea R1 Pro (wheeled)
乐聚 KUAVO 4 Pro（双足）|Leju KUAVO 4 Pro (two-legged)
2026 年 7 月：两台机器人，换了新一代模型|July 2026: two robots, newer models
LingBot 团队自己测的，没写每个任务测了几次|Tested by the LingBot team; the number of tries per task is not stated
松灵 Cobot Magic|AgileX Cobot Magic
星海图 R1 Pro|Galaxea R1 Pro
宇树科技上市申报文件|Unitree IPO filing
2025 前三季度|2025 Jan–Sep
约 2.5 万台|about 25,000
只公布了总量|total only
超 2.2 万台|over 22,000
智元约 9,700 台，宇树超 7,000 台|AgiBot about 9,700, Unitree over 7,000
约 1.91 万台|about 19,100
智元 8,400 台，宇树 5,900 台|AgiBot 8,400, Unitree 5,900
超 4.9 万台|over 49,000
约 3.5 万台|about 35,000
宇树占 37%，智元酷拓占 16.3%|Unitree 37%, AgiBot Kutuo 16.3%
媒体统计：2025 年春节后至 2026 年 6 月，302 个采购了人形机器人的公开招采项目|Press tally of 302 public tenders that bought humanoid robots, from after Chinese New Year 2025 to June 2026
18.38 亿元|¥1.838 billion
有 20 厘米高的台阶|20 cm steps
会淋雨、要冲洗|Rain or hosing down
冬天低于零下 20 度|Below −20°C in winter
没人遥控，自己走路线|Walks its route, no remote
没人换电池，自己回去充|Returns to charge by itself
有易燃易爆气体|Flammable gas
宇树 B2|Unitree B2
宇树 A2|Unitree A2
云深处 X30 Pro|DEEP Robotics X30 Pro
云深处 M20 Pro|DEEP Robotics M20 Pro
云深处 M20S|DEEP Robotics M20S
宇树 Go2|Unitree Go2
云深处 Lite3|DEEP Robotics Lite3
带 20 公斤能走 4 小时以上|Over 4 h with 20 kg
带 25 公斤能走 3 小时以上|Over 3 h with 25 kg
带 20 公斤约 2.5 小时|About 2.5 h with 20 kg
带 15 公斤约 2.5 小时|About 2.5 h with 15 kg
带 35 公斤 2.5–3.5 小时|2.5–3.5 h with 35 kg
约 1–2 小时，长续航版 2–4 小时|1–2 h; long-battery version 2–4 h
空载约 1.5–2 小时|About 1.5–2 h unloaded
官网没写有防爆认证|no explosion-proof rating listed
连续爬 20–25 厘米台阶|climbs 20–25 cm steps in a row
单级最高 30 厘米|single step up to 30 cm
最高 20 厘米，刚好够|up to 20 cm, just enough
最高 25 厘米|up to 25 cm
最高 30 厘米|up to 30 cm
最高约 16 厘米|up to about 16 cm
最高 15 厘米|up to 15 cm
标准版 IP56|IP56 (standard version)
最低到零下 20 度|down to −20°C
最低到零下 30 度|down to −30°C
最低到 0 度|down to 0°C
官网没单列|not listed separately
自动充电是选配|auto-charging is optional
参数表没写|not in the spec sheet
带自主导航|has autonomous navigation
带自主充电|has auto-charging
官网没写防护等级|no IP rating listed
官网没写工作温度|no operating temperature listed
建图后能指定路线|can follow a set route after mapping
防护等级一栏空着|IP rating left blank
不带自主导航|no autonomous navigation
不带自主充电|no auto-charging
具微科技 MOVENEW-P1-ExR|Juwei MOVENEW-P1-ExR
量子智能 Q-Quadruped Pro|Quantum Intelligence Q-Quadruped Pro
指针表|Dial
数字表|Digital
刻度、液位|Linear scale
组合表|Composite
豆包 Seed 2.0 Pro|Doubao Seed 2.0 Pro
灵犀 X2 青春版|Lingxi X2 Youth
宇树 G1|Unitree G1
宇树 Go2 机器狗|Unitree Go2 (dog)
擎天租平台价，含工程师人工和差旅，有平台补贴|Qingtianzu platform price, engineer and travel included, platform-subsidised
租赁平台上的常见报价，没写含不含人|typical quote on rental platforms, operator not mentioned
杭州一位租赁商的报价，操作员一天另加 300 元|quote from a Hangzhou rental firm; operator costs another ¥300 a day
2026 年 2 月|Feb 2026
2026 年 10 月|Oct 2026
清华大学 AIR（2toINF）|Tsinghua University AIR (2toINF)
蚂蚁灵波（Robbyant）|Robbyant (Ant Group)
'''
E={}
for l in P.strip().splitlines():
    z,e=l.split('|',1); e=e.replace("'",'’'); assert z not in E,('重复',z); E[z]=e
# 模型机构名等沿用全站英文词典
G=json.load(open(R/'src/i18n/data_en.json',encoding='utf-8')); D=json.load(open(R/'src/data/robots.json',encoding='utf-8')); C=re.compile('[一-鿿]'); miss=set()
def w(x,k=''):
    if isinstance(x,dict): [w(v,a) for a,v in x.items()]
    elif isinstance(x,list): [w(v,k) for v in x]
    elif isinstance(x,str) and C.search(x) and x not in E:
        if G.get(x): E[x]=G[x]
        else: miss.add(x)
w(D); json.dump(E,open(R/'src/data/robots_en.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('英文词条',len(E),'| 还没有英文的',len(miss),*sorted(miss)[:30],sep='\n  ' if miss else ' ')
