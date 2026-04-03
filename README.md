# 基于 Pygame 的躲避类游戏设计与实现

> 游戏显示名：**躲避方块**  
> 仓库名：`pygame-dodge-game`

## 一、项目简介

本项目使用 **Python + Pygame** 开发一款 2D 休闲躲避类游戏《躲避方块》。  
玩家通过方向键（或 WASD）控制角色移动，躲避不断下落的障碍物，存活时间越长得分越高。

该项目适合作为 Python 课程设计/实践项目，涵盖了游戏循环、事件处理、碰撞检测、状态机、文件读写、音效播放等基础内容。

---

## 二、功能特性

- [x] 开始界面（按 **空格** 开始）
- [x] 玩家移动（方向键 / WASD）
- [x] 障碍物定时生成与下落
- [x] 分数统计与难度递增
- [x] 碰撞检测（碰撞后游戏结束）
- [x] 结束界面（按 **R** 重新开始）
- [x] 暂停功能（按 **P** 暂停/继续）
- [x] 最高分保存（`highscore.txt` 文件读写）
- [x] 背景音乐与碰撞音效
- [x] 图片素材替换（无素材时自动回退为矩形绘制）

---

## 三、开发环境

- Python 3.8 及以上（推荐 3.10+）
- Pygame 2.x
- IDE：PyCharm（可选）

---

## 四、项目结构

```text
pygame-dodge-game/
├─ main.py
├─ game.py
├─ settings.py
├─ highscore.txt
└─ assets/
   ├─ images/
   │  ├─ background.png
   │  ├─ player.png
   │  └─ enemy.png
   └─ sounds/
      ├─ bgm.mp3
      └─ hit.wav

---

##五、安装与运行
1）克隆仓库
BASH
git clone https://gitee.com/你的用户名/pygame-dodge-game.git
cd pygame-dodge-game
2）安装依赖
BASH
pip install pygame
3）运行项目
BASH
python main.py
如果你使用的是 PyCharm：右键 main.py → Run 'main' 即可。

---

## 六、操作说明

- **开始界面**
  - 点击 **“开始游戏”** 按钮进入游戏
  - （可选）按 `Space` 也可开始

- **游戏进行中**
  - 使用 **方向键 / WASD** 控制角色移动
  - 点击右上角 **“暂停”** 按钮进入暂停状态

- **暂停状态**
  - 点击 **“继续游戏”** 按钮恢复游戏

- **游戏结束**
  - 点击 **“重新开始”** 按钮开始新一局

- **退出游戏**
  - 点击窗口关闭按钮（`X`）或按 `Esc`








