import Countries
import random

class Card(object):
    def __init__(self, cardID, name, faction, op, remove):
        self.cardID = cardID
        self.name = name
        self.op = op
        self.faction = faction  # "A" or "L" or "N"(neutral)
        self.remove = remove
        self.can_event = 1  # 1 normal 0 cannot

    def event(self, game):
        if self.cardID in event_dict:
            event_dict[self.cardID](game)


# ==================== 辅助函数 ====================

def get_colony_countries(colony):
    """获取指定殖民地的国家列表"""
    return [c for c in Countries.countryList if c.colony == colony]

def get_region_countries(region):
    """获取指定区域的国家列表 N=北部 W=西部 C=中部 E=东部 S=南部"""
    return [c for c in Countries.countryList if c.region == region]

def card_in_discard(game, cardID):
    """检查卡牌是否在弃牌堆"""
    return cardID in game.discard_deck

def card_in_remove(game, cardID):
    """检查卡牌是否在移除牌堆"""
    return cardID in game.remove_deck

def card_evented(game, cardID):
    """检查卡牌是否已事件过（在弃牌堆或移除牌堆）"""
    return cardID in game.discard_deck or cardID in game.remove_deck

def strongman_exists(country, name=None):
    """检查国家是否有强人，可选检查特定强人"""
    if country.strongman is None:
        return False
    if name is None:
        return True
    return country.strongman.name == name

def place_strongman(country, name, strength):
    """在国家放置强人"""
    country.strongman = Countries.Strongman(name, strength)

def remove_strongman(country):
    """移除国家的强人"""
    country.strongman = None

def update_controller(country):
    """根据SP更新国家控制权"""
    if country.A_sp > country.L_sp + country.democracy:
        country.controller = "A"
    elif country.L_sp + country.democracy > country.A_sp:
        country.controller = "L"
    else:
        country.controller = None

def get_controlled_countries(player):
    """获取玩家控制的国家列表"""
    return [c for c in Countries.countryList if c.controller == player]

def get_strongman_countries():
    """获取有强人的国家列表"""
    return [c for c in Countries.countryList if c.strongman is not None]

def get_battleground_countries():
    """获取重要国家列表"""
    return [c for c in Countries.countryList if c.is_battleground == 1]


# ==================== 早期卡牌 (1-41) ====================

# 1. 北非诸王国独立
def event1(game):
    """摩洛哥、突尼斯和利比亚共+3威权SP，摩洛哥放置哈桑二世(3SP)"""
    place_strongman(Countries.Morocco, "Hassan", 3)
    game.add_sp("A", 3, candidate_countries=[Countries.Morocco, Countries.Algeria, Countries.Tunisia])

# 2. 种族隔离制度
def event2(game):
    """南非+2威权SP，1个英国殖民地国家+1威权SP。永久效果"""
    Countries.S_Africa.A_sp += 2
    game.long_modifiers.append(2)
    card_dict[23].can_event = 1  # 允许沙佩维尔屠杀
    game.add_sp("A", 1, candidate_countries=get_colony_countries("GB"))

# 3. 茅茅起义
def event3(game):
    """肯尼亚放置肯雅塔(2SP)。1个英国殖民地国家+1自由SP，本回合自由在英国殖民地选举掷骰+1"""
    place_strongman(Countries.Kenya, "Kenyatta", 2)
    game.short_modifiers.append(3)  # 选举+1修正
    game.add_sp("L", 1, candidate_countries=get_colony_countries("GB"))

# 4. 阿尔及利亚战争
def event4(game):
    """阿尔及利亚+2威权SP。法国殖民地国家共+5自由SP，每国最多2点"""
    Countries.Algeria.A_sp += 2
    # 若北非诸王国独立在弃牌堆，威权将该牌放入手牌
    if card_in_discard(game, 1):
        game.discard_deck.remove(1)
        from backend import Player_A
        Player_A.cardIDs.append(1)
    card_dict[60].can_event = 1  # 允许阿尔及利亚内战
    game.add_sp("L", 5, op_bound=2, candidate_countries=get_colony_countries("FR"))

# 5. 全非人民大会
def event5(game):
    """3个区域各+1自由SP。若"非洲必须统一"或"加纳独立"已事件，若目标国有自由SP，该国额外+1自由SP"""
    bonus = card_evented(game, 7) or card_evented(game, 8)
    regions = ["N", "W", "C", "E", "S"]
    for region in regions[:3]:  # 选择3个区域
        countries = get_region_countries(region)
        for c in countries:
            c.L_sp += 1
            if bonus and c.L_sp > 1:
                c.L_sp += 1
            break  # 每个区域1个

# 6. 泛非主义
def event6(game):
    """弃掉手牌中的1张自由牌，其事件不会触发。若已弃牌，使用本牌的OP进行非思潮对抗的行动"""
    # 复杂交互，简化处理：+2威权SP
    if card_evented(game, 7):  # 若"非洲必须统一"已事件
        game.add_sp("A", 3, op_bound=1)
    else:
        game.add_sp("A", 2, op_bound=1)

# 7. 非洲必须统一
def event7(game):
    """若恩克鲁玛(加纳)存在，非洲+5威权SP，每国最多2点。本牌事件后，移除恩克鲁玛"""
    if strongman_exists(Countries.Ghana, "Nkrumah"):
        game.add_sp("A", 5, op_bound=2)
        remove_strongman(Countries.Ghana)
    else:
        # 3个国家各+1威权SP
        game.add_sp("A", 3, op_bound=1)

# 8. 加纳独立
def event8(game):
    """加纳放置恩克鲁玛(1SP)。本回合若威权将威权牌作为行动打出，该牌OP+1"""
    place_strongman(Countries.Ghana, "Nkrumah", 1)
    game.short_modifiers.append(8)

# 9. 变革之风
def event9(game):
    """英国殖民地国家共+6自由SP。若威权控制南非，南非-1威权SP"""
    if Countries.S_Africa.controller == "A":
        Countries.S_Africa.A_sp = max(0, Countries.S_Africa.A_sp - 1)
    game.add_sp("L", 6, candidate_countries=get_colony_countries("GB"))

# 10. 几内亚的选择
def event10(game):
    """几内亚放置杜尔(2SP)。在等同于该牌OP值的法国殖民地国家各+1自由SP，然后抽1张牌"""
    place_strongman(Countries.Guinea, "Toure", 2)
    game.add_sp("L", 3, op_bound=1, candidate_countries=get_colony_countries("FR"))

# 11. 刚果危机
def event11(game):
    """使用本牌OP在刚果（金）政变，若成功在刚果（金）放置蒙博托(3SP)"""
    # 简化：直接放置蒙博托和+2威权SP
    place_strongman(Countries.Congo_Dem_Rep, "Mobutu", 3)
    Countries.Congo_Dem_Rep.A_sp += 2
    Countries.Congo_Dem_Rep.controller = "A"

# 12. 联合国大会第1514号决议
def event12(game):
    """选择1个区域，该区域非威权控制的国家共-2威权SP。本回合自由在该区域的选举掷骰+2"""
    game.short_modifiers.append(12)
    # 简化：西部非洲-2威权SP
    for c in get_region_countries("W"):
        if c.controller != "A" and c.A_sp > 0:
            c.A_sp = max(0, c.A_sp - 1)

# 13. 联合国DC-6号班机空难
def event13(game):
    """在3个西班牙、比利时或意大利殖民地国家各+1威权SP"""
    candidates = get_colony_countries("ES") + get_colony_countries("BE") + get_colony_countries("IT")
    game.add_sp("A", 3, op_bound=1, candidate_countries=candidates)

