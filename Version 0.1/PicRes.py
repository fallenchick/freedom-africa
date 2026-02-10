import pygame
pygame.init()
load=pygame.image.load
CARD_W,CARD_H=150,210

map_image=load("Pics/map.png")
background_image=load("Pics/background.png")
A_sp_image=load("Pics/A_sp.png")
A_sp_c_image=load("Pics/A_sp_c.png")
L_sp_image=load("Pics/L_sp.png")
L_sp_c_image=load("Pics/L_sp_c.png")
Dem1_image=load("Pics/Dem1.png")
Dem2_image=load("Pics/Dem2.png")
Dice1_image=pygame.transform.scale(load("Pics/dice_1.png"),(50,50))
Dice2_image=pygame.transform.scale(load("Pics/dice_2.png"),(50,50))
Dice3_image=pygame.transform.scale(load("Pics/dice_3.png"),(50,50))
Dice4_image=pygame.transform.scale(load("Pics/dice_4.png"),(50,50))
Dice5_image=pygame.transform.scale(load("Pics/dice_5.png"),(50,50))
Dice6_image=pygame.transform.scale(load("Pics/dice_6.png"),(50,50))

Nasser_image = load("Pics/强人/1纳赛尔.png")
Sadat_image = load("Pics/强人/2萨达特.png")
Mubarak_image = load("Pics/强人/3穆巴拉克.png")
Bouteflika_image = load("Pics/强人/4布特弗利卡.png")
Boumediene_image = load("Pics/强人/5布迈丁.png")
Bourguiba_image = load("Pics/强人/6布尔吉巴.png")
BenAli_image = load("Pics/强人/7本阿里.png")
Hassan_image = load("Pics/强人/8哈桑二世.png")
Gaddafi_image = load("Pics/强人/9卡扎菲.png")
Taya_image = load("Pics/强人/10塔亚.png")
Daddah_image = load("Pics/强人/11达达赫.png")
Senghor_image = load("Pics/强人/12桑戈尔.png")
Stevens_image = load("Pics/强人/13史蒂文斯.png")
Gowon_image = load("Pics/强人/14戈翁.png")
Kountche_image = load("Pics/强人/15孔切.png")
Diori_image = load("Pics/强人/16迪奥里.png")
Traore_image = load("Pics/强人/17特拉奥雷.png")
Doe_image = load("Pics/强人/18道伊.png")
Boigny_image = load("Pics/强人/19博瓦尼.png")
Rawlings_image = load("Pics/强人/20罗林斯.png")
Vieira_image = load("Pics/强人/21维埃拉.png")
Toure_image = load("Pics/强人/22杜尔.png")
Conte_image = load("Pics/强人/23孔戴.png")
Jammeh_image = load("Pics/强人/24贾梅.png")
Jawara_image = load("Pics/强人/25贾瓦拉.png")
Eyadema_image = load("Pics/强人/26埃亚德马.png")
Gnassingbe_image = load("Pics/强人/27纳辛贝.png")
Compaore_image = load("Pics/强人/28孔波雷.png")
Kerekou_image = load("Pics/强人/29克雷库.png")
Nkrumah_image = load("Pics/强人/30恩克鲁玛.png")
Bokassa_image = load("Pics/强人/31博卡萨.png")
Kolingba_image = load("Pics/强人/32科林巴.png")
Deby_image = load("Pics/强人/33代比.png")
Habre_image = load("Pics/强人/34哈布雷.png")
Biya_image = load("Pics/强人/35比亚.png")
Ahidjo_image = load("Pics/强人/36阿希乔.png")
BongoO_image = load("Pics/强人/37大邦戈.png")
BongoA_image = load("Pics/强人/38小邦戈.png")
Mobutu_image = load("Pics/强人/39蒙博托.png")
Kabila_image = load("Pics/强人/40卡比拉.png")
Nguesso_image = load("Pics/强人/41恩格索.png")
Mbasogo_image = load("Pics/强人/42姆巴索戈.png")
Nguema_image = load("Pics/强人/43恩圭马.png")
Kaunda_image = load("Pics/强人/44卡翁达.png")
Museveni_image = load("Pics/强人/45穆塞韦尼.png")
Amin_image = load("Pics/强人/46阿明.png")
Nyerere_image = load("Pics/强人/47尼雷尔.png")
Barre_image = load("Pics/强人/48巴雷.png")
Bashir_image = load("Pics/强人/49巴希尔.png")
Nimeiry_image = load("Pics/强人/50尼迈里.png")
Kagame_image = load("Pics/强人/51卡加梅.png")
Habyarimana_image = load("Pics/强人/52哈比亚利马纳.png")
Moi_image = load("Pics/强人/53莫伊.png")
Kenyatta_image = load("Pics/强人/54肯雅塔.png")
Guelleh_image = load("Pics/强人/55盖莱.png")
Afwerki_image = load("Pics/强人/56阿费沃尔基.png")
Nkurunziza_image = load("Pics/强人/57恩库伦齐扎.png")
Selassie_image = load("Pics/强人/58塞拉西一世.png")
Mariam_image = load("Pics/强人/59马里亚姆.png")
Zenawi_image = load("Pics/强人/60泽纳维.png")
Banda_image = load("Pics/强人/61班达.png")
Mugabe_image = load("Pics/强人/62穆加贝.png")
Smith_image = load("Pics/强人/63史密斯.png")
dosSantos_image = load("Pics/强人/64多斯桑托斯.png")
strongman_image_dict = {
    "Nasser": Nasser_image,
    "Sadat": Sadat_image,
    "Mubarak": Mubarak_image,
    "Bouteflika": Bouteflika_image,
    "Boumediene": Boumediene_image,
    "Bourguiba": Bourguiba_image,
    "BenAli": BenAli_image,
    "Hassan": Hassan_image,
    "Gaddafi": Gaddafi_image,
    "Taya": Taya_image,
    "Daddah": Daddah_image,
    "Senghor": Senghor_image,
    "Stevens": Stevens_image,
    "Gowon": Gowon_image,
    "Kountche": Kountche_image,
    "Diori": Diori_image,
    "Traore": Traore_image,
    "Doe": Doe_image,
    "Boigny": Boigny_image,
    "Rawlings": Rawlings_image,
    "Vieira": Vieira_image,
    "Toure": Toure_image,
    "Conte": Conte_image,
    "Jammeh": Jammeh_image,
    "Jawara": Jawara_image,
    "Eyadema": Eyadema_image,
    "Gnassingbe": Gnassingbe_image,
    "Compaore": Compaore_image,
    "Kerekou": Kerekou_image,
    "Nkrumah": Nkrumah_image,
    "Bokassa": Bokassa_image,
    "Kolingba": Kolingba_image,
    "Deby": Deby_image,
    "Habre": Habre_image,
    "Biya": Biya_image,
    "Ahidjo": Ahidjo_image,
    "BongoO": BongoO_image,
    "BongoA": BongoA_image,
    "Mobutu": Mobutu_image,
    "Kabila": Kabila_image,
    "Nguesso": Nguesso_image,
    "Mbasogo": Mbasogo_image,
    "Nguema": Nguema_image,
    "Kaunda": Kaunda_image,
    "Museveni": Museveni_image,
    "Amin": Amin_image,
    "Nyerere": Nyerere_image,
    "Barre": Barre_image,
    "Bashir": Bashir_image,
    "Nimeiry": Nimeiry_image,
    "Kagame": Kagame_image,
    "Habyarimana": Habyarimana_image,
    "Moi": Moi_image,
    "Kenyatta": Kenyatta_image,
    "Guelleh": Guelleh_image,
    "Afwerki": Afwerki_image,
    "Nkurunziza": Nkurunziza_image,
    "Selassie": Selassie_image,
    "Mariam": Mariam_image,
    "Zenawi": Zenawi_image,
    "Banda": Banda_image,
    "Mugabe": Mugabe_image,
    "Smith": Smith_image,
    "dosSantos": dosSantos_image
}
C1_image = load("Pics/卡牌/1.北非诸王国独立.png")
C2_image = load("Pics/卡牌/2.种族隔离制度.png")
C3_image = load("Pics/卡牌/3.茅茅起义.png")
C4_image = load("Pics/卡牌/4.阿尔及利亚战争.png")
C5_image = load("Pics/卡牌/5.全非人民大会.png")
C6_image = load("Pics/卡牌/6.泛非主义.png")
C7_image = load("Pics/卡牌/7.非洲必须统一.png")
C8_image = load("Pics/卡牌/8.加纳独立.png")
C9_image = load("Pics/卡牌/9.变革之风.png")
C10_image = load("Pics/卡牌/10.几内亚的选择.png")
C11_image = load("Pics/卡牌/11.刚果危机.png")
C12_image = load("Pics/卡牌/12.联合国大会第1514号决议.png")
C13_image = load("Pics/卡牌/13.联合国DC-6号班机空难.png")
C14_image = load("Pics/卡牌/14.自由军官运动.png")
C15_image = load("Pics/卡牌/15.非洲统一组织成立.png")
C16_image = load("Pics/卡牌/16.卢蒙巴之死.png")
C17_image = load("Pics/卡牌/17.非洲年.png")
C18_image = load("Pics/卡牌/18.不结盟运动.png")
C19_image = load("Pics/卡牌/19.苏伊士危机.png")
C20_image = load("Pics/卡牌/20.史密斯的罗德西亚.png")
C21_image = load("Pics/卡牌/21.大人物综合征.png")
C22_image = load("Pics/卡牌/22.冷战.png")
C23_image = load("Pics/卡牌/23.沙佩维尔屠杀.png")
C24_image = load("Pics/卡牌/24.拉斯塔法里运动.png")
C25_image = load("Pics/卡牌/25.葡萄牙殖民地战争.png")
C26_image = load("Pics/卡牌/26.康乃馨革命.png")
C27_image = load("Pics/卡牌/27.比亚法拉战争.png")
C28_image = load("Pics/卡牌/28.非洲的人民共和国.png")
C29_image = load("Pics/卡牌/29.乌贾马.png")
C30_image = load("Pics/卡牌/30.赞比亚人道主义.png")
C31_image = load("Pics/卡牌/31.坦赞铁路.png")
C32_image = load("Pics/卡牌/32.绿色革命.png")
C33_image = load("Pics/卡牌/33.南非边境战争.png")
C34_image = load("Pics/卡牌/34.非洲社会主义.png")
C35_image = load("Pics/卡牌/35.变色龙克雷库.png")
C36_image = load("Pics/卡牌/36.诗人桑戈尔.png")
C37_image = load("Pics/卡牌/37.中非帝国.png")
C38_image = load("Pics/卡牌/38.最后的苏格兰王.png")
C39_image = load("Pics/卡牌/39.德尔格.png")
C40_image = load("Pics/卡牌/40.老人博瓦尼.png")
C41_image = load("Pics/卡牌/41.疯子恩圭马.png")
C42_image = load("Pics/卡牌/42.军政府.png")
C43_image = load("Pics/卡牌/43.领袖至上.png")
C44_image = load("Pics/卡牌/44.大国援助.png")
C45_image = load("Pics/卡牌/45.万王之王.png")
C46_image = load("Pics/卡牌/46.新殖民主义.png")
C47_image = load("Pics/卡牌/47.地区主义.png")
C48_image = load("Pics/卡牌/48.安哥拉内战.png")
C49_image = load("Pics/卡牌/49.游击战争.png")
C50_image = load("Pics/卡牌/50.东欧剧变.png")
C51_image = load("Pics/卡牌/51.苏联解体.png")
C52_image = load("Pics/卡牌/52.卡盖拉战争.png")
C53_image = load("Pics/卡牌/53.人民救赎委员会.png")
C54_image = load("Pics/卡牌/54.独裁者末日.png")
C55_image = load("Pics/卡牌/55.政治刺杀.png")
C56_image = load("Pics/卡牌/56.所有人类的结局.png")
C57_image = load("Pics/卡牌/57.科菲安南.png")
C58_image = load("Pics/卡牌/58.血钻.png")
C59_image = load("Pics/卡牌/59.内战.png")
C60_image = load("Pics/卡牌/60.阿尔及利亚内战.png")
C61_image = load("Pics/卡牌/61.恐怖主义.png")
C62_image = load("Pics/卡牌/62.自由日.png")
C63_image = load("Pics/卡牌/63.真相与和解委员会.png")
C64_image = load("Pics/卡牌/64.坚定不移.png")
C65_image = load("Pics/卡牌/65.天下一家.png")
C66_image = load("Pics/卡牌/66.桑戈尔的遗产.png")
C67_image = load("Pics/卡牌/67.第三波民主化.png")
C68_image = load("Pics/卡牌/68.加纳第四共和国.png")
C69_image = load("Pics/卡牌/69.贝宁的新生.png")
C70_image = load("Pics/卡牌/70.科特迪瓦奇迹.png")
C71_image = load("Pics/卡牌/71.津巴布韦的胜利.png")
C72_image = load("Pics/卡牌/72.卢旺达种族大屠杀.png")
C73_image = load("Pics/卡牌/73.非洲的世界大战.png")
C74_image = load("Pics/卡牌/74.正直的人.png")
C75_image = load("Pics/卡牌/75.黑鹰坠落.png")
C76_image = load("Pics/卡牌/76.美利坚合众国.png")
C77_image = load("Pics/卡牌/77.尼日利亚恢复选举.png")
C78_image = load("Pics/卡牌/78.非洲的民主典范.png")
C79_image = load("Pics/卡牌/79.摩洛哥的铅年.png")
C80_image = load("Pics/卡牌/80.部族主义.png")
C81_image = load("Pics/卡牌/81.欧加登战争.png")
C82_image = load("Pics/卡牌/82.锡德拉湾事件.png")
C83_image = load("Pics/卡牌/83.雇佣军.png")
C84_image = load("Pics/卡牌/84.丰田战争.png")
C85_image = load("Pics/卡牌/85.南非民主大会.png")
C86_image = load("Pics/卡牌/86.阿拉伯之春.png")
C87_image = load("Pics/卡牌/87.混合政体.png")
C88_image = load("Pics/卡牌/88.安巴佐尼亚战争.png")
C89_image = load("Pics/卡牌/89.选举舞弊.png")
C90_image = load("Pics/卡牌/90.家族政治.png")
C91_image = load("Pics/卡牌/91.重返政坛.png")
C92_image = load("Pics/卡牌/92.非洲联盟.png")
C93_image = load("Pics/卡牌/93.女总统瑟利夫.png")
C94_image = load("Pics/卡牌/94.南非世界杯.png")
C95_image = load("Pics/卡牌/95.政变带.png")
C96_image = load("Pics/卡牌/96.萨赫勒国家联盟.png")
C97_image = load("Pics/卡牌/97.中国与非洲特殊关系.png")
C98_image = load("Pics/卡牌/98.腐化.png")
C99_image = load("Pics/卡牌/99.曼德拉效应.png")
C100_image = load("Pics/卡牌/100.巴拉克奥巴马.png")
C101_image = load("Pics/卡牌/101.非洲大陆自由贸易区.png")
C102_image = load("Pics/卡牌/102.反恐战争.png")
C103_image = load("Pics/卡牌/103.姆巴索戈现象.png")
C104_image = load("Pics/卡牌/104.苏丹内战.png")
C105_image = load("Pics/卡牌/105.全球化浪潮.png")
C106_image = load("Pics/卡牌/106.非洲债务危机.png")
C107_image = load("Pics/卡牌/107.法军撤离非洲.png")
C108_image = load("Pics/卡牌/108.阿拉伯之冬.png")
C109_image = load("Pics/卡牌/109.非洲崛起.png")
C110_image = load("Pics/卡牌/110.终身掌权者.png")

