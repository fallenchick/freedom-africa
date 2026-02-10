import pygame
import random
import time
import sys
import Countries
import Cards
import copy
import PicRes
from handdeck import HandDeck
#country0=右方块左上角 大小120*120 强人中点相对位置 -159 +52 民主中点相对位置+157 +52 左上角-128 -64 右下角+131 +180
pygame.init()
SCREEN_W,SCREEN_H=1680,1050
CLOCK_TICK=30#FPS
font=pygame.font.Font(None,80)
font2=pygame.font.SysFont("SimHei",24)
BUTTONCOLOR={"normal":(200,200,200),"hover":(160,160,160),"press":(120,120,120)}
HIGHLIGHT_COLOR=(255,211,55)
HIGHLIGHT_COLOR2=(255,0,0)
class Button:
    def __init__(self,text,scr_x,scr_y,button_w,button_h,visible):
        self.text=text
        self.rect=pygame.Rect(scr_x,scr_y,button_w,button_h)
        self.color=BUTTONCOLOR["normal"]
        self.visible=visible
        self.last_click=0
        self.cooldown=0.5
    def draw(self,scr):
        if not self.visible:
            return
        pygame.draw.rect(scr,self.color,self.rect,border_radius=4)
        # 画文字
        txt=font2.render(self.text,True,(0,0,0))
        scr.blit(txt,txt.get_rect(center=self.rect.center))
    def handle(self,pos,pressed):
        """根据鼠标状态更新颜色，返回是否被点击"""
        now=pygame.time.get_ticks()#ms
        if self.rect.collidepoint(pos) and self.visible:
            self.color=BUTTONCOLOR["press"] if pressed else BUTTONCOLOR["hover"]
            if pressed and pygame.mouse.get_pressed()[0]:  # 只触发一次
                if now-self.last_click>=self.cooldown*1000:
                    self.last_click=now
                    #print(f"[{self.text}] 被按下")
                    return True
        else:
            self.color=BUTTONCOLOR["normal"]
        return False
btn_cancel=Button("Cancel",SCREEN_W-90,SCREEN_H-130,80,40,True)
btn_confirm=Button("Confirm",SCREEN_W-90,SCREEN_H-80,80,40,False)