# 14. 自由军官运动
def event14(game):
    """埃及放置纳赛尔(3SP)。下一个行动轮自由打出的牌OP+2"""
    place_strongman(Countries.Egypt, "Nasser", 3)
    game.short_modifiers.append(14)

# 15. 非洲统一组织成立
def event15(game):
    """每1个区域若存在威权控制的国家，本牌+1OP，然后使用本牌的OP进行除了政变和思潮对抗以外的行动"""
    op = 1
    for region in ["N", "W", "C", "E", "S"]:
        for c in get_region_countries(region):
            if c.controller == "A":
                op += 1
                break
    game.add_sp("A", op)

# 16. 卢蒙巴之死
def event16(game):
    """刚果（金）+1自由SP。自由本回合获得第八行动轮"""
    Countries.Congo_Dem_Rep.L_sp += 1
    from backend import Player_L
    Player_L.end_AR = 8

# 17. 非洲年
def event17(game):
    """每1个区域若存在已控制的国家，掷1个D6骰子，若掷骰总点数小于17，使用4OP进行非思潮对抗的行动"""
    total = 0
    for region in ["N", "W", "C", "E", "S"]:
        for c in get_region_countries(region):
            if c.controller is not None:
                total += random.randint(1, 6)
                break
    if total < 17:
        game.add_sp("L", 4)
    else:
        game.short_modifiers.append(17)  # 思潮数值+1

# 18. 不结盟运动
def event18(game):
    """威权必须随机弃1张OP最高的牌"""
    from backend import Player_A
    if Player_A.cardIDs:
        max_op = max(card_dict[cid].op for cid in Player_A.cardIDs)
        high_op_cards = [cid for cid in Player_A.cardIDs if card_dict[cid].op == max_op]
        discard_card = random.choice(high_op_cards)
        Player_A.cardIDs.remove(discard_card)
        game.discard_deck.append(discard_card)
        # 若该牌为自由牌，该牌事件发生
        if card_dict[discard_card].faction == "L":
            card_dict[discard_card].event(game)

# 19. 苏伊士危机
def event19(game):
    """本回合威权的思潮数值-1。若纳赛尔(埃及)存在，本回合自由将1张牌的所有OP花费在同1个区域时+1OP"""
    game.short_modifiers.append(19)
    if strongman_exists(Countries.Egypt, "Nasser"):
        game.short_modifiers.append("19_nasser")

# 20. 史密斯的罗德西亚
def event20(game):
    """津巴布韦放置史密斯(2SP)。本局游戏若史密斯存在，削弱「游击战争」"""
    place_strongman(Countries.Zimbabwe, "Smith", 2)
    game.long_modifiers.append(20)

# 21. 大人物综合征
def event21(game):
    """在2个有威权SP且没有强人的国家各放置1个强人"""
    candidates = [c for c in Countries.countryList if c.A_sp > 0 and c.strongman is None]
    for c in candidates[:2]:
        place_strongman(c, f"Strongman_{c.name}", 1)

# 22. 冷战
def event22(game):
    """选择1个有威权SP的国家，该国+等同于该国政治复杂度的威权SP，威权控制该国"""
    # 简化：选择一个有威权SP的国家
    game.short_modifiers.append(22)
    for c in Countries.countryList:
        if c.A_sp > 0:
            c.A_sp += c.elect_stab
            c.controller = "A"
            break

# 23. 沙佩维尔屠杀
def event23(game):
    """「种族隔离制度」后可事件。移除南非所有自由SP"""
    if 2 not in game.long_modifiers:
        return
    Countries.S_Africa.L_sp = 0
    from backend import Player_A
    Player_A.end_AR = 8  # 威权必须进行第八行动轮

# 24. 拉斯塔法里运动
def event24(game):
    """若塞拉西一世(埃塞俄比亚)存在，3个国家各+1威权SP"""
    if strongman_exists(Countries.Ethiopia, "Selassie"):
        game.add_sp("A", 3, op_bound=1)
    else:
        Countries.Ethiopia.A_sp += 1

# 25. 葡萄牙殖民地战争
def event25(game):
    """葡萄牙殖民地国家+3自由SP，每国最多2点。允许「康乃馨革命」"""
    card_dict[26].can_event = 1
    game.add_sp("L", 3, op_bound=2, candidate_countries=get_colony_countries("PT"))

# 26. 康乃馨革命
def event26(game):
    """「葡萄牙殖民地战争」后可事件。安哥拉和莫桑比克共+3威权SP"""
    if not card_evented(game, 25):
        return
    Countries.Angola.A_sp += 2
    Countries.Mozambique.A_sp += 1
    if card_evented(game, 28):  # 若非洲的人民共和国已事件
        Countries.Angola.controller = "A"
        Countries.Mozambique.controller = "A"

# 27. 比亚法拉战争
def event27(game):
    """如果威权控制尼日利亚，尼日利亚-2威权SP"""
    if Countries.Nigeria.controller == "A":
        Countries.Nigeria.A_sp = max(0, Countries.Nigeria.A_sp - 2)
    else:
        game.short_modifiers.append(27)  # 威权必须控制尼日利亚

# 28. 非洲的人民共和国
def event28(game):
    """刚果（布）+2威权SP。若「冷战」在弃牌堆，威权控制2个有威权SP且未被控制的国家"""
    Countries.Congo.A_sp += 2
    if card_in_discard(game, 22):
        count = 0
        for c in Countries.countryList:
            if c.A_sp > 0 and c.controller is None and count < 2:
                c.controller = "A"
                count += 1

# 29. 乌贾马
def event29(game):
    """坦桑尼亚放置尼雷尔(1SP)。本回合若尼雷尔存在，自由每次在东部非洲放置1自由SP只需花费1OP"""
    place_strongman(Countries.Tanzania, "Nyerere", 1)
    game.short_modifiers.append(29)
    card_dict[31].can_event = 1  # 允许坦赞铁路

# 30. 赞比亚人道主义
def event30(game):
    """赞比亚放置卡翁达(1SP)。下一行动轮自由可将牌作为行动和事件打出"""
    place_strongman(Countries.Zambia, "Kaunda", 1)
    game.short_modifiers.append(30)
    card_dict[31].can_event = 1  # 允许坦赞铁路

# 31. 坦赞铁路
def event31(game):
    """「乌贾马」或「赞比亚人道主义」后可事件。坦桑尼亚和赞比亚各+1自由SP。弃掉1张威权牌并抽1张牌"""
    if not (card_evented(game, 29) or card_evented(game, 30)):
        return
    Countries.Tanzania.L_sp += 1
    Countries.Zambia.L_sp += 1

# 32. 绿色革命
def event32(game):
    """利比亚放置卡扎菲(3SP)。若「自由军官运动」已事件，使用本牌的OP进行非思潮对抗的行动"""
    place_strongman(Countries.Libya, "Gaddafi", 3)
    if card_evented(game, 14):
        game.add_sp("A", 3)

# 33. 南非边境战争
def event33(game):
    """纳米比亚+2威权SP，纳米比亚的邻国或南非的邻国共+3威权SP，每国最多2点"""
    Countries.Namibia.A_sp += 2
    neighbors = [Countries.country_dict.get(n) for n in Countries.Namibia.adjacents + Countries.S_Africa.adjacents]
    neighbors = [c for c in neighbors if c is not None]
    game.add_sp("A", 3, op_bound=2, candidate_countries=neighbors)

