#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
卡牌事件测试脚本
测试Cards.event_dict中的所有事件函数（event1到event120）
"""

import Cards
import Countries
import backend
import traceback
import copy
from datetime import datetime

class MockGame:
    """模拟Game对象用于测试"""
    def __init__(self):
        # 基于backend.py的Game类创建mock对象
        self.T = 1
        self.AR = 1
        self.players = [backend.Player_A, backend.Player_L]
        self.ARPlayer = backend.Player_A
        self.currPlayer = backend.Player_A
        self.AR_phase = 1
        self.second_phase_operation = 0
        self.btn_visible_flags = [0,0,0,0,0,1,0]
        self.playing_cardID = None
        self.selected_country = None
        
        self.draw_deck = list(range(1,42))
        self.discard_deck = []
        self.remove_deck = []
        self.long_modifiers = []
        self.short_modifiers = []
        self.game_status = []
        self.txt = ""
        self.event_drm = 0
        
        # add_sp 专用状态
        self.add_sp_player = None
        self.add_sp_op_bound = 999
        self.add_sp_operated = {}
        
        # 对手卡牌事件追踪
        self.event_triggered = False
    
    def add_sp(self, player_side, op, op_bound=999, candidate_countries=None):
        """通用增加影响力函数，供卡牌事件调用"""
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
        if card.faction not in ["A", "L"]:
            return False
        return card.faction != self.ARPlayer.player
    
    def realop(self):
        """计算实际op值"""
        if self.playing_cardID is None:
            return 0
        card = Cards.card_dict[self.playing_cardID]
        return card.op
    
    def finish_phase(self):
        """完成阶段"""
        self.btn_visible_flags[6] = 1
    
    def modifier_update(self):
        """处理修正器"""
        pass
    
    def check_ideology(self):
        """思潮对抗结算"""
        pass
        
    def reset_to_initial_state(self):
        """重置游戏状态到初始状态"""
        # 重置国家状态
        Countries.setup()
        
        # 重置玩家状态
        backend.Player_A.cardIDs = []
        backend.Player_A.selected_card = None
        backend.Player_A.can_ideology = 1
        backend.Player_A.ideology_cardIDs = []
        backend.Player_A.status = -1
        backend.Player_A.leftop = 0
        backend.Player_A.candidate_countries = []
        backend.Player_A.operated_countries = []
        backend.Player_A.elect_drm = 0
        backend.Player_A.coup_drm = 0
        backend.Player_A.end_AR = 7
        backend.Player_A.T_cards = 8
        
        backend.Player_L.cardIDs = []
        backend.Player_L.selected_card = None
        backend.Player_L.can_ideology = 1
        backend.Player_L.ideology_cardIDs = []
        backend.Player_L.status = -1
        backend.Player_L.leftop = 0
        backend.Player_L.candidate_countries = []
        backend.Player_L.operated_countries = []
        backend.Player_L.elect_drm = 0
        backend.Player_L.coup_drm = 0
        backend.Player_L.end_AR = 7
        backend.Player_L.T_cards = 8
        
        # 重置游戏状态
        self.T = 1
        self.AR = 1
        self.ARPlayer = backend.Player_A
        self.currPlayer = backend.Player_A
        self.AR_phase = 1
        self.second_phase_operation = 0
        self.btn_visible_flags = [0,0,0,0,0,1,0]
        self.playing_cardID = None
        self.selected_country = None
        
        self.draw_deck = list(range(1,42))
        self.discard_deck = []
        self.remove_deck = []
        self.long_modifiers = []
        self.short_modifiers = []
        self.game_status = []
        self.txt = ""
        self.event_drm = 0
        
        self.add_sp_player = None
        self.add_sp_op_bound = 999
        self.add_sp_operated = {}
        self.event_triggered = False


def test_card_events():
    """测试所有卡牌事件"""
    print("=" * 50)
    print("卡牌事件测试开始")
    print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    
    # 初始化国家状态
    Countries.setup()
    
    # 创建mock游戏对象
    mock_game = MockGame()
    
    # 测试结果统计
    success_events = []
    failed_events = []
    total_events = 0
    
    # 获取event_dict中的所有事件
    event_dict = Cards.event_dict
    
    print(f"找到 {len(event_dict)} 个事件函数")
    print()
    
    # 遍历所有事件
    for card_id in sorted(event_dict.keys()):
        total_events += 1
        event_func = event_dict[card_id]
        
        print(f"测试卡牌 {card_id} - {event_func.__name__}...", end=" ")
        
        try:
            # 重置游戏状态
            mock_game.reset_to_initial_state()
            
            # 获取卡牌对象
            if card_id in Cards.card_dict:
                card = Cards.card_dict[card_id]
                # 强制设置can_event=1以忽略前置条件
                original_can_event = card.can_event
                card.can_event = 1
                
                # 调用事件函数
                event_func(mock_game)
                
                # 恢复原始can_event状态
                card.can_event = original_can_event
            else:
                # 如果找不到卡牌对象，直接调用事件函数
                event_func(mock_game)
            
            success_events.append(card_id)
            print("OK 成功")
            
        except Exception as e:
            failed_events.append((card_id, str(e)))
            print("ERR 失败")
            print(f"    错误: {str(e)}")
            # 可选：输出详细错误信息
            # print(f"    详细错误:\n{traceback.format_exc()}")
    
    # 输出测试结果摘要
    print()
    print("=" * 50)
    print("测试结果摘要")
    print("=" * 50)
    print(f"总计测试事件: {total_events}")
    print(f"成功事件: {len(success_events)}")
    print(f"失败事件: {len(failed_events)}")
    print(f"成功率: {(len(success_events)/total_events)*100:.1f}%")
    
    # 输出成功的事件列表
    if success_events:
        print()
        print("[OK] 成功的事件:")
        for i, card_id in enumerate(success_events, 1):
            if i % 10 == 1:  # 每10个一行
                print(f"    ", end="")
            print(f"{card_id:3d}", end=" ")
            if i % 10 == 0 or i == len(success_events):
                print()
        if len(success_events) % 10 != 0:
            print()
    
    # 输出失败的事件详情
    if failed_events:
        print()
        print("[ERR] 失败的事件:")
        for card_id, error in failed_events:
            print(f"    {card_id:3d}: {error}")
    
    # 保存详细日志到文件
    log_filename = f"test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(log_filename, 'w', encoding='utf-8') as f:
        f.write(f"卡牌事件测试结果 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"总计测试事件: {total_events}\n")
        f.write(f"成功事件: {len(success_events)}\n")
        f.write(f"失败事件: {len(failed_events)}\n")
        f.write(f"成功率: {(len(success_events)/total_events)*100:.1f}%\n\n")
        
        f.write("成功的事件:\n")
        for card_id in success_events:
            f.write(f"  {card_id}\n")
        
        f.write("\n失败的事件:\n")
        for card_id, error in failed_events:
            f.write(f"  {card_id}: {error}\n")
    
    print()
    print(f"详细日志已保存到: {log_filename}")
    print("=" * 50)
    
    return len(success_events), len(failed_events)


if __name__ == "__main__":
    try:
        success_count, failed_count = test_card_events()
        
        if failed_count == 0:
            print("\n[SUCCESS] 所有事件测试通过！")
        else:
            print(f"\n[WARNING] 有 {failed_count} 个事件测试失败，请检查相关代码。")
            
    except Exception as e:
        print(f"\n[ERROR] 测试脚本执行出错: {str(e)}")
        traceback.print_exc()