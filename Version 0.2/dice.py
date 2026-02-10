import pygame
import random
import PicRes
class Dice:
    def __init__(self,screen_pos):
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
        self.value=1
        self.pic=self.pics[self.value]
        self.screen_pos=screen_pos
        self.rect=pygame.Rect(screen_pos[0],screen_pos[1],50,50)
    def reset(self):
        self.visible=False
        self.is_rolling=True
    def draw(self,scr):
        if not self.visible:
            return
        scr.blit(self.pic,self.screen_pos)
    def handle(self,pos):
        now=pygame.time.get_ticks()
        if self.visible and self.rect.collidepoint(pos):
            if self.is_rolling and now-self.last_change>=self.cooldown*1000:
                self.value=random.randint(1,6)
                self.pic=self.pics[self.value]
                self.last_change=now
            """if pressed and pygame.mouse.get_pressed()[0]:
                self.value=random.randint(1,6)
                self.pic=self.pics[self.value]
                self.is_rolling=False
                return self.value"""