# 34. 非洲社会主义
def event34(game):
    """选择2个有强人的国家共-3威权SP。若「乌贾马」已事件，自由本回合的思潮数值+1"""
    strongman_countries = get_strongman_countries()
    for c in strongman_countries[:2]:
        c.A_sp = max(0, c.A_sp - 2)
    if card_evented(game, 29):
        game.short_modifiers.append(34)

# 35. 变色龙克雷库
def event35(game):
    """贝宁放置克雷库(1SP)。本回合能将1张自由牌打出，并且不触发其事件"""
    place_strongman(Countries.Benin, "Kerekou", 1)
    game.short_modifiers.append(35)

# 36. 诗人桑戈尔
def event36(game):
    """塞内加尔放置桑戈尔(1SP)。若「非洲社会主义」在弃牌堆，西部非洲共+3威权SP，每国最多2点"""
    place_strongman(Countries.Senegal, "Senghor", 1)
    if card_in_discard(game, 34):
        game.add_sp("A", 3, op_bound=2, candidate_countries=get_region_countries("W"))

# 37. 中非帝国
def event37(game):
    """中非放置博卡萨(1SP)。威权本回合的思潮数值+2"""
    place_strongman(Countries.Cen_Africa, "Bokassa", 1)
    game.short_modifiers.append(37)
    game.short_modifiers.append(37)  # +2

# 38. 最后的苏格兰王
def event38(game):
    """乌干达放置阿明(2SP)。使用威权的1张思潮牌的OP进行非思潮对抗的行动"""
    place_strongman(Countries.Uganda, "Amin", 2)
    game.add_sp("A", 2)

# 39. 德尔格
def event39(game):
    """埃塞俄比亚放置门格斯图(3SP)。使用本牌OP在一个没有双方SP的国家政变"""
    place_strongman(Countries.Ethiopia, "Mariam", 3)
    # 简化：给埃塞俄比亚+2威权SP
    Countries.Ethiopia.A_sp += 2
    if card_in_discard(game, 34):
        game.short_modifiers.append(39)

# 40. 老人博瓦尼
def event40(game):
    """科特迪瓦放置博瓦尼(3SP)。若回合结束时威权控制科特迪瓦，从抽牌堆中抽5张牌选择弃牌"""
    place_strongman(Countries.Ivory_Coast, "Boigny", 3)
    game.long_modifiers.append(40)

# 41. 疯子恩圭马
def event41(game):
    """赤道几内亚放置恩圭马(1SP)。双方交换各自1张最高OP的手牌"""
    place_strongman(Countries.Eq_Guinea, "Nguema", 1)
    from backend import Player_A, Player_L
    if Player_A.cardIDs and Player_L.cardIDs:
        max_A = max(card_dict[cid].op for cid in Player_A.cardIDs)
        max_L = max(card_dict[cid].op for cid in Player_L.cardIDs)
        card_A = [cid for cid in Player_A.cardIDs if card_dict[cid].op == max_A][0]
        card_L = [cid for cid in Player_L.cardIDs if card_dict[cid].op == max_L][0]
        Player_A.cardIDs.remove(card_A)
        Player_L.cardIDs.remove(card_L)
        Player_A.cardIDs.append(card_L)
        Player_L.cardIDs.append(card_A)


# ==================== 中期卡牌 (42-85) ====================

# 42. 军政府
def event42(game):
    """使用本牌的OP在2个国家政变。若至少有一次政变成功，则在其中一个成功政变的国家放置1个强人"""
    # 简化：2个国家各+2威权SP
    game.add_sp("A", 4, op_bound=2)

# 43. 领袖至上
def event43(game):
    """1个有强人的国家+等同于该国强人SP的威权SP。1个有威权SP且没有强人的国家放置1个强人"""
    strongman_countries = get_strongman_countries()
    if strongman_countries:
        c = strongman_countries[0]
        c.A_sp += c.strongman.strength
    for c in Countries.countryList:
        if c.A_sp > 0 and c.strongman is None:
            place_strongman(c, f"Leader_{c.name}", 1)
            break

# 44. 大国援助
def event44(game):
    """本回合威权打出的牌OP+1。抽取4个强人，选择其中1个放置在1个没有强人的国家"""
    game.short_modifiers.append(44)
    for c in Countries.countryList:
        if c.strongman is None and c.A_sp > 0:
            place_strongman(c, "Aided_Leader", 2)
            break

# 45. 万王之王
def event45(game):
    """若卡扎菲(利比亚)存在，利比亚+3威权SP。本回合威权政变掷骰前，可移除利比亚的1威权SP来暂时-1目标国的政权韧性值"""
    if strongman_exists(Countries.Libya, "Gaddafi"):
        Countries.Libya.A_sp += 3
    game.short_modifiers.append(45)

# 46. 新殖民主义
def event46(game):
    """选择1个区域，该区域内转化3点自由SP为威权SP，每国最多2点"""
    # 简化：西部非洲转化
    for c in get_region_countries("W"):
        if c.L_sp > 0:
            transfer = min(2, c.L_sp)
            c.L_sp -= transfer
            c.A_sp += transfer

# 47. 地区主义
def event47(game):
    """纳米比亚、南苏丹、厄立特里亚各-1威权SP或者各+1自由SP并恢复无控制状态"""
    for c in [Countries.Namibia, Countries.S_Sudan, Countries.Eritrea]:
        c.A_sp = max(0, c.A_sp - 1)
        c.controller = None
    game.short_modifiers.append(47)  # 本回合自由可进行2次思潮对抗

# 48. 安哥拉内战
def event48(game):
    """若威权控制安哥拉，威权下一行动轮必须弃1张威权牌"""
    if Countries.Angola.controller == "A":
        game.short_modifiers.append(48)
    else:
        from backend import Player_A
        Player_A.T_cards = 7  # 下回合只能有7张手牌

# 49. 游击战争
def event49(game):
    """选择1个国家，使用本牌的OP在该国进行政变，无视强人SP以及非洲历史条的修正"""
    # 若史密斯存在，上述政变的OP-1
    op = 2
    if strongman_exists(Countries.Zimbabwe, "Smith"):
        op -= 1
    game.add_sp("L", op)

# 50. 东欧剧变
def event50(game):
    """本回合自由选举掷骰+1"""
    game.short_modifiers.append(50)

# 51. 苏联解体
def event51(game):
    """选择3个国家，各+1自由SP并选举，掷骰+2。若成功，该国+1民主SP并移除强人"""
    game.short_modifiers.append(51)
    # 简化：3个国家各+1自由SP和+1民主SP
    for c in Countries.countryList[:3]:
        c.L_sp += 1
        c.democracy += 1

# 52. 卡盖拉战争
def event52(game):
    """若尼雷尔(坦桑尼亚)存在，移除阿明(乌干达)，乌干达-1威权SP并恢复无控制状态"""
    if strongman_exists(Countries.Tanzania, "Nyerere"):
        remove_strongman(Countries.Uganda)
        Countries.Uganda.A_sp = max(0, Countries.Uganda.A_sp - 1)
        Countries.Uganda.controller = None
    if card_in_discard(game, 31):  # 若坦赞铁路在弃牌堆
        from backend import Player_L
        Player_L.cardIDs.append(31)
        game.discard_deck.remove(31)

