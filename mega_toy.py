#!/usr/bin/env python3
"""终极有趣小玩具：可交互的多模式命令行游乐场。"""

from __future__ import annotations

import argparse
import random
import textwrap
from dataclasses import dataclass


BANNER = r"""
╔════════════════════════════════════════╗
║      🚀 无敌有趣·终极小玩具游乐场 🚀      ║
╚════════════════════════════════════════╝
"""


@dataclass
class ToyState:
    hp: int = 100
    energy: int = 50
    coins: int = 10


class UltimateToy:
    """一个集合了策略、随机和文案生成的小玩具。"""

    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        self.state = ToyState()

    def duel_round(self, action: str) -> str:
        action = action.strip().lower()
        if action not in {"a", "d", "c"}:
            return "输入无效：请选择 a(攻击)/d(防御)/c(充能)。"

        enemy = self.rng.choice(["a", "d", "c"])
        msg = [f"你选择 {action}，敌人选择 {enemy}。"]

        if action == "a":
            if enemy == "c":
                dmg = self.rng.randint(18, 30)
                self.state.coins += 3
                msg.append(f"完美打断！造成 {dmg} 伤害并获得 3 金币。")
            elif enemy == "d":
                dmg = self.rng.randint(3, 8)
                self.state.coins += 1
                msg.append(f"敌人防住了大部分攻击，仅造成 {dmg} 伤害。")
            else:
                dmg = self.rng.randint(10, 16)
                self.state.coins += 2
                msg.append(f"正面交锋！造成 {dmg} 伤害。")
            self.state.energy = max(0, self.state.energy - 8)

        elif action == "d":
            gain = self.rng.randint(4, 10)
            self.state.energy = min(100, self.state.energy + gain)
            if enemy == "a":
                self.state.coins += 2
                msg.append(f"漂亮格挡！回复 {gain} 能量并获得 2 金币。")
            else:
                self.state.coins += 1
                msg.append(f"谨慎应对。回复 {gain} 能量并获得 1 金币。")

        else:  # c
            if self.state.energy >= 92:
                self.state.energy = 100
                self.state.coins += 1
                msg.append("能量过载接近极限！额外获得 1 金币。")
            else:
                boost = self.rng.randint(8, 15)
                self.state.energy = min(100, self.state.energy + boost)
                msg.append(f"你专注充能，能量 +{boost}。")

            if enemy == "a":
                hurt = self.rng.randint(6, 14)
                self.state.hp = max(0, self.state.hp - hurt)
                msg.append(f"充能时被命中！你损失 {hurt} HP。")

        if self.state.energy == 0:
            self.state.hp = max(0, self.state.hp - 5)
            msg.append("你能量枯竭，受到 5 点反噬伤害。")

        msg.append(self.status_line())
        return " ".join(msg)

    def forge_gadget(self) -> str:
        cost = 6
        if self.state.coins < cost:
            return f"金币不足，锻造需要 {cost} 金币。当前 {self.state.coins}。"

        self.state.coins -= cost
        roll = self.rng.random()

        if roll < 0.25:
            self.state.hp = min(120, self.state.hp + 20)
            return "你锻造出【量子甜甜圈】！HP +20。" + self.status_line()
        if roll < 0.5:
            self.state.energy = min(100, self.state.energy + 25)
            return "你锻造出【反重力电池】！能量 +25。" + self.status_line()
        if roll < 0.75:
            self.state.coins += 12
            return "你锻造出【自动印钞机】！金币 +12。" + self.status_line()

        self.state.hp = max(1, self.state.hp - 10)
        return "你锻造出【黑洞口袋】…被吸走 10 HP。" + self.status_line()

    def prophecy(self, topic: str) -> str:
        starts = ["宇宙 AI 判断", "量子骰子显示", "时空旅者透露", "平行世界同步得出"]
        middles = [
            "你应该大胆尝试", "你会遇到意想不到的盟友", "今天适合把复杂问题拆小", "先睡一觉再做决定",
        ]
        ends = [
            "，胜率提升 300%。", "，并记得保留一点幽默感。", "，你的下一步会很稳。", "，别忘了给自己奖励。",
        ]
        topic = topic.strip() or "这个问题"
        return f"{self.rng.choice(starts)}：关于「{topic}」，{self.rng.choice(middles)}{self.rng.choice(ends)}"

    def status_line(self) -> str:
        return f"[HP={self.state.hp} | EN={self.state.energy} | COIN={self.state.coins}]"


def interactive(seed: int | None = None) -> None:
    toy = UltimateToy(seed=seed)
    print(BANNER)
    print("输入指令：duel / forge / oracle / status / help / quit")

    while True:
        cmd = input("\n>>> ").strip()
        if cmd == "quit":
            print("拜拜，愿你的灵感永远满格！")
            return
        if cmd == "status":
            print(toy.status_line())
            continue
        if cmd == "help":
            print(textwrap.dedent(
                """
                duel   进入一回合战斗（后续输入 a/d/c）
                forge  花金币锻造随机道具
                oracle 输入问题，获取宇宙建议
                status 查看当前状态
                quit   退出
                """
            ).strip())
            continue
        if cmd == "duel":
            action = input("选择动作 a(攻击)/d(防御)/c(充能): ")
            print(toy.duel_round(action))
            continue
        if cmd == "forge":
            print(toy.forge_gadget())
            continue
        if cmd == "oracle":
            topic = input("问点什么？")
            print(toy.prophecy(topic))
            continue

        print("未知指令，输入 help 查看可用命令。")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="无敌有趣终极小玩具")
    parser.add_argument("--seed", type=int, default=None, help="随机种子，便于复现")
    parser.add_argument(
        "--mode",
        choices=["interactive", "oracle"],
        default="interactive",
        help="interactive: 交互模式；oracle: 单次预言",
    )
    parser.add_argument("--topic", default="", help="oracle 模式下的问题主题")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    toy = UltimateToy(seed=args.seed)
    if args.mode == "oracle":
        print(toy.prophecy(args.topic))
        return

    interactive(seed=args.seed)


if __name__ == "__main__":
    main()
