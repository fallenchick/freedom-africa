import Countries
import Cards
import copy
import random
class Player:
    def __init__(self,player):
        self.player=player#"A","L"
        self.cardIDs=[]
        self.selected_card=None
        self.can_ideology=1
        self.ideology_cardIDs=[]
        self.status=-1 #-1 等对手 0等自己 1事件 2 放点 3 选举 4 政变
        self.leftop=0#use to influence
        self.candidate_countries=[]
        self.operated_countries=[]#for elect and event
        self.elect_drm=0
        self.coup_drm=0
        self.end_AR=7
        self.T_cards=8
Player_A=Player("A")
Player_L=Player("L")

class Game:
    def __init__(self):
        self.T=1
        self.AR=1
        self.players=[Player_A,Player_L]
        self.ARPlayer=Player_A
        self.currPlayer=Player_A
        self.AR_phase=1
        self.second_phase_operation=0 #0 not opponent card 1 operation later -1 event later
        #self.can_confirm=False
        self.btn_visible_flags=[0,0,0,0,0,1,0]#0-4,cancel,confirm
        #viewer画按钮调用btn_visible_list
        self.playing_cardID=None
        self.selected_country=None

        self.draw_deck=list(range(1,42))
        self.deal_cards()
        
        self.discard_deck=[]
        self.remove_deck=[]
        self.long_modifiers=[]
        self.short_modifiers=[]
        self.game_status=[]
        self.record_game_status()
        self.txt=self.AR_init_txt()
        self.event_drm=0
        # add_sp 专用状态
        self.add_sp_player=None  # "A" 或 "L"
        self.add_sp_op_bound=999
        self.add_sp_operated={}  # {country.name: 已增加点数}
        # 对手卡牌事件追踪
        self.event_triggered=False  # 是否触发过事件(用于判断remove)
    def deal_cards(self):
        Player_A_need_cards=Player_A.T_cards-len(Player_A.cardIDs)
        Player_L_need_cards=Player_L.T_cards-len(Player_A.cardIDs)
        if len(self.draw_deck)<Player_A_need_cards+Player_L_need_cards:
            num_A_draw_cards=(len(self.draw_deck+1))//2
            num_L_draw_cards=len(self.draw_deck)//2
            Player_A_need_cards-=num_A_draw_cards
            Player_L_need_cards-=num_L_draw_cards
            for i in range(A_phase1):
                cardID=random.choice(self.draw_deck)
                self.draw_deck.remove(cardID)
                Player_A.cardIDs.append(cardID)
            for cardID in len(self.draw_deck):
                Player_L.cardIDs.append(cardID)
            self.draw_deck=self.discard_deck
            self.discard_deck=[]
        for i in range(Player_A_need_cards):
            cardID=random.choice(self.draw_deck)
            self.draw_deck.remove(cardID)
            Player_A.cardIDs.append(cardID)
        for i in range(Player_L_need_cards):
            cardID=random.choice(self.draw_deck)
            self.draw_deck.remove(cardID)
            Player_L.cardIDs.append(cardID)
            
    def handle_btn_event(self,btnID):#receive from viewer(can be btn0-6 or dice=11-16)
        card=None
        if self.playing_cardID:
            card=Cards.card_dict[self.playing_cardID]
        if btnID==0:
            self.currPlayer.cardIDs.remove(self.playing_cardID)
            self.currPlayer.ideology_cardIDs.append(self.playing_cardID)
            self.btn_visible_flags[6]=1
        if btnID==1:
            self.currPlayer.cardIDs.remove(self.playing_cardID)
            if self.is_opponent_card():
                # 对手卡牌：先执行事件，后操作
                opponent = Player_L if self.ARPlayer == Player_A else Player_A
                self.currPlayer = opponent
                card.event(self)
                self.event_triggered = True
                # 检查事件是否是非交互式的
                if self.currPlayer.status in [0, -1]:
                    # 非交互式，切换回ARPlayer等待选择操作
                    self.currPlayer = self.ARPlayer
                self.second_phase_operation = 1
                self.txt = "请选择操作"
            else:
                # 己方卡牌，正常执行事件
                card.event(self)
                self.event_triggered = True
                if self.currPlayer.status in [0, -1]:
                    self.finish_phase()
        if btnID==2:
            # 如果是第二阶段操作，卡牌已在Event时移除，不要再移除
            if self.second_phase_operation != 1:
                self.currPlayer.cardIDs.remove(self.playing_cardID)
            # 如果是对手卡牌且不是第二阶段且can_event=1，设置操作后需要触发事件
            if self.is_opponent_card() and self.second_phase_operation != 1:
                if card.can_event == 1:
                    self.second_phase_operation = -1
                # can_event=0 时不触发事件，直接走正常流程
            elif self.second_phase_operation == 1:
                self.second_phase_operation = 0  # 第二阶段操作，完成后直接结束
            self.currPlayer.status=2
            self.currPlayer.leftop=self.realop()
            self.currPlayer.candidate_countries=Countries.calc_can_place_influence(self.currPlayer.player)
            if self.currPlayer.leftop<2:
                for c in self.currPlayer.candidate_countries:
                    if c.controller!=self.currPlayer and c.controller!=None:
                        self.currPlayer.candidate_countries.remove(c)
            for c in self.currPlayer.candidate_countries:
                c.highlight=1
            self.txt="剩余op:"+str(self.currPlayer.leftop)
        if btnID==3:
            # 如果是第二阶段操作，卡牌已在Event时移除，不要再移除
            if self.second_phase_operation != 1:
                self.currPlayer.cardIDs.remove(self.playing_cardID)
            # 如果是对手卡牌且不是第二阶段且can_event=1，设置操作后需要触发事件
            if self.is_opponent_card() and self.second_phase_operation != 1:
                if card.can_event == 1:
                    self.second_phase_operation = -1
            elif self.second_phase_operation == 1:
                self.second_phase_operation = 0
            self.currPlayer.status=3
            self.currPlayer.leftop=self.realop()
            self.currPlayer.candidate_countries=[]
            for c in Countries.countryList:
                if self.currPlayer.player=="A" and c.A_sp>0 and c not in self.currPlayer.operated_countries:
                    self.currPlayer.candidate_countries.append(c)
                elif self.currPlayer.player=="L" and c.L_sp>0 and c not in self.currPlayer.operated_countries:
                    self.currPlayer.candidate_countries.append(c)
            for c in self.currPlayer.candidate_countries:
                c.highlight=1
            self.txt="剩余选举次数:"+str(self.currPlayer.leftop)
        if btnID==4:
            # 如果是第二阶段操作，卡牌已在Event时移除，不要再移除
            if self.second_phase_operation != 1:
                self.currPlayer.cardIDs.remove(self.playing_cardID)
            # 如果是对手卡牌且不是第二阶段且can_event=1，设置操作后需要触发事件
            if self.is_opponent_card() and self.second_phase_operation != 1:
                if card.can_event == 1:
                    self.second_phase_operation = -1
            elif self.second_phase_operation == 1:
                self.second_phase_operation = 0
            self.currPlayer.status=4
            self.currPlayer.leftop=self.realop()
            self.currPlayer.candidate_countries=[]
            for c in Countries.countryList:
                if self.currPlayer.player=="A" and c.L_sp>0:
                    self.currPlayer.candidate_countries.append(c)
                elif self.currPlayer.player=="L" and c.A_sp>0:
                    self.currPlayer.candidate_countries.append(c)
            for c in self.currPlayer.candidate_countries:
                c.highlight=1
            self.txt="政变点力:"+str(self.currPlayer.leftop)
        if btnID==5:
            self.reload_game_status()
        if btnID==6:
            self.advance_AR()
            self.record_game_status()
            self.reload_game_status()
        if 11<=btnID<=16:#be sure there is a selected_country then dice
            dice=btnID-10
            if self.currPlayer.status==3:
                c=self.selected_country
                if dice>=Countries.calc_elect_need_roll(c,self.currPlayer.player,
                                                        self.currPlayer.elect_drm,self.event_drm):
                    c.controller=self.currPlayer.player
                    self.currPlayer.leftop-=1
                    c.highlight=0
                    self.currPlayer.candidate_countries.remove(c)
                    self.selected_country=None
                    #viewer.game_update_image() 去viewer
                    self.txt="剩余选举次数:"+str(self.currPlayer.leftop)
                    self.btn_visible_flags[5]=0
                    if self.currPlayer.leftop==0:
                        self.currPlayer.status=0
                        self.finish_phase()
            if self.currPlayer.status==4:
                c=self.selected_country
                with_threshold=Countries.calc_coup_need_roll(c,self.currPlayer.leftop,self.currPlayer.player,
                                                    self.currPlayer.elect_drm,self.event_drm)#threshold+1
                if dice>=with_threshold:#即1点
                    c.controller=self.currPlayer.player
                    change_value=dice+1-with_threshold
                    c.strongman=None
                    change_dem=min(change_value,c.democracy)
                    c.democracy-=change_dem
                    change_value-=change_dem
                    if change_value>0:
                        if self.currPlayer.player=="A":
                            change_other=min(change_value,c.L_sp)
                            c.L_sp-=change_other
                            change_value-=change_other
                            c.A_sp+=change_value
                        elif self.currPlayer.player=="L":
                            change_other=min(change_value,c.A_sp)
                            c.A_sp-=change_other
                            change_value-=change_other
                            c.L_sp+=change_value
                c.highlight=0
                #dice.reset()
                self.currPlayer.leftop=0
                self.currPlayer.status=0
                self.finish_phase()
    def handle_game_event(self,obj):#receive from viewer,switcher
        if type(obj)==int:#card
            if self.playing_cardID==None:
                self.playing_cardID=obj
            else:
                self.playing_cardID=None
        if type(obj)==type(Countries.Egypt) and self.currPlayer.status==2:
            if obj not in self.currPlayer.candidate_countries:
                return
            c=obj
            cost=2 if (c.controller!=self.currPlayer and c.controller!=None) else 1
            if self.currPlayer==Player_A:
                c.A_sp+=1
            elif self.currPlayer==Player_L:
                c.L_sp+=1
            self.currPlayer.leftop-=cost
            if self.currPlayer.leftop<2:
                for c in self.currPlayer.candidate_countries:
                    if c.controller!=self.currPlayer and c.controller!=None:
                        self.currPlayer.candidate_countries.remove(c)
            self.txt="剩余op:"+str(self.currPlayer.leftop)
            if self.currPlayer.leftop==0:
                self.currPlayer.status=0
                for c in Countries.countryList:
                    c.highlight=0
                self.finish_phase()
        if type(obj)==type(Countries.Egypt) and self.currPlayer.status==3:
            #may be standard elect procedure
            if obj not in self.currPlayer.candidate_countries:
                return
            if self.selected_country==None:
                c=obj
                temp=Countries.calc_elect_need_roll(c,self.currPlayer.player,
                                                    self.currPlayer.elect_drm,self.event_drm)
                success_rate=max(0,(7-temp)*100//6)
                self.txt=c.name+" 成功率"+str(success_rate)+"%,请点击骰子"
                self.selected_country=c
                c.highlight=2
                #dice.visible=True 等价于存在selected_country
            else:
                self.selected_country.highlight=1
                self.selected_country=None
                self.txt="剩余选举次数:"+str(self.currPlayer.leftop)
        if type(obj)==type(Countries.Egypt) and self.currPlayer.status==4:
            #may be standard coup procedure
            if obj not in self.currPlayer.candidate_countries:
                return
            if self.selected_country==None:
                c=obj
                temp=Countries.calc_coup_need_roll(c,self.currPlayer.leftop,self.currPlayer.player,
                                                    self.currPlayer.elect_drm,self.event_drm)
                success_rate=max(0,(7-temp)*100//6)
                self.txt=c.name+" 成功率"+str(success_rate)+"%,请点击骰子"
                self.selected_country=c
                c.highlight=2
                #dice.visible=True 等价于存在selected_country
            else:
                self.selected_country.highlight=1
                self.selected_country=None
                self.txt="政变点力:"+str(self.currPlayer.leftop)
        if type(obj)==type(Countries.Egypt) and self.currPlayer.status==5:
            # add_sp 事件处理
            if obj not in self.currPlayer.candidate_countries:
                return
            c=obj
            # 检查该国是否已达到 op_bound
            country_added=self.add_sp_operated.get(c.name, 0)
            if country_added>=self.add_sp_op_bound:
                return
            # 增加影响力
            if self.add_sp_player=="A":
                c.A_sp+=1
            else:
                c.L_sp+=1
            self.add_sp_operated[c.name]=country_added+1
            self.currPlayer.leftop-=1
            # 检查该国是否达到上限
            if self.add_sp_operated[c.name]>=self.add_sp_op_bound:
                c.highlight=0
                self.currPlayer.candidate_countries.remove(c)
            self.txt="剩余op:"+str(self.currPlayer.leftop)
            if self.currPlayer.leftop==0:
                self.currPlayer.status=0
                for c in Countries.countryList:
                    c.highlight=0
                # 检查是否是对手执行的交互式事件
                if self.currPlayer != self.ARPlayer:
                    self.currPlayer = self.ARPlayer
                    if self.second_phase_operation == 1:
                        # 第一阶段事件完成，等待ARPlayer选择操作
                        self.txt = "请选择操作"
                    else:
                        # 第二阶段事件完成
                        self.second_phase_operation = 0
                        self.btn_visible_flags[6] = 1
                else:
                    self.finish_phase()
    def calc_card_btn_visible(self):
        if len(self.currPlayer.ideology_cardIDs)<self.currPlayer.can_ideology and self.btn_visible_flags[6]==0:
            self.btn_visible_flags[0]=1
        else:
            self.btn_visible_flags[0]=0
        if self.second_phase_operation==1:
            self.btn_visible_flags[1]=0
            self.btn_visible_flags[2]=1
            self.btn_visible_flags[3]=1
            self.btn_visible_flags[4]=1
        elif self.second_phase_operation==-1:
            self.btn_visible_flags[1]=1
            self.btn_visible_flags[2]=0
            self.btn_visible_flags[3]=0
            self.btn_visible_flags[4]=0
        elif self.second_phase_operation==0 and self.btn_visible_flags[6]==1:
            self.btn_visible_flags[1]=0
            self.btn_visible_flags[2]=0
            self.btn_visible_flags[3]=0
            self.btn_visible_flags[4]=0
        elif self.second_phase_operation==0 and self.btn_visible_flags[6]==0:
            # 检查卡牌的 can_event 属性
            card = Cards.card_dict[self.playing_cardID] if self.playing_cardID else None
            if card and card.can_event == 0:
                self.btn_visible_flags[1]=0  # Event按钮不显示
            else:
                self.btn_visible_flags[1]=1
            self.btn_visible_flags[2]=1
            self.btn_visible_flags[3]=1
            self.btn_visible_flags[4]=1
            
    def reload_game_status(self):
        for c in Countries.countryList:
            old_sample=self.game_status[0][c.name]
            c.strongman=old_sample.strongman
            c.democracy=old_sample.democracy
            c.A_sp=old_sample.A_sp
            c.L_sp=old_sample.L_sp
            c.highlight=0
        Player_A.cardIDs=self.game_status[1].copy()
        Player_A.ideology_cardIDs=self.game_status[2].copy()
        Player_L.cardIDs=self.game_status[3].copy()
        Player_L.ideology_cardIDs=self.game_status[4].copy()
        self.discard_deck=self.game_status[5].copy()
        self.remove_deck=self.game_status[6].copy()
        self.long_modifiers=self.game_status[7].copy()
        self.short_modifiers=self.game_status[8].copy()

        self.btn_visible_flags=[0,0,0,0,0,1,0]
        #dice.reset()
        self.playing_cardID=None
        self.event_drm=0
        self.event_triggered=False
        self.second_phase_operation=0

        #self.txt=game.AR_init_txt()
        
        #viewer.game_update_image()
    def record_game_status(self):
        self.game_status=[]
        self.game_status.append(copy.deepcopy(Countries.country_dict))#Countries
        self.game_status.append(Player_A.cardIDs.copy())
        self.game_status.append(Player_A.ideology_cardIDs.copy())
        self.game_status.append(Player_L.cardIDs.copy())
        self.game_status.append(Player_L.ideology_cardIDs.copy())
        self.game_status.append(self.discard_deck.copy())
        self.game_status.append(self.remove_deck.copy())
        self.game_status.append(self.long_modifiers.copy())
        self.game_status.append(self.short_modifiers.copy())
        
    def advance_AR(self):#trigger every time when btn_confirm
        if self.second_phase_operation==1:#operation
            pass#按钮234
            self.second_phase_operation=0
            return
        elif self.second_phase_operation==-1:
            # 这种情况应该由 finish_phase 处理，不应该到这里
            pass
            self.second_phase_operation=0
            return
        elif self.second_phase_operation==0:
            # 判断卡牌去向：触发过事件且卡牌是remove类型则移除，否则弃牌
            card = Cards.card_dict[self.playing_cardID]
            if self.event_triggered and card.remove:
                self.remove_deck.append(self.playing_cardID)
            else:
                self.discard_deck.append(self.playing_cardID)
            self.event_triggered = False  # 重置标记
            self.playing_cardID=None

            if self.ARPlayer==Player_A:
                # 威权行动完成，检查自由是否有当前AR
                if self.AR <= Player_L.end_AR:
                    # 自由有当前AR，切换到自由
                    self.ARPlayer=Player_L
                    self.currPlayer=Player_L
                else:
                    # 自由没有当前AR，检查是否进入下一AR或下一T
                    self._check_next_AR_or_T()
            else:
                # 自由行动完成，检查是否进入下一AR或下一T
                self._check_next_AR_or_T()

            self.txt=self.AR_init_txt()
            self.btn_visible_flags=[0,0,0,0,0,1,0]

    def _check_next_AR_or_T(self):
        """检查是否进入下一AR或下一T"""
        next_AR = self.AR + 1

        # 检查双方是否都完成了所有行动轮
        if next_AR > Player_A.end_AR and next_AR > Player_L.end_AR:
            # 双方都完成，进入下一T
            self.check_ideology()
            self.short_modifiers.clear()  # 清除本回合修正
            self.T += 1
            self.AR = 1
            self.ARPlayer = Player_A
            self.currPlayer = Player_A
            self.deal_cards()  # 新回合发牌
        else:
            # 进入下一AR
            self.AR = next_AR
            # 检查威权是否有这个AR
            if self.AR <= Player_A.end_AR:
                self.ARPlayer = Player_A
                self.currPlayer = Player_A
            elif self.AR <= Player_L.end_AR:
                # 威权没有这个AR，但自由有，直接自由行动
                self.ARPlayer = Player_L
                self.currPlayer = Player_L

    def check_ideology(self):
        """思潮对抗结算（未来实现）"""
        pass
                
    def AR_init_txt(self):
        temp="威权"if self.ARPlayer==Player_A else "自由"
        txt=temp+"T"+str(self.T)+"AR"+str(self.AR)+"，请出牌"
        return txt
    def realop(self):
        card=Cards.card_dict[self.playing_cardID]#card object
        if 8 in self.short_modifiers and self.currPlayer=="A" and card.faction=="A":
            return card.op+1
        if 44 in self.short_modifiers and self.currPlayer=="A":
            return card.op+1
        if 67 in self.short_modifiers and self.currPlayer=="L":
            return card.op+1
        if 114 in self.short_modifiers and self.currPlayer=="L":
            return card.op-1
        return card.op
    def modifier_update(self):#处理modifier
        if "A18A" in self.long_modifiers:
            Countries.US_mil_Slots=[101,102,103,8121]
        else:
            Countries.US_mil_Slots=[101,102,103]
        # 2号卡牌：若威权控制南非，威权每回合获得第八行动轮
        if 2 in self.long_modifiers and Countries.S_Africa.controller == "A":
            Player_A.end_AR = 8
        else:
            Player_A.end_AR = 7

    def add_sp(self, player_side, op, op_bound=999, candidate_countries=None):
        """
        通用增加影响力函数，供卡牌事件调用
        player_side: "A" 或 "L"，给哪方增加影响力
        op: 总共可增加的点数
        op_bound: 每个国家最多增加的点数
        candidate_countries: 可放置的国家列表，默认所有国家
        """
        if candidate_countries is None:
            candidate_countries = Countries.countryList

        self.add_sp_player = player_side
        self.add_sp_op_bound = op_bound
        self.add_sp_operated = {}

        self.currPlayer.status = 5  # 新状态用于 add_sp
        self.currPlayer.leftop = op
        self.currPlayer.candidate_countries = list(candidate_countries)

        for c in self.currPlayer.candidate_countries:
            c.highlight = 1

        self.txt = "剩余op:" + str(self.currPlayer.leftop)

    def is_opponent_card(self):
        """判断当前打出的卡牌是否是对手阵营的卡牌"""
        if self.playing_cardID is None:
            return False
        card = Cards.card_dict[self.playing_cardID]
        # 只有明确是A或L阵营的卡牌才算对手卡牌
        if card.faction not in ["A", "L"]:
            return False
        return card.faction != self.ARPlayer.player

    def finish_phase(self):
        """一个阶段完成时调用，处理对手卡牌的两阶段逻辑"""
        if self.second_phase_operation == 1:
            # 事件执行完毕，需要执行操作
            # calc_card_btn_visible 会显示操作按钮
            self.txt = "请选择操作"
        elif self.second_phase_operation == -1:
            # 操作执行完毕，需要执行事件
            self.trigger_opponent_event()
        else:
            # 正常完成，显示确认按钮
            self.btn_visible_flags[6] = 1

    def trigger_opponent_event(self):
        """触发对手卡牌的事件"""
        card = Cards.card_dict[self.playing_cardID]
        # 切换到对手执行事件
        opponent = Player_L if self.ARPlayer == Player_A else Player_A
        self.currPlayer = opponent
        # 执行事件
        card.event(self)
        self.event_triggered = True
        # 检查事件是否是非交互式的(status仍为0或-1)
        if self.currPlayer.status in [0, -1]:
            # 非交互式事件，直接完成
            self.currPlayer = self.ARPlayer
            self.second_phase_operation = 0
            self.btn_visible_flags[6] = 1
        # 如果是交互式事件(status=5等)，等待对手完成操作
        # 完成后会再次调用 finish_phase