# 53. 人民救赎委员会
def event53(game):
    """利比里亚放置多伊(1SP)。选择1个自由控制且存在威权SP的国家，掷骰判定是否被威权控制"""
    place_strongman(Countries.Liberia, "Doe", 1)
    for c in Countries.countryList:
        if c.controller == "L" and c.A_sp > 0:
            diff = c.L_sp - c.A_sp
            roll = random.randint(1, 6)
            if roll <= diff:
                c.controller = "A"
                c.L_sp = max(0, c.L_sp - 2)
            break

# 54. 独裁者末日
def event54(game):
    """选择2个有强人且强人SP小于3的国家，移除该国的强人"""
    count = 0
    for c in Countries.countryList:
        if c.strongman and c.strongman.strength < 3 and count < 2:
            remove_strongman(c)
            count += 1
    game.short_modifiers.append(54)  # 本回合所有强人的强人SP固定为2

# 55. 政治刺杀
def event55(game):
    """选择2个国家，尝试移除上述2国的强人，分别掷骰D6，若点数大于该国的强人SP，则移除强人"""
    for c in get_strongman_countries()[:2]:
        roll = random.randint(1, 6)
        if roll > c.strongman.strength:
            remove_strongman(c)

# 56. 所有人类的结局
def event56(game):
    """选择1个有强人的国家，移除该国的强人，然后在该国放置1个新的强人"""
    for c in get_strongman_countries()[:1]:
        remove_strongman(c)
        place_strongman(c, "New_Leader", 2)

# 57. 科菲·安南
def event57(game):
    """加纳+1自由SP。从弃牌堆选择1张牌放入手牌"""
    Countries.Ghana.L_sp += 1
    # 简化：不实现从弃牌堆选牌

# 58. 血钻
def event58(game):
    """塞拉利昂+1威权SP。选择1个未被控制或被自由控制的国家，该国-2自由SP"""
    Countries.Sierra_Leone.A_sp += 1
    for c in Countries.countryList:
        if c.controller != "A" and c.L_sp >= 2:
            c.L_sp -= 2
            break
    if card_in_discard(game, 59):  # 若内战在弃牌堆
        game.short_modifiers.append(58)  # 威权本回合可以打出2张思潮牌

# 59. 内战
def event59(game):
    """选择1个政权韧性值小于等于5的国家，移除该国的强人和所有民主SP，该国+2威权SP并恢复无控制状态"""
    for c in Countries.countryList:
        if c.coup_stab <= 5:
            remove_strongman(c)
            c.democracy = 0
            c.A_sp += 2
            c.controller = None
            break

# 60. 阿尔及利亚内战
def event60(game):
    """「阿尔及利亚战争」后可事件。使用本牌的OP在阿尔及利亚进行政变，若成功，阿尔及利亚+2民主SP"""
    if not card_evented(game, 4):
        return
    Countries.Algeria.L_sp += 2
    Countries.Algeria.democracy += 2

# 61. 恐怖主义
def event61(game):
    """选择2个国家共-4自由SP，每国最多3点，然后若该国的威权SP占优，该国恢复无控制状态并-1民主SP"""
    count = 4
    for c in Countries.countryList:
        if c.L_sp > 0 and count > 0:
            remove = min(3, c.L_sp, count)
            c.L_sp -= remove
            count -= remove
            if c.A_sp > c.L_sp:
                c.controller = None
                c.democracy = max(0, c.democracy - 1)

# 62. 自由日
def event62(game):
    """移除南非的强人。南非-2威权SP且+2自由SP并被自由控制"""
    remove_strongman(Countries.S_Africa)
    Countries.S_Africa.A_sp = max(0, Countries.S_Africa.A_sp - 2)
    Countries.S_Africa.L_sp += 2
    Countries.S_Africa.controller = "L"
    if card_evented(game, 85):  # 若南非民主大会已事件
        Countries.S_Africa.L_sp += Countries.S_Africa.A_sp
        Countries.S_Africa.A_sp = 0
        Countries.S_Africa.democracy += 2
    card_dict[63].can_event = 1  # 允许真相与和解委员会
    card_dict[94].can_event = 1  # 允许南非世界杯

# 63. 真相与和解委员会
def event63(game):
    """「自由日」后可事件。自由重新分配南非任意数量的自由SP到其他国家，每个国家最多3点"""
    if not card_evented(game, 62):
        return
    # 简化：南非的自由SP分配到其他国家
    sp_to_distribute = Countries.S_Africa.L_sp // 2
    Countries.S_Africa.L_sp -= sp_to_distribute
    game.add_sp("L", sp_to_distribute, op_bound=3)

# 64. 坚定不移
def event64(game):
    """转换纳米比亚的所有威权SP为自由SP，纳米比亚+1自由SP并+1民主SP并被自由控制"""
    Countries.Namibia.L_sp += Countries.Namibia.A_sp + 1
    Countries.Namibia.A_sp = 0
    Countries.Namibia.democracy += 1
    Countries.Namibia.controller = "L"
    if card_evented(game, 33):  # 若南非边境战争已事件
        game.add_sp("L", 2)

# 65. 天下一家
def event65(game):
    """非洲+2自由SP。若门格斯图(埃塞俄比亚)存在，改为非洲+3自由SP，每国最多2点"""
    if strongman_exists(Countries.Ethiopia, "Mariam"):
        game.add_sp("L", 3, op_bound=2)
        Countries.Ethiopia.L_sp += 1
    else:
        game.add_sp("L", 2)
    game.short_modifiers.append(65)  # 本回合威权每政变1次，自由可弃掉1张牌并抽1张牌

# 66. 桑戈尔的遗产
def event66(game):
    """若桑戈尔(塞内加尔)存在，移除桑戈尔，塞内加尔+1自由SP并+2民主SP"""
    if strongman_exists(Countries.Senegal, "Senghor"):
        remove_strongman(Countries.Senegal)
        Countries.Senegal.L_sp += 1
        Countries.Senegal.democracy += 2
    # 选择1个有强人和自由SP的国家进行选举
    game.short_modifiers.append(66)

# 67. 第三波民主化
def event67(game):
    """3个国家各+1民主SP。本回合自由打出的牌OP+1"""
    for c in Countries.countryList[:3]:
        c.democracy += 1
    game.short_modifiers.append(67)

# 68. 加纳第四共和国
def event68(game):
    """加纳放置罗林斯(2SP)并+2民主SP。选择1个重要国家，该国+2自由SP，然后选举"""
    place_strongman(Countries.Ghana, "Rawlings", 2)
    Countries.Ghana.democracy += 2
    battlegrounds = get_battleground_countries()
    if battlegrounds:
        c = battlegrounds[0]
        c.L_sp += 2
        c.democracy += 1

# 69. 贝宁的新生
def event69(game):
    """若克雷库(贝宁)存在，移除克雷库，贝宁+1自由SP并+2民主SP"""
    if strongman_exists(Countries.Benin, "Kerekou"):
        remove_strongman(Countries.Benin)
        Countries.Benin.L_sp += 1
        Countries.Benin.democracy += 2
    for c in get_strongman_countries():
        if c.strongman.strength < 3:
            remove_strongman(c)
            break

# 70. 科特迪瓦奇迹
def event70(game):
    """若博瓦尼(科特迪瓦)存在，科特迪瓦+2威权SP。另1个有强人的国家+2威权SP"""
    if strongman_exists(Countries.Ivory_Coast, "Boigny"):
        Countries.Ivory_Coast.A_sp += 2
    for c in get_strongman_countries():
        if c != Countries.Ivory_Coast:
            c.A_sp += 2
            break

