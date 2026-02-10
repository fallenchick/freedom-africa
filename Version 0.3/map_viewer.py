import pygame
import random
import time
import sys
import Countries
import Cards
import PicRes
from button import Button
from dice import Dice
from handdeck import HandDeck
import backend
#country0=右方块左上角 大小120*120 强人中点相对位置 -159 +52 民主中点相对位置+157 +52 左上角-128 -64 右下角+131 +180
pygame.init()
SCREEN_W,SCREEN_H=1680,1050
CLOCK_TICK=30#FPS
font=pygame.font.Font(None,80)
font2=pygame.font.SysFont("SimHei",24)
HIGHLIGHT_COLOR=(255,211,55)
HIGHLIGHT_COLOR2=(255,0,0)
btn_cancel=Button("Cancel",SCREEN_W-90,SCREEN_H-130,80,40,True)
btn_confirm=Button("Confirm",SCREEN_W-90,SCREEN_H-80,80,40,False)

btn_ideology=Button("Ideology",(SCREEN_W-80)//2-200,SCREEN_H-270-40,80,40,False)
btn_event=Button("Event",(SCREEN_W-80)//2-100,SCREEN_H-270-40,80,40,False)
btn_influence=Button("Influence",(SCREEN_W-80)//2,SCREEN_H-270-40,80,40,False)
btn_elect=Button("Elect",(SCREEN_W-80)//2+100,SCREEN_H-270-40,80,40,False)
btn_coup=Button("Coup",(SCREEN_W-80)//2+200,SCREEN_H-270-40,80,40,False)

action_buttons=[btn_ideology,btn_event,btn_influence,btn_elect,btn_coup,
                btn_cancel,btn_confirm]
dice=Dice((1100,730))
game=backend.Game()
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
        self.click_map_coord=None
        self.click_screen_coord=None

        self.dice_end_time=0
    def clear_mouse_click(self):
        if self.click_map_coord:
            self.click_map_coord=None
            self.click_screen_coord=None
    def find_click_obj(self):
        for btn in action_buttons:
            if btn.rect.collidepoint(self.click_screen_coord) and btn.visible:
                return btn
        if dice.rect.collidepoint(self.click_screen_coord) and dice.visible:
            return dice
        for cardID in self.hand_deck.cardIDs:
            if self.hand_deck.rects[cardID].collidepoint(self.click_screen_coord):
                return cardID
            #如果已经选牌，变回None 否则返回卡牌对象 player只记得cardID
        for c in Countries.countryList:
            if c.pos[0]-128<=self.click_map_coord[0]<=c.pos[0]+131 and c.pos[1]-64<=self.click_map_coord[1]<=c.pos[1]+180:
                return c
        return None
    def process_click_obj(self,obj):#send to backend
        if type(obj)==type(btn_cancel):
            game.handle_btn_event(action_buttons.index(obj))
            if obj==btn_cancel or obj==btn_confirm:
                self.hand_deck.selected=None
                dice.reset()
        if type(obj)==type(dice):
            if pygame.mouse.get_pressed()[0]:
                dice.is_rolling=False
                result=dice.value
                self.dice_end_time=pygame.time.get_ticks()+500
                game.handle_btn_event(dice.value+10)
                game.btn_visible_flags[5]=0
        if type(obj)==int:
            game.handle_game_event(obj)
            if self.hand_deck.selected==None:
                self.hand_deck.selected=obj
            else:
                self.hand_deck.selected=None
        if type(obj)==type(Countries.Egypt):
            game.handle_game_event(obj)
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
    def handle_events(self):#need_redo
        for btn in action_buttons:
            btn.handle(pygame.mouse.get_pos(),pygame.mouse.get_pressed()[0])
        dice.handle(pygame.mouse.get_pos())#just animation
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
                
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键按下开始拖动
                    self.click_screen_coord=pygame.mouse.get_pos()
                    self.update_mouse_map_position(self.click_screen_coord)
                    self.click_map_coord=self.mouse_map_pos
                    obj=self.find_click_obj()
                    if obj!=None:
                        self.process_click_obj(obj)
                        self.game_update_image()
                    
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
        
    def draw_countries(self):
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
        self.draw_countries()
        for cardID in backend.Player_A.ideology_cardIDs:
            temp=backend.Player_A.ideology_cardIDs.index(cardID)
            self.new_image.blit(PicRes.card_image_dict[cardID],(394,4215+200*temp))
        for cardID in backend.Player_L.ideology_cardIDs:
            temp=backend.Player_L.ideology_cardIDs.index(cardID)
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
    def draw(self):#need redo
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

        game.calc_card_btn_visible()
        if game.btn_visible_flags[6]==1:
            game.txt="请确认"
        game_text_image=font2.render(game.txt,True,(255,255,255))
        self.screen.blit(game_text_image,(800,10))
        for btn in action_buttons:
            if game.playing_cardID:
                btn.visible=game.btn_visible_flags[action_buttons.index(btn)]
            else:
                btn.visible=False
                
            btn.draw(self.screen)
        if self.dice_end_time and pygame.time.get_ticks()>=self.dice_end_time:
            dice.visible=False
        for c in Countries.countryList:
            if c.highlight==2:
                dice.visible=True
                dice.is_rolling=True
                break
        self.hand_deck.sync(game.currPlayer.cardIDs)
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
            self.draw()
            clock.tick(CLOCK_TICK)
        
        pygame.quit()
        sys.exit()

viewer=MapViewer(SCREEN_W,SCREEN_H)
viewer.run()
