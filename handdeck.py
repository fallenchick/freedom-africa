import pygame
import PicRes
CARD_W, CARD_H = 150, 210          # 新尺寸
MAX_CARDS = 10
MIN_OVERLAP = 30                   # 最小重叠像素
MARGIN = 20                        # 左右边距
BOTTOM_MARGIN = 20                 # 底边距

class HandDeck:
    """
    只负责“画卡牌”和“告诉外界哪张被点中了”。
    外部通过 card_names: list[str] 驱动。
    """
    def __init__(self, screen_width: int, screen_height: int):
        self.screen_w = screen_width
        self.screen_h = screen_height
        self.cardIDs=[]          # 外部维护，这里只读
        self.rects = {}               # name -> Rect，用于点击检测
        self.font = pygame.font.SysFont("SimHei", 24)
        self.selected=None
        self.select_raise_dy=-20
    # 外部每帧调用，同步最新 card_names
    def sync(self,cardIDs):
        self.cardIDs=cardIDs
        self._layout()
    # 计算每张卡牌的 rect
    def _layout(self):
        self.rects.clear()
        n = len(self.cardIDs)
        if n == 0:
            return
        avail = self.screen_w - 2 * MARGIN
        need = n * CARD_W
        overlap = max(0, (need - avail) / max(1, n - 1))
        step = CARD_W - overlap
        start_x = (self.screen_w - (step * (n - 1) + CARD_W)) // 2
        y = self.screen_h - CARD_H - BOTTOM_MARGIN
        for i,cardID in enumerate(self.cardIDs):
            self.rects[cardID] = pygame.Rect(start_x+i*step, y+(self.select_raise_dy if cardID==self.selected else 0), CARD_W, CARD_H)    # 画手牌
    def draw(self, surf: pygame.Surface):#换成blit图片
        for cardID in self.cardIDs:
            surf.blit(PicRes.card_small_image_dict[cardID],(self.rects[cardID][0],self.rects[cardID][1]))
        if self.selected!=None:
            selected_card_image=pygame.transform.smoothscale(PicRes.card_image_dict[self.selected],(CARD_W*3,CARD_H*3))
            surf.blit(selected_card_image,(0,100))
