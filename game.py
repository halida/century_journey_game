#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
百世行 (Century Journey) - A Text Adventure Game
Set in 1990s China
"""

import json
import os
import pickle
from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class Player:
    """Player character stats and attributes"""
    name: str
    age: int = 16
    education: int = 0
    money: int = 0
    reputation: int = 0
    happiness: int = 50
    current_location: str = "village"
    current_chapter: str = "start"

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "education": self.education,
            "money": self.money,
            "reputation": self.reputation,
            "happiness": self.happiness,
            "current_location": self.current_location,
            "current_chapter": self.current_chapter
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


class Game:
    """Main game class"""

    def __init__(self):
        self.player: Optional[Player] = None
        self.story_data = self.load_story_data()
        self.save_file = "savegame.json"

    def load_story_data(self):
        """Load story chapters and choices"""
        try:
            with open("story_data.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            print("错误：找不到故事文件 story_data.json")
            return {}

    def clear_screen(self):
        """Clear the terminal screen"""
        os.system("cls" if os.name == "nt" else "clear")

    def print_header(self):
        """Print game header"""
        self.clear_screen()
        print("=" * 60)
        print(" " * 20 + "百世行 (Century Journey)")
        print("=" * 60)
        if self.player:
            print(f"姓名: {self.player.name} | 年龄: {self.player.age} | 位置: {self.player.current_location}")
            print(f"教育: {self.player.education} | 金钱: {self.player.money} | 声望: {self.player.reputation}")
            print(f"幸福度: {self.player.happiness}%")
        print("=" * 60)

    def start_new_game(self):
        """Start a new game"""
        self.clear_screen()
        print("欢迎来到百世行！")
        print("这是一个关于1990年代中国人生抉择的游戏。")
        print("\n请输入你的名字：")
        name = input("> ").strip()

        if not name:
            name = "无名氏"

        self.player = Player(name=name)
        self.play_chapter("start")

    def load_game(self):
        """Load saved game"""
        try:
            with open(self.save_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.player = Player.from_dict(data["player"])
                print(f"欢迎回来，{self.player.name}！")
                input("按回车键继续...")
                self.play_chapter(self.player.current_chapter)
        except FileNotFoundError:
            print("没有找到存档文件！")
            input("按回车键返回...")
            self.main_menu()
        except Exception as e:
            print(f"加载存档失败：{e}")
            input("按回车键返回...")
            self.main_menu()

    def save_game(self):
        """Save current game state"""
        if self.player:
            data = {
                "player": self.player.to_dict()
            }
            with open(self.save_file, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("游戏已保存！")
            input("按回车键继续...")

    def play_chapter(self, chapter_id):
        """Play a story chapter"""
        chapter = self.story_data.get(chapter_id)
        if not chapter:
            print(f"错误：找不到章节 '{chapter_id}'")
            return

        self.player.current_chapter = chapter_id
        self.print_header()

        # Display story text
        print("\n" + chapter.get("text", ""))
        print()

        # Display choices
        choices = chapter.get("choices", [])
        for i, choice in enumerate(choices):
            print(f"{i + 1}. {choice['text']}")

        if not choices:
            # End of story path
            self.show_ending(chapter.get("ending", "default"))
            return

        # Handle player choice
        choice = self.get_player_choice(len(choices))
        if choice == -1:  # Quit
            return

        selected = choices[choice]
        self.apply_consequences(selected.get("consequences", {}))

        next_chapter = selected.get("next_chapter", "end")
        if next_chapter != "end":
            self.play_chapter(next_chapter)
        else:
            self.show_ending(selected.get("ending", "default"))

    def apply_consequences(self, consequences):
        """Apply the consequences of a choice"""
        for key, value in consequences.items():
            if hasattr(self.player, key):
                current = getattr(self.player, key)
                new_value = current + value
                setattr(self.player, key, max(0, new_value))

        # Age increases with some choices
        if "age_change" in consequences:
            self.player.age += consequences["age_change"]

    def get_player_choice(self, max_choice):
        """Get player's choice"""
        while True:
            print("\n输入选项编号（输入 'save' 保存游戏，'quit' 退出）：")
            choice = input("> ").strip().lower()

            if choice == "save":
                self.save_game()
                continue
            elif choice == "quit":
                return -1

            try:
                choice_num = int(choice)
                if 1 <= choice_num <= max_choice:
                    return choice_num - 1
                else:
                    print(f"请输入 1 到 {max_choice} 之间的数字")
            except ValueError:
                print("无效输入，请输入数字或命令")

    def show_ending(self, ending_type):
        """Show the ending of the game"""
        endings = {
            "villager": "你留在了村里，过着平凡但安稳的生活。虽然没有什么成就，但家庭和睦，邻里友善。",
            "entrepreneur": "你成为了成功的企业家，拥有了自己的公司。财富自由，但岁月不饶人。",
            "scholar": "你成为了知名的学者，为国家的教育事业做出了贡献。桃李满天下。",
            "official": "你成为了地方官员，为人民服务。虽然辛苦，但很有意义。",
            "artist": "你追求艺术梦想，虽然生活清苦，但心灵充实。",
            "default": "你的人生旅程结束了。感谢游戏！\n\n游戏状态："
        }

        self.print_header()
        print(f"\n{endings.get(ending_type, endings['default'])}")

        if ending_type != "default":
            print(f"\n最终状态：")
            print(f"年龄：{self.player.age}")
            print(f"教育程度：{self.player.education}")
            print(f"财富：{self.player.money}")
            print(f"声望：{self.player.reputation}")
            print(f"幸福度：{self.player.happiness}%")

        input("\n按回车键返回主菜单...")

    def main_menu(self):
        """Main game menu"""
        while True:
            self.clear_screen()
            print("=" * 60)
            print(" " * 20 + "百世行 (Century Journey)")
            print("=" * 60)
            print("\n主菜单：")
            print("1. 新游戏 (New Game)")
            print("2. 加载游戏 (Load Game)")
            print("3. 退出 (Exit)")

            choice = input("\n请选择 (1-3): ").strip()

            if choice == "1":
                self.start_new_game()
            elif choice == "2":
                self.load_game()
            elif choice == "3":
                print("\n感谢游玩百世行！再见！")
                break
            else:
                print("无效选择，请重新输入")
                input("按回车键继续...")


def main():
    """Main function"""
    game = Game()
    game.main_menu()


if __name__ == "__main__":
    main()