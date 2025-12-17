#!/usr/bin/env python3
# Agression Controller - STORY + BOSS FIGHT MODE
# Termux / CMD (Best Experience in Termux)

import os, time

# ---------- Utils ----------
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Colors
RED='\033[91m'; YELLOW='\033[93m'; GREEN='\033[92m'; CYAN='\033[96m'
RESET='\033[0m'; BOLD='\033[1m'

# ---------- Termux Effects ----------
def buzz():
    if os.name != 'nt':
        os.system('termux-vibrate -d 70 >/dev/null 2>&1')
        os.system('termux-beep >/dev/null 2>&1')

# ---------- Stories ----------
STORIES = {
    1: {"name": "Office Life", "boss": "Angry Manager 😡"},
    2: {"name": "Breakup", "boss": "Heartbreaker 💔"},
    3: {"name": "Betrayal", "boss": "Backstabber 🐍"},
    4: {"name": "Life Stress", "boss": "Inner Demon 👿"}
}

# ---------- Boss Frames ----------
BOSS_FRAMES = [
    ["   😠   ","  /|\\  ","  / \\  "],
    ["  😡😡  ","  /||\\ ","  /  \\ "],
    [" 😡😡😡 "," /||||\\ "," /    \\ "],
    [" 💢💢💢💢 "," /||||||\\ "," /      \\ "],
    [" 💥💥💥💥💥 "," /XXXXXXXX\\ "," /        \\ "],
]

# ---------- HP Bar ----------
def hp(level):
    return '█'*level + '-'*(5-level)

# ---------- Draw Boss ----------
def draw_boss(name, level):
    clear()
    color = GREEN if level<=1 else YELLOW if level<=3 else RED
    print(CYAN + BOLD + name + RESET)
    print(f"HP: [{hp(level)}]\n")
    for line in BOSS_FRAMES[level]:
        print(' '*10 + color + line + RESET)
    buzz()

# ---------- Story Select ----------
def select_story():
    clear()
    print(BOLD + "Apni story choose karo:" + RESET)
    for k,v in STORIES.items():
        print(f"{k}. {v['name']}")
    return STORIES[int(input('> '))]

# ---------- Boss Fight ----------
def boss_fight(boss_name):
    level = 0
    while level < 5:
        draw_boss(boss_name, level)
        print("Action: hit / abuse")
        act = input('> ').lower()
        if act == 'hit': level += 1
        elif act == 'abuse':
            print(RED + "Dil ka gussa likho:" + RESET)
            if input('> ').strip(): level += 1
        time.sleep(0.4)

    clear()
    print(RED + BOLD + "FINAL BLAST 💥💥💥" + RESET)
    time.sleep(1)
    print(GREEN + "STORY COMPLETE 🎉" + RESET)
    print("Tum jeet gaye – gussa control ho gaya 😌")

# ---------- Main ----------
def main():
    story = select_story()
    boss_fight(story['boss'])

if __name__ == '__main__':
    main()