# 71. 津巴布韦的胜利
def event71(game):
    """津巴布韦放置穆加贝(3SP)。南部非洲+3自由SP，每国最多2点"""
    place_strongman(Countries.Zimbabwe, "Mugabe", 3)
    game.add_sp("L", 3, op_bound=2, candidate_countries=get_region_countries("S"))

# 72. 卢旺达种族大屠杀
def event72(game):
    """威权立即使用1张自由的思潮牌的OP进行非思潮对抗行动。回合结束时，卢旺达放置卡加梅(3SP)"""
    game.add_sp("A", 2)
    game.long_modifiers.append(72)  # 回合结束时放置卡加梅

# 73. 非洲的世界大战
def event73(game):
    """刚果（金）放置卡比拉(2SP)。刚果（金）或其邻国共+5威权SP，每国最多2点"""
    place_strongman(Countries.Congo_Dem_Rep, "Kabila", 2)
    neighbors = [Countries.country_dict.get(n) for n in Countries.Congo_Dem_Rep.adjacents]
    neighbors = [c for c in neighbors if c is not None] + [Countries.Congo_Dem_Rep]
    game.add_sp("A", 5, op_bound=2, candidate_countries=neighbors)
    if card_evented(game, 72):
        game.short_modifiers.append(73)  # 本回合自由无法使用思潮对抗的效果

# 74. 正直的人
def event74(game):
    """布基纳法索+1自由SP并+2威权SP。可以选择自由打出的1张思潮牌，若选择，该牌事件立即发生"""
    Countries.Bukina_Faso.L_sp += 1
    Countries.Bukina_Faso.A_sp += 2

# 75. 黑鹰坠落
def event75(game):
    """索马里+2威权SP。将手牌所有的自由牌弃牌，然后抽2张牌"""
    Countries.Somalia.A_sp += 2
    from backend import Player_A
    for cid in Player_A.cardIDs[:]:
        if card_dict[cid].faction == "L":
            Player_A.cardIDs.remove(cid)
            game.discard_deck.append(cid)

# 76. 美利坚合众国
def event76(game):
    """3个威权控制的国家各+1自由SP和+1民主SP并各-1威权SP"""
    count = 0
    for c in get_controlled_countries("A"):
        if count < 3:
            c.L_sp += 1
            c.democracy += 1
            c.A_sp = max(0, c.A_sp - 1)
            count += 1

# 77. 尼日利亚恢复选举
def event77(game):
    """尼日利亚+1自由SP并选举，掷骰+2，无论结果如何尼日利亚+1民主SP"""
    Countries.Nigeria.L_sp += 1
    Countries.Nigeria.democracy += 1
    game.short_modifiers.append(77)

# 78. 非洲的民主典范
def event78(game):
    """毛里求斯和博茨瓦纳各+1自由SP并各+2民主SP"""
    Countries.Mauritius.L_sp += 1
    Countries.Mauritius.democracy += 2
    Countries.Botswana.L_sp += 1
    Countries.Botswana.democracy += 2
    game.short_modifiers.append(78)

# 79. 摩洛哥的铅年
def event79(game):
    """若哈桑二世(摩洛哥)存在，摩洛哥和西撒哈拉共+3威权SP"""
    if strongman_exists(Countries.Morocco, "Hassan"):
        Countries.Morocco.A_sp += 2
        Countries.W_Sahara.A_sp += 1
    game.short_modifiers.append(79)  # 本回合自由每次在有强人的国家放置1自由SP必须花费2OP

# 80. 部族主义
def event80(game):
    """本回合自由的选举掷骰-1。2个有自由SP的国家各+1威权SP"""
    game.short_modifiers.append(80)
    count = 0
    for c in Countries.countryList:
        if c.L_sp > 0 and count < 2:
            c.A_sp += 1
            count += 1

# 81. 欧加登战争
def event81(game):
    """若威权控制埃塞俄比亚或索马里，威权下一个行动轮必须弃牌"""
    if Countries.Ethiopia.controller == "A" or Countries.Somalia.controller == "A":
        game.short_modifiers.append(81)

# 82. 锡德拉湾事件
def event82(game):
    """若卡扎菲(利比亚)存在，本回合「美利坚合众国」无法事件"""
    if strongman_exists(Countries.Libya, "Gaddafi"):
        card_dict[76].can_event = 0
    if card_in_discard(game, 76) or card_in_remove(game, 76):
        # 抽3张牌并从中弃掉2张牌
        pass

# 83. 雇佣军
def event83(game):
    """使用本牌OP在1个国家政变，若成功该国+1威权SP并使用本牌OP在另1个国家政变"""
    game.add_sp("A", 2)

# 84. 丰田战争
def event84(game):
    """利比亚-2威权SP，乍得+1威权SP。若卡扎菲(利比亚)存在，改为利比亚-3威权SP"""
    if strongman_exists(Countries.Libya, "Gaddafi"):
        Countries.Libya.A_sp = max(0, Countries.Libya.A_sp - 3)
    else:
        Countries.Libya.A_sp = max(0, Countries.Libya.A_sp - 2)
    Countries.Chad.A_sp += 1

# 85. 南非民主大会
def event85(game):
    """南非+2自由SP。本回合威权公开所有手牌"""
    Countries.S_Africa.L_sp += 2
    game.short_modifiers.append(85)


# ==================== 晚期卡牌 (86-110) ====================

# 86. 阿拉伯之春
def event86(game):
    """在3个北部非洲国家使用本牌的OP政变，若成功并控制该国，该国+1民主SP"""
    for c in get_region_countries("N")[:3]:
        c.L_sp += 1
        c.democracy += 1

# 87. 混合政体
def event87(game):
    """游戏结束时，威权在所有有威权SP且不被控制的国家选举"""
    game.long_modifiers.append(87)

# 88. 安巴佐尼亚战争
def event88(game):
    """喀麦隆+2威权SP。尼日利亚-1自由SP或+1威权SP"""
    Countries.Cameroon.A_sp += 2
    if Countries.Nigeria.L_sp > 0:
        Countries.Nigeria.L_sp -= 1
    else:
        Countries.Nigeria.A_sp += 1
    if card_evented(game, 47):  # 若地区主义已事件
        for c in get_battleground_countries():
            if c.controller == "L":
                c.controller = None
                break

# 89. 选举舞弊
def event89(game):
    """在1个有威权SP的国家选举，掷骰结果固定为6，若成功并且该国没有强人，在该国放置1个强人"""
    for c in Countries.countryList:
        if c.A_sp > 0:
            c.controller = "A"
            if c.strongman is None:
                place_strongman(c, "Fraud_Leader", 2)
            break

# 90. 家族政治
def event90(game):
    """选择2个有强人且民主SP小于2的国家，上述2国各+3威权SP且各+1民主SP并选举"""
    count = 0
    for c in get_strongman_countries():
        if c.democracy < 2 and count < 2:
            c.A_sp += 3
            c.democracy += 1
            count += 1

# 91. 重返政坛
def event91(game):
    """选择1个有民主且没有强人的国家，该国+1威权SP并放置1个强人"""
    for c in Countries.countryList:
        if c.democracy > 0 and c.strongman is None:
            c.A_sp += 1
            place_strongman(c, "Return_Leader", 2)
            break