btn_ideology=Button("Ideology",(SCREEN_W-80)//2-200,SCREEN_H-270-40,80,40,False)
btn_event=Button("Event",(SCREEN_W-80)//2-100,SCREEN_H-270-40,80,40,False)
btn_influence=Button("Influence",(SCREEN_W-80)//2,SCREEN_H-270-40,80,40,False)
btn_elect=Button("Elect",(SCREEN_W-80)//2+100,SCREEN_H-270-40,80,40,False)
btn_coup=Button("Coup",(SCREEN_W-80)//2+200,SCREEN_H-270-40,80,40,False)

action_buttons=[btn_ideology,btn_event,btn_influence,btn_elect,btn_coup]

class Dice:
    def __init__(self,screen_pos):
        self.value=1
        self.visible=False
        self.is_rolling=True
        self.cooldown=0.05
        self.last_change=0
        self.pics={1:PicRes.Dice1_image,
                   2:PicRes.Dice2_image,
                   3:PicRes.Dice3_image,
                   4:PicRes.Dice4_image,
                   5:PicRes.Dice5_image,
                   6:PicRes.Dice6_image}
        self.pic=self.pics[1]
        self.screen_pos=screen_pos
        self.rect=pygame.Rect(screen_pos[0],screen_pos[1],50,50)
    def draw(self,scr):
        if not self.visible:
            return
        scr.blit(self.pics[self.value],self.screen_pos)
    def handle(self,pos,pressed):
        now=pygame.time.get_ticks()
        if self.rect.collidepoint(pos) and self.visible:
            if now-self.last_change>=self.cooldown*1000 and self.is_rolling:
                self.value=random.randint(1,6)
                self.pic=self.pics[self.value]
                self.last_change=now
            if pressed and pygame.mouse.get_pressed()[0] and self.is_rolling:
                self.value=random.randint(1,6)
                self.pic=self.pics[self.value]
                self.is_rolling=False

                target_country=None
                for c in Countries.countryList:
                    if c.highlight==2:
                        target_country
                        break
                if c is None:
                    return self.value
                player=game.currPlayer
                if player.is_electing:
                    if self.value>=Countries.calc_elect_need_roll(c,player.player,player.elect_drm):
                        c.controller=player.player
                        viewer.draw_one_country(c)
                    player.leftop-=1
                    c.highlight=0
                    player.operated_countries.append(c)
                    viewer.game_update_image()
                    viewer.game_txt="剩余选举次数:"+str(player.leftop)
                    self.visible=False
                    self.is_rolling=True
                    btn_cancel.visible=False
                    if player.leftop==0:
                        player.is_electing=False
                        btn_confirm.visible=True
                    return self.value
                if player.is_couping:
                    with_threshold=Countries.calc_coup_need_roll(c,player.leftop,player.player,player.elect_drm)#threshold+1
                    if self.value>=with_threshold:#即1点
                        c.controller=player.player
                        change_value=self.value+1-with_threshold
                        c.strongman=None
                        change_dem=min(change_value,c.democracy)
                        c.democracy-=change_dem
                        change_value-=change_dem
                        if change_value>0:
                            if player.player=="A":
                                change_other=min(change_value,c.L_sp)
                                c.L_sp-=change_other
                                change_value-=change_other
                                c.A_sp+=change_value
                            elif player.player=="L":
                                change_other=min(change_value,c.A_sp)
                                c.A_sp-=change_other
                                change_value-=change_other
                                c.L_sp+=change_value
                            viewer.game_update_image()
                    c.highlight=0
                    self.visible=False
                    self.is_rolling=True
                    player.leftop=0
                    player.is_couping=False
                    btn_confirm.visible=True
                    return self.value
        return False
dice=Dice((1100,730))
class Player:
    def __init__(self,player):
        self.player=player#"A","L"
        self.cards=[108,109,110,14,23,22,17,29]#cardIDs
        self.can_ideology=1
        self.ideology_cards=[]
        self.click_map_coord=None
        self.click_screen_coord=None
        self.is_influencing=False
        self.is_electing=False
        self.is_couping=False
        self.can_confirm=True
        self.leftop=0#use to influence
        self.operated_countries=[]#for elect and event
        self.elect_drm=0
        self.coup_drm=0
    def on_click(self,coord_list):
        self.click_map_coord=coord_list[0]
        self.click_screen_coord=coord_list[1]
        obj=self.find_click_obj()
        if obj==btn_cancel:
            game.reload_game_status()
        elif obj==btn_confirm:
            game.record_game_status()
            game.reload_game_status()
        elif obj==btn_ideology:
            self.operation(viewer.hand_deck.selected,0)#viewer.hand_deck.selected=cardID
        elif obj==btn_influence:
            temp=viewer.hand_deck.selected
            self.operation(Cards.card_dict[temp],2)
        elif obj==btn_elect:
            temp=viewer.hand_deck.selected
            self.operation(Cards.card_dict[temp],3)
        elif obj==btn_coup:
            temp=viewer.hand_deck.selected
            self.operation(Cards.card_dict[temp],4)
        elif type(obj)==int:#牌
            target_cardID=obj
            if target_cardID in game.currPlayer.cards:
                if target_cardID==viewer.hand_deck.selected:
                    viewer.hand_deck.selected=None
                else:
                    viewer.hand_deck.selected=target_cardID
                viewer.hand_deck._layout()
                
                #game.currPlayer.cards.remove(target_cardID)
        elif type(obj)==type(Countries.Egypt) and self.is_influencing:
            c=obj
            if c.highlight==0:
                return
            cost=2 if (c.controller!=self.player and c.controller!=None) else 1
            if self.leftop<cost:
                return
            if self.player=="A" and c.highlight:
                c.A_sp+=1
            elif self.player=="L" and c.highlight:
                c.L_sp+=1
            self.leftop-=cost
            viewer.game_txt="剩余op:"+str(self.leftop)
            if self.leftop==0:
                self.is_influencing=False
                for c in Countries.countryList:
                    c.highlight=0
                btn_confirm.visible=True
        elif type(obj)==type(Countries.Egypt) and self.is_electing:
            c=obj
            if c.highlight==0:
                return
            elif c.highlight==1:
                temp=Countries.calc_elect_need_roll(c,self.player,self.elect_drm)
                success_rate=max(0,(7-temp)*100//6)
                viewer.game_txt=c.name+" 成功率"+str(success_rate)+"%"
                c.highlight=2
                #viewer.game_txt="点击骰子选举，取消请重新点击"+c.name
                dice.visible=True
                dice.is_rolling=True
            elif c.highlight==2:
                c.highlight=1
                viewer.game_txt="剩余选举次数:"+str(self.leftop)
                dice.visible=False
                dice.is_rolling=True
        elif type(obj)==type(Countries.Egypt) and self.is_couping:
            c=obj
            if c.highlight==0:
                return
            elif c.highlight==1:
                temp=Countries.calc_coup_need_roll(c,self.leftop,self.player,self.elect_drm)
                success_rate=max(0,(7-temp)*100//6)
                viewer.game_txt=c.name+" 成功率"+str(success_rate)+"%"
                c.highlight=2
                dice.visible=True
                dice.is_rolling=True
        viewer.game_update_image()
    def update(self):
        if self.click_map_coord:
            self.click_map_coord=False
            self.click_screen_coord=False
    def find_click_obj(self):
        if btn_cancel.rect.collidepoint(self.click_screen_coord) and btn_cancel.visible:
            return btn_cancel
        if btn_confirm.rect.collidepoint(self.click_screen_coord) and btn_confirm.visible:
            return btn_confirm
        for btn in action_buttons:
            if btn.rect.collidepoint(self.click_screen_coord) and btn.visible:
                return btn
        for cardID in reversed(viewer.hand_deck.cardIDs):
            if viewer.hand_deck.rects[cardID].collidepoint(self.click_screen_coord):
                return cardID
        for c in Countries.countryList:
            if c.pos[0]-128<=self.click_map_coord[0]<=c.pos[0]+131 and c.pos[1]-64<=self.click_map_coord[1]<=c.pos[1]+180:
                return c
        return None
    def realop(self,card):
        if 8 in game.short_modifiers and self.player=="A" and card.faction=="A":
            return card.op+1
        if 44 in game.short_modifiers and self.player=="A":
            return card.op+1
        if 67 in game.short_modifiers and self.player=="L":
            return card.op+1
        if 114 in game.short_modifiers and self.player=="L":
            return card.op-1
        return card.op
    def operation(self,card,optype):#去onclick管理
        if optype==0 and self.can_ideology>0:
            self.ideology_cards.append(card)#change to card objects later
            self.cards.remove(card)
            viewer.hand_deck.selected=None
            btn_confirm.visible=True
        elif optype==1:
            if not card.can_event:
                btn_event.visible=False
                card.event(game)
                if card.remove:
                    game.remove_deck.append(card)
                else:
                    game.discard_deck.append(card)
        elif optype==2:
            temp=card.cardID
            self.cards.remove(temp)
            viewer.hand_deck.selected=None
            game.discard_deck.append(Cards.card_dict[temp])
            
            self.place_influence(self.realop(card))      
        elif optype==3:#elect
            temp=card.cardID
            self.cards.remove(temp)
            viewer.hand_deck.selected=None
            game.discard_deck.append(Cards.card_dict[temp])
            
            self.elect(self.realop(card))
        elif optype==4:#coup
            temp=card.cardID
            self.cards.remove(temp)
            viewer.hand_deck.selected=None
            game.discard_deck.append(Cards.card_dict[temp])
            
            self.coup(self.realop(card))
    """def end_operation(self,card):#check event
        self.cards.remove(card)
        viewer.hand_deck.selected=None
        game.discard_deck.append(Cards.card_dict[viewer.hand_deck.selected])
        btn_confirm.visible=True
        #if card.faction!=self.player: event"""
    def place_influence(self,op):        
        can_place=Countries.calc_can_place_influence(self.player)#set of country objects
        for c in can_place:
            c.highlight=2 if (c.controller!=self.player and c.controller!=None) else 1
        self.leftop=op
        self.is_influencing=True
        viewer.game_txt="剩余op:"+str(self.leftop)
        #如果大于等于2 可以在对方控制国家放点 每放一点重新判断高亮重画地图 只能放在高亮的地方 最后跳出can_confirm=1,对方卡event
    def elect(self,op):
        self.operated_countries=[]
        for c in Countries.countryList:
            if self.player=="A" and c.A_sp>0 and c not in self.operated_countries:
                c.highlight=1
            elif self.player=="L" and c.L_sp>0 and c not in self.operated_countries:
                c.highlight=1
        self.leftop=op
        self.is_electing=True
        viewer.game_txt="剩余选举次数:"+str(self.leftop)
    def coup(self,op):
        for c in Countries.countryList:
            if self.player=="A" and c.L_sp>0:
                c.highlight=1
            elif self.player=="L" and c.A_sp>0:
                c.highlight=1
        self.leftop=op
        self.is_couping=True
        viewer.game_txt="政变点力:"+str(self.leftop)
Player_A=Player("A")
Player_L=Player("L")
class Game:
    def __init__(self):
        self.T=1
        self.AR=1
        self.ARPlayer=Player_A
        self.currPlayer=Player_A
        #self.draw_deck=Cards.card_list.copy()
        #random.shuffle(self.draw_deck)
        self.discard_deck=[]
        self.remove_deck=[]
        self.long_modifiers=[]
        self.short_modifiers=[]
        self.record_game_status()
    def reload_game_status(self):
        for c in Countries.countryList:
            old_sample=self.game_status[0][c.name]
            c.strongman=old_sample.strongman
            c.democracy=old_sample.democracy
            c.A_sp=old_sample.A_sp
            c.L_sp=old_sample.L_sp
            c.highlight=0
        Player_A.cards=self.game_status[1].copy()
        Player_A.ideology_cards=self.game_status[2].copy()
        Player_L.cards=self.game_status[3].copy()
        Player_L.ideology_cards=self.game_status[4].copy()
        self.discard_deck=self.game_status[5].copy()
        self.remove_deck=self.game_status[6].copy()
        self.long_modifiers=self.game_status[7].copy()
        self.short_modifiers=self.game_status[8].copy()
        btn_cancel.visible=True
        btn_confirm.visible=False
        dice.is_visible=False
        dice.is_rolling=True
        viewer.game_txt=game.calc_game_txt()
        viewer.game_update_image()
    def record_game_status(self):
        self.game_status=[]
        self.game_status.append(copy.deepcopy(Countries.country_dict))#Countries
        self.game_status.append(Player_A.cards.copy())
        self.game_status.append(Player_A.ideology_cards.copy())
        self.game_status.append(Player_L.cards.copy())
        self.game_status.append(Player_L.ideology_cards.copy())
        self.game_status.append(self.discard_deck.copy())
        self.game_status.append(self.remove_deck.copy())
        self.game_status.append(self.long_modifiers.copy())
        self.game_status.append(self.short_modifiers.copy())
    def calc_game_txt(self):
        temp="威权"if self.ARPlayer=="A" else "自由"
        txt=temp+"T"+str(self.T)+"AR"+str(self.AR)+"，请出牌"
        return 
    def modifier_update(self):#处理modifier
        if "A18A" in self.long_modifiers:
            Countries.US_mil_Slots=[101,102,103,8121]
        else:
            Countries.US_mil_Slots=[101,102,103]
game=Game()
class MapViewer:
    def __init__(self,screen_width=1680,screen_height=1050):
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        pygame.display.set_caption("自由非洲")
        
        # 加载地图图片
        self.map_image=PicRes.map_image.convert_alpha()
        self.image=self.map_image.copy()
        self.new_image=self.map_image.copy()
        
        # 加载背景图片
        self.background_image=PicRes.background_image.convert()
        self.background_image=pygame.transform.scale(self.background_image,(screen_width,screen_height))

        # 初始位置和缩放
        self.zoom = 0.2
        self.pos_x, self.pos_y = 0, 0
        self.dragging = False
        self.last_mouse_pos = (0, 0)
        self.mouse_map_pos = (0, 0)  # 鼠标在地图上的坐标
        
        # 屏幕尺寸
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # 颜色
        self.bg_color = (50, 50, 50)
        
        # 计算最小缩放比例（地图至少占屏幕的20%）
        img_width, img_height = self.map_image.get_size()
        width_ratio = (self.screen_width * 0.8) / img_width
        height_ratio = (self.screen_height * 0.8) / img_height
        self.min_zoom = min(width_ratio, height_ratio)
        
        # 设置原始地图尺寸（用于坐标计算）
        self.map_width,self.map_height = self.map_image.get_size()
        self.game_update_image()#初始更新
        
        self.hand_deck = HandDeck(self.screen_width, self.screen_height)
        self.game_txt=game.calc_game_txt()
    def update_mouse_map_position(self, mouse_pos):
        """更新鼠标在地图上的坐标位置"""
        mouse_x, mouse_y = mouse_pos
        
        # 计算鼠标在当前显示地图上的位置（相对于地图图像）
        rel_x = mouse_x - self.pos_x
        rel_y = mouse_y - self.pos_y
        
        # 转换为原始地图坐标
        if 0 <= rel_x <= self.image.get_width() and 0 <= rel_y <= self.image.get_height():
            # 计算比例因子（当前显示尺寸与原始尺寸的比例）
            width_ratio = self.image.get_width() / self.map_width
            height_ratio = self.image.get_height() / self.map_height
            
            # 计算原始地图坐标
            map_x = int(rel_x / width_ratio)
            map_y = int(rel_y / height_ratio)
            
            # 确保坐标在地图范围内
            map_x = max(0, min(map_x, self.map_width))
            map_y = max(0, min(map_y, self.map_height))
            
            self.mouse_map_pos = (map_x, map_y)
        else:
            self.mouse_map_pos = (-1, -1)  # 鼠标不在有效地图区域内
    def handle_events(self):
        btn_cancel.handle(pygame.mouse.get_pos(),pygame.mouse.get_pressed()[0])
        btn_confirm.handle(pygame.mouse.get_pos(),pygame.mouse.get_pressed()[0])
        for btn in action_buttons:
            btn.handle(pygame.mouse.get_pos(),pygame.mouse.get_pressed()[0])
        dice.handle(pygame.mouse.get_pos(),pygame.mouse.get_pressed()[0])
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
                
            elif event.type == pygame.MOUSEBUTTONDOWN:
                press_coord=self.mouse_map_pos
                
                if event.button == 1:  # 左键按下开始拖动
                    game.currPlayer.on_click([press_coord,event.pos])#传给player
                    self.dragging = True
                    self.last_mouse_pos = event.pos
                    
                elif event.button == 4:  # 滚轮上滚，放大
                    self.zoom_at_point(event.pos, 1.1)
                    
                elif event.button == 5:  # 滚轮下滚，缩小
                    self.zoom_at_point(event.pos, 0.9)
                    
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:  # 左键释放停止拖动
                    self.dragging = False
                    
            elif event.type == pygame.MOUSEMOTION:
                # 更新鼠标坐标
                self.update_mouse_map_position(event.pos)
                
                if self.dragging:
                    dx = event.pos[0] - self.last_mouse_pos[0]
                    dy = event.pos[1] - self.last_mouse_pos[1]
                    self.pos_x += dx
                    self.pos_y += dy
                    self.last_mouse_pos = event.pos
                    # 检查边界
                    self.pos_x, self.pos_y = self.check_boundary(self.pos_x, self.pos_y)
        return True
    
    def check_boundary(self, pos_x, pos_y):
        img_width = self.image.get_width()
        img_height = self.image.get_height()
    
        # 当图片小于屏幕时，强制居中
        if img_width <= self.screen_width:
            pos_x = (self.screen_width - img_width) / 2
        else:
            # 否则限制边界
            min_x = self.screen_width - img_width
            pos_x = min(max(pos_x, min_x), 0)
    
        if img_height <= self.screen_height:
            pos_y = (self.screen_height - img_height) / 2
        else:
            min_y = self.screen_height - img_height
            pos_y = min(max(pos_y, min_y), 0)
        return pos_x, pos_y
    
    def zoom_at_point(self, point, zoom_factor):
        """以某点为中心缩放"""
        old_zoom = self.zoom
        
        # 应用新缩放（限制在最小和最大之间）
        self.zoom *= zoom_factor
        self.zoom = max(self.min_zoom, min(self.zoom, 1.2))
        
        # 如果缩放没有实际变化（因为达到限制），则不做调整
        if old_zoom == self.zoom:
            return
            
        # 计算鼠标在地图上的位置（缩放前）
        mouse_x, mouse_y = point
        map_x = (mouse_x - self.pos_x) / old_zoom
        map_y = (mouse_y - self.pos_y) / old_zoom
        
        # 计算新的位置，使鼠标下的点保持不变
        new_pos_x = mouse_x - map_x * self.zoom
        new_pos_y = mouse_y - map_y * self.zoom
        
        # 应用边界检查
        self.pos_x, self.pos_y = self.check_boundary(new_pos_x, new_pos_y)
        
        # 更新图像
        self.zoom_update_image()
        
    def draw_countries(self):#string list to countries
        #each square 120*120,draw to self.new_image
        for c in Countries.countryList:
            self.draw_one_country(c)
    def draw_one_country(self,country):#加 强人
        if country.strongman!=None:
            strongman_image=PicRes.strongman_image_dict[country.strongman.name]
            self.new_image.blit(strongman_image,(country.pos[0]-199,country.pos[1]+12))
        if country.highlight==1:
            pygame.draw.rect(self.new_image,HIGHLIGHT_COLOR,(country.pos[0]-128,country.pos[1]-64,259,244),5)
        elif country.highlight==2:
            pygame.draw.rect(self.new_image,HIGHLIGHT_COLOR2,(country.pos[0]-128,country.pos[1]-64,259,244),5)
        if country.democracy==1:
            self.new_image.blit(PicRes.Dem1_image,(country.pos[0]+117,country.pos[1]+12))
        elif country.democracy==2:
            self.new_image.blit(PicRes.Dem2_image,(country.pos[0]+117,country.pos[1]+12))
        if country.controller==None:
            if country.A_sp>0:
                self.draw_one_square(country.pos,country.A_sp,"A")
            if country.L_sp>0:
                self.draw_one_square(country.pos,country.L_sp,"L")
        elif country.controller=="A":
            if country.A_sp>0:
                self.draw_one_square(country.pos,country.A_sp,"AC")
            if country.L_sp>0:
                self.draw_one_square(country.pos,country.L_sp,"L")
        elif country.controller=="L":
            if country.A_sp>0:
                self.draw_one_square(country.pos,country.A_sp,"A")
            if country.L_sp>0:
                self.draw_one_square(country.pos,country.L_sp,"LC")
    def draw_one_square(self,countrypos,val,typ):#A AC L LC squarepos是国家两方块上线中点
        if typ=="A":
            self.new_image.blit(PicRes.A_sp_image,(countrypos[0]+20-120,countrypos[1]+15))
            text=font.render(str(val),True,(112,0,109)) 
            self.new_image.blit(text,(countrypos[0]+65-len(str(val))*20-120,countrypos[1]+30))
        elif typ=="AC":
            self.new_image.blit(PicRes.A_sp_c_image,(countrypos[0]+20-120,countrypos[1]+15))
            text=font.render(str(val),True,(240,160,255))
            self.new_image.blit(text,(countrypos[0]+65-len(str(val))*20-120,countrypos[1]+30))
        elif typ=="L":
            self.new_image.blit(PicRes.L_sp_image,(countrypos[0]+20,countrypos[1]+15))
            text=font.render(str(val),True,(8,114,0))
            self.new_image.blit(text,(countrypos[0]+65-len(str(val))*20,countrypos[1]+30))
        elif typ=="LC":
            self.new_image.blit(PicRes.L_sp_c_image,(countrypos[0]+20,countrypos[1]+15))
            text=font.render(str(val),True,(198,255,171))
            self.new_image.blit(text,(countrypos[0]+65-len(str(val))*20,countrypos[1]+30))            
    def game_update_image(self):#add all influence
        self.new_image=self.map_image.copy()
        self.draw_countries()#certain比对
        for cardID in Player_A.ideology_cards:
            temp=Player_A.ideology_cards.index(cardID)
            self.new_image.blit(PicRes.card_image_dict[cardID],(394,4215+200*temp))
        for cardID in Player_L.ideology_cards:
            temp=Player_L.ideology_cards.index(cardID)
            self.new_image.blit(PicRes.card_image_dict[cardID],(1178,4215+200*temp))
        self.zoom_update_image()#更新到image，去draw
    def zoom_update_image(self):
        """更新缩放后的地图图像"""
        if self.zoom != 1.0:
            orig_width = self.new_image.get_width()
            orig_height = self.new_image.get_height()
            new_size = (int(orig_width * self.zoom), int(orig_height * self.zoom))
            self.image = pygame.transform.scale(self.new_image, new_size)
        else:
            self.image = self.new_image.copy()
    def draw(self):
        """绘制场景"""
        # 绘制背景（如果有背景图片且地图很小）
        if self.background_image and (self.image.get_width() < self.screen_width or 
                                    self.image.get_height() < self.screen_height):
            self.screen.blit(self.background_image, (0, 0))
        else:
            self.screen.fill(self.bg_color)
        # 绘制地图
        self.screen.blit(self.image, (self.pos_x, self.pos_y))
        # 显示信息
        zoom_text = font2.render(f"缩放: {self.zoom:.2f}x (最小: {self.min_zoom:.2f})", True, (255, 255, 255))
        pos_text = font2.render(f"位置: ({int(self.pos_x)}, {int(self.pos_y)})", True, (255, 255, 255))
        coord_text = font2.render(f"地图坐标: {self.mouse_map_pos[0]}, {self.mouse_map_pos[1]}", True, (255, 255, 255))
        self.screen.blit(zoom_text, (10, 10))
        self.screen.blit(pos_text, (10, 40))
        self.screen.blit(coord_text, (10, 70))
        btn_cancel.draw(self.screen)
        btn_confirm.draw(self.screen)
        if btn_confirm.visible:
            self.game_txt="请确认"
        game_text_image=font2.render(self.game_txt,True,(255,255,255))
        self.screen.blit(game_text_image,(800,10))
        for btn in action_buttons:
            if self.hand_deck.selected!=None:
                btn.visible=True
            else:
                btn.visible=False
            btn.draw(self.screen)
        self.hand_deck.sync(game.currPlayer.cards)
        self.hand_deck.draw(self.screen)
        dice.draw(self.screen)
        pygame.display.flip()
    
    def run(self):
        clock = pygame.time.Clock()
        running = True
        self.draw_countries()
        # 初始位置修正
        self.pos_x, self.pos_y = self.check_boundary(self.pos_x, self.pos_y)
        
        while running:
            running = self.handle_events()
            game.currPlayer.update()
            self.draw()
            clock.tick(CLOCK_TICK)
        
        pygame.quit()
        sys.exit()

viewer=MapViewer(SCREEN_W,SCREEN_H)
viewer.run()
