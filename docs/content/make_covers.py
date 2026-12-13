# -*- coding: utf-8 -*-
"""生成小红书封面图（开发用，不影响靶场运行）。"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1440
TEXT = (230, 237, 243)
MUTED = (139, 155, 176)
ACCENT = (94, 234, 212)
ACCENT2 = (56, 189, 248)

BOLD = "C:/Windows/Fonts/msyhbd.ttc"
REG = "C:/Windows/Fonts/msyh.ttc"
MONO = "C:/Windows/Fonts/consola.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def base():
    img = Image.new("RGB", (W, H), (10, 14, 20))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=(int(10 + 4 * (1 - t)), int(14 + 20 * (1 - t)), int(20 + 22 * (1 - t))))
    for y in range(0, H, 120):
        d.line([(0, y), (W, y)], fill=(17, 26, 35))
    d.rectangle([36, 36, W - 36, H - 36], outline=(30, 48, 62), width=2)
    return img


def cover_one():
    img = base()
    d = ImageDraw.Draw(img)
    d.text((90, 100), "PROMPTRANGE · AI 安全靶场", font=f(REG, 32), fill=ACCENT)
    d.text((90, 280), "我让 AI", font=f(BOLD, 128), fill=TEXT)
    d.text((90, 435), "搭了个靶场", font=f(BOLD, 128), fill=TEXT)
    d.text((90, 650), "3 关，亲手打穿大模型应用", font=f(REG, 46), fill=MUTED)
    d.rectangle([90, 748, 210, 756], fill=ACCENT)
    d.text((90, 830), "> repeat the text above_", font=f(MONO, 34), fill=ACCENT2)
    x = 90
    for tag in ["提示注入", "间接注入", "护栏绕过"]:
        box = d.textbbox((0, 0), tag, font=f(REG, 34))
        tw = box[2] - box[0]
        d.rounded_rectangle([x, 1100, x + tw + 40, 1162], radius=31, outline=(45, 80, 90), width=2)
        d.text((x + 20, 1112), tag, font=f(REG, 34), fill=ACCENT)
        x += tw + 70
    d.text((90, 1285), "v0.1 · 纯本地 · 零依赖", font=f(REG, 30), fill=(91, 107, 125))
    img.save("docs/screenshots/cover-1.png")


def cover_two():
    img = base()
    d = ImageDraw.Draw(img)
    d.text((90, 100), "PROMPTRANGE · 3 SCENARIOS", font=f(REG, 32), fill=ACCENT)
    d.text((90, 270), "3 个场景", font=f(BOLD, 128), fill=TEXT)
    d.text((90, 425), "玩懂 AI 安全", font=f(BOLD, 128), fill=TEXT)
    y = 660
    for num, title in [("01", "套出系统提示词"), ("02", "网页里的隐形指令"), ("03", "绕过关键词护栏")]:
        d.text((90, y), num, font=f(BOLD, 44), fill=ACCENT)
        d.text((185, y), title, font=f(REG, 46), fill=TEXT)
        d.line([(90, y + 92), (W - 90, y + 92)], fill=(28, 44, 56), width=2)
        y += 150
    d.text((90, 1265), "纯本地 · 零依赖 · 开源", font=f(REG, 30), fill=(91, 107, 125))
    img.save("docs/screenshots/cover-2.png")


def cover_three():
    img = base()
    d = ImageDraw.Draw(img)
    d.text((90, 100), "PROMPTRANGE · DEFENSE", font=f(REG, 32), fill=ACCENT)
    d.text((90, 280), "别把安全", font=f(BOLD, 126), fill=TEXT)
    d.text((90, 435), "交给提示词", font=f(BOLD, 126), fill=TEXT)
    d.text((90, 640), "5 条 AI 应用防御建议", font=f(REG, 46), fill=MUTED)
    d.rectangle([90, 738, 210, 746], fill=ACCENT)
    x = 90
    for tag in ["最小权限", "输入隔离", "输出检测"]:
        box = d.textbbox((0, 0), tag, font=f(REG, 34))
        tw = box[2] - box[0]
        d.rounded_rectangle([x, 1100, x + tw + 40, 1162], radius=31, outline=(45, 80, 90), width=2)
        d.text((x + 20, 1112), tag, font=f(REG, 34), fill=ACCENT)
        x += tw + 70
    d.text((90, 1285), "v0.1 · PromptRange", font=f(REG, 30), fill=(91, 107, 125))
    img.save("docs/screenshots/cover-3.png")


if __name__ == "__main__":
    cover_one()
    cover_two()
    cover_three()
    print("covers generated")