# 92. 非洲联盟
def event92(game):
    """非洲历史条前进1格。在1个威权领先的区域选择3个有自由SP的国家，每国-1威权SP并选举，掷骰+1"""
    for c in Countries.countryList:
        if c.A_sp > 0 and c.L_sp > 0:
            c.A_sp = max(0, c.A_sp - 1)
    game.short_modifiers.append(92)

# 93. 女总统瑟利夫
def event93(game):
    """利比里亚+1民主SP并移除该国的强人。本回合自由每次选举成功在目标国+1自由SP"""
    Countries.Liberia.democracy += 1
    remove_strongman(Countries.Liberia)
    game.short_modifiers.append(93)

# 94. 南非世界杯
def event94(game):
    """「自由日」后可事件。南非+1自由SP，另外5个国家各+1自由SP"""
    if not card_evented(game, 62):
        return
    Countries.S_Africa.L_sp += 1
    game.add_sp("L", 5, op_bound=1)

# 95. 政变带
def event95(game):
    """使用本牌的OP在布基纳法索、几内亚、马里、尼日尔、乍得、苏丹中的3国进行政变"""
    targets = [Countries.Bukina_Faso, Countries.Guinea, Countries.Mali, Countries.Niger, Countries.Chad, Countries.Sudan]
    for c in targets[:3]:
        c.A_sp += 1
        c.controller = "A"

# 96. 萨赫勒国家联盟
def event96(game):
    """布基纳法索、马里和尼日尔各+2威权SP。本回合威权的思潮数值+1"""
    Countries.Bukina_Faso.A_sp += 2
    Countries.Mali.A_sp += 2
    Countries.Niger.A_sp += 2
    game.short_modifiers.append(96)

# 97. 中国与非洲特殊关系
def event97(game):
    """非洲+5自由SP，只能在自由SP不占优的国家放置"""
    candidates = [c for c in Countries.countryList if c.L_sp <= c.A_sp]
    game.add_sp("L", 5, candidate_countries=candidates)

# 98. 腐化
def event98(game):
    """选择1个被自由控制的国家-2自由SP，然后若目标国的威权SP占优，威权控制该国"""
    for c in get_controlled_countries("L"):
        c.L_sp = max(0, c.L_sp - 2)
        if c.A_sp > c.L_sp:
            c.controller = "A"
        break

# 99. 曼德拉效应
def event99(game):
    """双方弃置所有手牌，威权从弃牌堆中选择1张牌放入手牌。将弃牌堆加入抽牌堆"""
    from backend import Player_A, Player_L
    for cid in Player_A.cardIDs:
        game.discard_deck.append(cid)
    for cid in Player_L.cardIDs:
        game.discard_deck.append(cid)
    Player_A.cardIDs.clear()
    Player_L.cardIDs.clear()

# 100. 巴拉克·奥巴马
def event100(game):
    """肯尼亚+1自由SP。若「美利坚合众国」在弃牌堆或移除牌堆，将该牌放入自由的手牌"""
    Countries.Kenya.L_sp += 1
    if card_in_discard(game, 76):
        game.discard_deck.remove(76)
        from backend import Player_L
        Player_L.cardIDs.append(76)
        card_dict[76].can_event = 1
    elif card_in_remove(game, 76):
        game.remove_deck.remove(76)
        from backend import Player_L
        Player_L.cardIDs.append(76)
        card_dict[76].can_event = 1

# 101. 非洲大陆自由贸易区
def event101(game):
    """若1个区域威权领先，该区域+3自由SP。本回合威权每次在该区域行动放置1威权SP，本回合自由的思潮数值+1"""
    for region in ["N", "W", "C", "E", "S"]:
        countries = get_region_countries(region)
        a_control = sum(1 for c in countries if c.controller == "A")
        l_control = sum(1 for c in countries if c.controller == "L")
        if a_control > l_control:
            for c in countries[:3]:
                c.L_sp += 1
            break
    game.short_modifiers.append(101)

# 102. 反恐战争
def event102(game):
    """选择1个自由控制的国家，移除该国的所有威权SP"""
    for c in get_controlled_countries("L"):
        c.A_sp = 0
        break

# 103. 姆巴索戈现象
def event103(game):
    """本局游戏所有强人的强人SP+1"""
    game.long_modifiers.append(103)
    for c in get_strongman_countries():
        c.strongman.strength += 1

# 104. 苏丹内战
def event104(game):
    """苏丹+2威权SP，南苏丹+1威权SP。若「内战」在弃牌堆，将该牌放入手牌"""
    Countries.Sudan.A_sp += 2
    Countries.S_Sudan.A_sp += 1
    if card_in_discard(game, 59):
        game.discard_deck.remove(59)
        from backend import Player_A
        Player_A.cardIDs.append(59)

# 105. 全球化浪潮
def event105(game):
    """非洲5个没有任何SP的国家各+1自由SP"""
    count = 0
    for c in Countries.countryList:
        if c.A_sp == 0 and c.L_sp == 0 and count < 5:
            c.L_sp += 1
            count += 1

# 106. 非洲债务危机
def event106(game):
    """选择1个威权控制的国家，该国的威权SP移除一半，然后若该国的自由SP占优，自由控制该国"""
    for c in get_controlled_countries("A"):
        c.A_sp = (c.A_sp + 1) // 2
        if c.L_sp > c.A_sp:
            c.controller = "L"
        break

# 107. 法军撤离非洲
def event107(game):
    """3个法国殖民地国家各+1威权SP，若该国不是重要国家，额外+1威权SP"""
    fr_countries = get_colony_countries("FR")
    for c in fr_countries[:3]:
        c.A_sp += 1
        if c.is_battleground == 0:
            c.A_sp += 1

# 108. 阿拉伯之冬
def event108(game):
    """北部非洲+4威权SP，若北部非洲国家的威权SP占优，威权控制该国"""
    for c in get_region_countries("N"):
        c.A_sp += 1
        if c.A_sp > c.L_sp:
            c.controller = "A"
    if card_evented(game, 86):  # 若阿拉伯之春已事件
        game.short_modifiers.append(108)  # 非洲历史条倒退1格

# 109. 非洲崛起
def event109(game):
    """若当前自由控制的国家数量少于威权，使用等同于当前非洲历史条数字的OP进行非思潮对抗的行动"""
    a_count = len(get_controlled_countries("A"))
    l_count = len(get_controlled_countries("L"))
    if l_count < a_count:
        game.add_sp("L", 3)  # 简化：使用3OP
    else:
        game.add_sp("L", 2)

# 110. 终身掌权者
def event110(game):
    """选择1个有强人和自由SP且被威权控制的国家，该国-3自由SP"""
    for c in get_controlled_countries("A"):
        if c.strongman and c.L_sp > 0:
            remove = min(3, c.L_sp)
            c.L_sp -= remove
            break


# ==================== 扩展卡牌 (111-120) ====================

# 111. 法兰西非洲
def event111(game):
    """喀麦隆放置阿希乔（2SP)。本局游戏每回合开始时，若威权控制更多法国殖民地国家，威权抽9张手牌"""
    place_strongman(Countries.Cameroon, "Ahidjo", 2)
    game.long_modifiers.append(111)

# 112. 医生班达
def event112(game):
    """马拉维放置班达（2SP）。立即抽1张牌，若该牌为威权牌，该牌事件发生"""
    place_strongman(Countries.Malawi, "Banda", 2)

# 113. 国际货币基金组织
def event113(game):
    """2个威权控制的国家各-1威权SP。本回合自由在威权控制的国家选举掷骰+1"""
    for c in get_controlled_countries("A")[:2]:
        c.A_sp = max(0, c.A_sp - 1)
    game.short_modifiers.append(113)

