import pygame
BUTTONCOLOR={"normal":(200,200,200),"hover":(160,160,160),"press":(120,120,120)}
class Button:
    def __init__(self,text,scr_x,scr_y,button_w,button_h,visible):
        self.text=text
        self.rect=pygame.Rect(scr_x,scr_y,button_w,button_h)
        self.color=BUTTONCOLOR["normal"]
        self.visible=visible
        self.last_click=0
        self.cooldown=0.5
        self.font=pygame.font.SysFont("SimHei",24)
    def draw(self,scr):
        if not self.visible:
            return
        pygame.draw.rect(scr,self.color,self.rect,border_radius=4)
        # 画文字
        txt=self.font.render(self.text,True,(0,0,0))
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