card_image_dict = {
    1: C1_image,
    2: C2_image,
    3: C3_image,
    4: C4_image,
    5: C5_image,
    6: C6_image,
    7: C7_image,
    8: C8_image,
    9: C9_image,
    10: C10_image,
    11: C11_image,
    12: C12_image,
    13: C13_image,
    14: C14_image,
    15: C15_image,
    16: C16_image,
    17: C17_image,
    18: C18_image,
    19: C19_image,
    20: C20_image,
    21: C21_image,
    22: C22_image,
    23: C23_image,
    24: C24_image,
    25: C25_image,
    26: C26_image,
    27: C27_image,
    28: C28_image,
    29: C29_image,
    30: C30_image,
    31: C31_image,
    32: C32_image,
    33: C33_image,
    34: C34_image,
    35: C35_image,
    36: C36_image,
    37: C37_image,
    38: C38_image,
    39: C39_image,
    40: C40_image,
    41: C41_image,
    42: C42_image,
    43: C43_image,
    44: C44_image,
    45: C45_image,
    46: C46_image,
    47: C47_image,
    48: C48_image,
    49: C49_image,
    50: C50_image,
    51: C51_image,
    52: C52_image,
    53: C53_image,
    54: C54_image,
    55: C55_image,
    56: C56_image,
    57: C57_image,
    58: C58_image,
    59: C59_image,
    60: C60_image,
    61: C61_image,
    62: C62_image,
    63: C63_image,
    64: C64_image,
    65: C65_image,
    66: C66_image,
    67: C67_image,
    68: C68_image,
    69: C69_image,
    70: C70_image,
    71: C71_image,
    72: C72_image,
    73: C73_image,
    74: C74_image,
    75: C75_image,
    76: C76_image,
    77: C77_image,
    78: C78_image,
    79: C79_image,
    80: C80_image,
    81: C81_image,
    82: C82_image,
    83: C83_image,
    84: C84_image,
    85: C85_image,
    86: C86_image,
    87: C87_image,
    88: C88_image,
    89: C89_image,
    90: C90_image,
    91: C91_image,
    92: C92_image,
    93: C93_image,
    94: C94_image,
    95: C95_image,
    96: C96_image,
    97: C97_image,
    98: C98_image,
    99: C99_image,
    100: C100_image,
    101: C101_image,
    102: C102_image,
    103: C103_image,
    104: C104_image,
    105: C105_image,
    106: C106_image,
    107: C107_image,
    108: C108_image,
    109: C109_image,
    110: C110_image
}
card_small_image_dict={}
for i in range(1,111):
    card_small_image_dict[i]=pygame.transform.smoothscale(card_image_dict[i],(CARD_W,CARD_H))