# 114. 瘟疫
def event114(game):
    """本回合自由打出的牌OP-1(OP最低为1)。威权本回合不能将威权牌作为事件打出"""
    game.short_modifiers.append(114)

# 115. 非洲悲观主义
def event115(game):
    """若威权控制更多重要国家，自由立即弃掉所有自由牌并抽取对应弃牌数量的手牌"""
    a_bg = sum(1 for c in get_battleground_countries() if c.controller == "A")
    l_bg = sum(1 for c in get_battleground_countries() if c.controller == "L")
    if a_bg > l_bg:
        from backend import Player_L
        discard_count = 0
        for cid in Player_L.cardIDs[:]:
            if card_dict[cid].faction == "L":
                Player_L.cardIDs.remove(cid)
                game.discard_deck.append(cid)
                discard_count += 1

# 116. 萨赫勒危机
def event116(game):
    """布基纳法索、马里、尼日尔恢复无控制状态。若「恐怖主义」在弃牌堆，本回合的威权思潮数值-1"""
    Countries.Bukina_Faso.controller = None
    Countries.Mali.controller = None
    Countries.Niger.controller = None
    if card_in_discard(game, 61):
        game.short_modifiers.append(116)

# 117. 肯尼亚危机
def event117(game):
    """肯尼亚-2自由SP。1个有民主的国家-2自由SP"""
    Countries.Kenya.L_sp = max(0, Countries.Kenya.L_sp - 2)
    for c in Countries.countryList:
        if c.democracy > 0 and c.L_sp >= 2:
            c.L_sp -= 2
            break

# 118. 失败国家
def event118(game):
    """选择2个威权SP小于该国的政治复杂度的国家，上述2国各-1威权SP并恢复无控制状态"""
    count = 0
    for c in Countries.countryList:
        if c.A_sp < c.coup_stab and count < 2:
            c.A_sp = max(0, c.A_sp - 1)
            c.controller = None
            count += 1

# 119. 六日战争
def event119(game):
    """若威权控制埃及，则自由选择并触发1张弃牌堆的带有*的自由牌"""
    if Countries.Egypt.controller == "A":
        for cid in game.discard_deck:
            if card_dict[cid].faction == "L" and card_dict[cid].remove:
                card_dict[cid].event(game)
                break
    if strongman_exists(Countries.Egypt, "Nasser"):
        for c in get_strongman_countries()[:1]:
            c.A_sp = max(0, c.A_sp - 1)
    # 回合结束时放置萨达特
    game.long_modifiers.append(119)

# 120. 卢旺达模式
def event120(game):
    """自由选择1个威权控制的非重要国家，该国+3自由SP并被自由控制"""
    for c in get_controlled_countries("A"):
        if c.is_battleground == 0:
            c.L_sp += 3
            c.controller = "L"
            break
    if strongman_exists(Countries.Rwanda, "Kagame"):
        Countries.Rwanda.L_sp += 2
        Countries.Rwanda.controller = "L"


# ==================== 卡牌定义 ====================

C1 = Card(1, "北非诸王国独立*", "A", 3, True)
C2 = Card(2, "种族隔离制度*", "A", 2, True)
C3 = Card(3, "茅茅起义*", "L", 2, True)
C4 = Card(4, "阿尔及利亚战争*", "L", 3, True)
C5 = Card(5, "全非人民大会*", "L", 4, True)
C6 = Card(6, "泛非主义", "A", 2, False)
C7 = Card(7, "非洲必须统一*", "A", 3, True)
C8 = Card(8, "加纳独立*", "A", 2, True)
C9 = Card(9, "变革之风*", "L", 3, True)
C10 = Card(10, "几内亚的选择*", "L", 3, True)
C11 = Card(11, "刚果危机*", "A", 2, True)
C12 = Card(12, "联合国大会第1514号决议*", "L", 2, True)
C13 = Card(13, "联合国DC-6号班机空难*", "A", 2, True)
C14 = Card(14, "自由军官运动*", "L", 2, True)
C15 = Card(15, "非洲统一组织成立*", "A", 1, True)
C16 = Card(16, "卢蒙巴之死", "L", 2, False)
C17 = Card(17, "非洲年*", "L", 1, True)
C18 = Card(18, "不结盟运动*", "L", 2, True)
C19 = Card(19, "苏伊士危机*", "L", 2, True)
C20 = Card(20, "史密斯的罗德西亚*", "A", 2, True)
C21 = Card(21, "大人物综合征", "A", 2, False)
C22 = Card(22, "冷战", "A", 4, False)
C23 = Card(23, "沙佩维尔屠杀*", "L", 2, True)
C24 = Card(24, "拉斯塔法里运动*", "A", 2, True)
C25 = Card(25, "葡萄牙殖民地战争*", "L", 2, True)
C26 = Card(26, "康乃馨革命*", "A", 2, True)
C27 = Card(27, "比亚法拉战争*", "L", 2, True)
C28 = Card(28, "非洲的人民共和国*", "A", 2, True)
C29 = Card(29, "乌贾马*", "L", 2, True)
C30 = Card(30, "赞比亚人道主义*", "L", 2, True)
C31 = Card(31, "坦赞铁路", "L", 2, False)
C32 = Card(32, "绿色革命*", "A", 3, True)
C33 = Card(33, "南非边境战争*", "A", 2, True)
C34 = Card(34, "非洲社会主义", "L", 3, False)
C35 = Card(35, "变色龙克雷库*", "A", 2, True)
C36 = Card(36, "诗人桑戈尔*", "A", 2, True)
C37 = Card(37, "中非帝国*", "A", 2, True)
C38 = Card(38, "最后的苏格兰王*", "A", 2, True)
C39 = Card(39, "德尔格*", "A", 3, True)
C40 = Card(40, "老人博瓦尼*", "A", 2, True)
C41 = Card(41, "疯子恩圭马*", "A", 2, True)
C42 = Card(42, "军政府*", "A", 3, True)
C43 = Card(43, "领袖至上*", "A", 3, True)
C44 = Card(44, "大国援助*", "A", 3, True)
C45 = Card(45, "万王之王*", "A", 2, True)
C46 = Card(46, "新殖民主义*", "A", 4, True)
C47 = Card(47, "地区主义*", "L", 3, True)
C48 = Card(48, "安哥拉内战*", "L", 2, True)
C49 = Card(49, "游击战争", "L", 2, False)
C50 = Card(50, "东欧剧变*", "L", 2, True)
C51 = Card(51, "苏联解体*", "L", 4, True)
C52 = Card(52, "卡盖拉战争*", "L", 2, True)
C53 = Card(53, "人民救赎委员会*", "A", 2, True)
C54 = Card(54, "独裁者末日*", "L", 3, True)
C55 = Card(55, "政治刺杀", "L", 3, False)
C56 = Card(56, "所有人类的结局", "A", 1, False)
C57 = Card(57, "科菲·安南*", "L", 2, True)
C58 = Card(58, "血钻*", "A", 2, True)
C59 = Card(59, "内战", "A", 2, False)
C60 = Card(60, "阿尔及利亚内战*", "L", 2, True)
C61 = Card(61, "恐怖主义*", "A", 4, True)
C62 = Card(62, "自由日*", "L", 2, True)
C63 = Card(63, "真相与和解委员会*", "L", 3, True)
C64 = Card(64, "《坚定不移》*", "L", 2, True)
C65 = Card(65, "天下一家*", "L", 2, True)
C66 = Card(66, "桑戈尔的遗产*", "L", 3, True)
C67 = Card(67, "第三波民主化*", "L", 4, True)
C68 = Card(68, "加纳第四共和国*", "L", 3, True)
C69 = Card(69, "贝宁的新生*", "L", 2, True)
C70 = Card(70, "科特迪瓦奇迹*", "A", 2, True)
C71 = Card(71, "津巴布韦的胜利*", "L", 2, True)
C72 = Card(72, "卢旺达种族大屠杀*", "A", 2, True)
C73 = Card(73, "非洲的世界大战*", "A", 4, True)
C74 = Card(74, "正直的人*", "L", 2, True)
C75 = Card(75, "黑鹰坠落*", "A", 3, True)
C76 = Card(76, "美利坚合众国*", "L", 4, True)
C77 = Card(77, "尼日利亚恢复选举*", "L", 2, True)
C78 = Card(78, "非洲的民主典范*", "L", 3, True)
C79 = Card(79, "摩洛哥的铅年*", "A", 2, True)
C80 = Card(80, "部族主义", "A", 3, False)
C81 = Card(81, "欧加登战争*", "L", 2, True)
C82 = Card(82, "锡德拉湾事件*", "A", 2, True)
C83 = Card(83, "雇佣军*", "A", 2, True)
C84 = Card(84, "丰田战争*", "L", 2, True)
C85 = Card(85, "南非民主大会*", "L", 1, True)
C86 = Card(86, "阿拉伯之春*", "L", 4, True)
C87 = Card(87, "混合政体*", "A", 3, True)
C88 = Card(88, "安巴佐尼亚战争*", "A", 3, True)
C89 = Card(89, "选举舞弊*", "A", 3, True)
C90 = Card(90, "家族政治*", "A", 3, True)
C91 = Card(91, "重返政坛*", "A", 2, True)
C92 = Card(92, "非洲联盟*", "L", 4, True)
C93 = Card(93, "女总统瑟利夫*", "L", 3, True)
C94 = Card(94, "南非世界杯*", "L", 3, True)
C95 = Card(95, "政变带*", "A", 2, True)
C96 = Card(96, "萨赫勒国家联盟*", "A", 3, True)
C97 = Card(97, "中国与非洲特殊关系*", "L", 3, True)
C98 = Card(98, "腐化*", "A", 2, True)
C99 = Card(99, "曼德拉效应*", "A", 3, True)
C100 = Card(100, "巴拉克·奥巴马*", "L", 3, True)
C101 = Card(101, "非洲大陆自由贸易区*", "L", 3, True)
C102 = Card(102, "反恐战争*", "L", 2, True)
C103 = Card(103, "姆巴索戈现象*", "A", 3, True)
C104 = Card(104, "苏丹内战*", "A", 2, True)
C105 = Card(105, "全球化浪潮*", "L", 3, True)
C106 = Card(106, "非洲债务危机*", "L", 3, True)
C107 = Card(107, "法军撤离非洲*", "A", 3, True)
C108 = Card(108, "阿拉伯之冬*", "A", 4, True)
C109 = Card(109, "非洲崛起*", "L", 2, True)
C110 = Card(110, "终身掌权者*", "A", 3, True)
C111 = Card(111, "法兰西非洲*", "A", 3, True)
C112 = Card(112, "医生班达*", "A", 2, True)
C113 = Card(113, "国际货币基金组织*", "L", 3, True)
C114 = Card(114, "瘟疫", "A", 3, False)
C115 = Card(115, "非洲悲观主义*", "A", 2, True)
C116 = Card(116, "萨赫勒危机*", "L", 2, True)
C117 = Card(117, "肯尼亚危机*", "A", 3, True)
C118 = Card(118, "失败国家*", "L", 3, True)
C119 = Card(119, "六日战争*", "L", 2, True)
C120 = Card(120, "卢旺达模式*", "L", 3, True)

card_list = [
    C1, C2, C3, C4, C5, C6, C7, C8, C9, C10,
    C11, C12, C13, C14, C15, C16, C17, C18, C19, C20,
    C21, C22, C23, C24, C25, C26, C27, C28, C29, C30,
    C31, C32, C33, C34, C35, C36, C37, C38, C39, C40,
    C41, C42, C43, C44, C45, C46, C47, C48, C49, C50,
    C51, C52, C53, C54, C55, C56, C57, C58, C59, C60,
    C61, C62, C63, C64, C65, C66, C67, C68, C69, C70,
    C71, C72, C73, C74, C75, C76, C77, C78, C79, C80,
    C81, C82, C83, C84, C85, C86, C87, C88, C89, C90,
    C91, C92, C93, C94, C95, C96, C97, C98, C99, C100,
    C101, C102, C103, C104, C105, C106, C107, C108, C109, C110,
    C111, C112, C113, C114, C115, C116, C117, C118, C119, C120
]

card_dict = {}
for card in card_list:
    card_dict[card.cardID] = card

# 事件字典
event_dict = {
    1: event1, 2: event2, 3: event3, 4: event4, 5: event5,
    6: event6, 7: event7, 8: event8, 9: event9, 10: event10,
    11: event11, 12: event12, 13: event13, 14: event14, 15: event15,
    16: event16, 17: event17, 18: event18, 19: event19, 20: event20,
    21: event21, 22: event22, 23: event23, 24: event24, 25: event25,
    26: event26, 27: event27, 28: event28, 29: event29, 30: event30,
    31: event31, 32: event32, 33: event33, 34: event34, 35: event35,
    36: event36, 37: event37, 38: event38, 39: event39, 40: event40,
    41: event41, 42: event42, 43: event43, 44: event44, 45: event45,
    46: event46, 47: event47, 48: event48, 49: event49, 50: event50,
    51: event51, 52: event52, 53: event53, 54: event54, 55: event55,
    56: event56, 57: event57, 58: event58, 59: event59, 60: event60,
    61: event61, 62: event62, 63: event63, 64: event64, 65: event65,
    66: event66, 67: event67, 68: event68, 69: event69, 70: event70,
    71: event71, 72: event72, 73: event73, 74: event74, 75: event75,
    76: event76, 77: event77, 78: event78, 79: event79, 80: event80,
    81: event81, 82: event82, 83: event83, 84: event84, 85: event85,
    86: event86, 87: event87, 88: event88, 89: event89, 90: event90,
    91: event91, 92: event92, 93: event93, 94: event94, 95: event95,
    96: event96, 97: event97, 98: event98, 99: event99, 100: event100,
    101: event101, 102: event102, 103: event103, 104: event104, 105: event105,
    106: event106, 107: event107, 108: event108, 109: event109, 110: event110,
    111: event111, 112: event112, 113: event113, 114: event114, 115: event115,
    116: event116, 117: event117, 118: event118, 119: event119, 120: event120
}

# 初始化部分卡牌的can_event状态
C23.can_event = 0  # 沙佩维尔屠杀需要种族隔离制度后
C26.can_event = 0  # 康乃馨革命需要葡萄牙殖民地战争后
C31.can_event = 0  # 坦赞铁路需要乌贾马或赞比亚人道主义后
C60.can_event = 0  # 阿尔及利亚内战需要阿尔及利亚战争后
C63.can_event = 0  # 真相与和解委员会需要自由日后
C94.can_event = 0  # 南非世界杯需要自由日后
