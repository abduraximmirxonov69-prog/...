"""
╔══════════════════════════════════════════════════════════════╗
║   NEURONE v8.0 — UNIVERSAL AI AGENT (OFFLINE)               ║
║   API KEY KERAK EMAS! O'zi mustaqil ishlaydi!               ║
║   Chat | Kod | Rasm | Video | Tizim | Internet | Musiqa    ║
╚══════════════════════════════════════════════════════════════╝
"""

import customtkinter as ctk
import os
import sys
import threading
import subprocess
import webbrowser
import shutil
import platform
import random
import re
import json
import math
from datetime import datetime
from pathlib import Path

try:
    import urllib.request
    import urllib.parse
except:
    pass

# ══════════════════ RANGLAR VA DIZAYN ══════════════════
BG_COLOR = "#0A0B12"
PANEL_COLOR = "#12141F"
CHAT_BG = "#161828"
NEON_PURPLE = "#B026FF"
NEON_CYAN = "#00E5FF"
NEON_GREEN = "#00FF88"
NEON_PINK = "#FF2D9B"
NEON_ORANGE = "#FF6B35"
TEXT_WHITE = "#F0F0FF"
DIM_TEXT = "#7A7E99"
BORDER_COLOR = "#252840"
HOVER_COLOR = "#1E2038"

ctk.set_appearance_mode("Dark")



# ══════════════════════════════════════════════════════════════
# 🧠 OFFLINE AI ENGINE — O'zi javob beradi, API kerak emas!
# ══════════════════════════════════════════════════════════════

class OfflineAI:
    """API keysiz ishlaydigan aqlli javob tizimi"""
    
    def __init__(self):
        self.memory = {}
        self.math_keywords = ["hisob", "nech", "qanch", "+", "-", "*", "/", "=",
                             "сколько", "посчитай", "calculate", "math"]
        
        # Bilimlar bazasi
        self.knowledge = {
            "python": "Python — yuqori darajali, interpretatsiya qilinadigan dasturlash tili. Guido van Rossum tomonidan 1991-yilda yaratilgan. Web, AI, Data Science, avtomatlashtirish uchun ishlatiladi.",
            "javascript": "JavaScript — web dasturlash tili. Brendan Eich tomonidan 1995-yilda yaratilgan. Frontend (React, Vue) va Backend (Node.js) uchun ishlatiladi.",
            "html": "HTML — Hypertext Markup Language. Web sahifalar strukturasini yaratish uchun ishlatiladi. Tim Berners-Lee tomonidan 1993-yilda yaratilgan.",
            "css": "CSS — Cascading Style Sheets. Web sahifalarni bezash va dizayn qilish uchun ishlatiladi.",
            "java": "Java — kuchli, platformadan mustaqil dasturlash tili. James Gosling tomonidan 1995-yilda yaratilgan. Android, Enterprise ilovalar uchun.",
            "c++": "C++ — tezkor, past darajali dasturlash tili. O'yinlar, OS, drayverlar yaratish uchun. Bjarne Stroustrup tomonidan 1985-yilda yaratilgan.",
            "rust": "Rust — xavfsiz va tezkor tizim dasturlash tili. Mozilla tomonidan yaratilgan. Memory safety kafolati bor.",
            "ai": "AI (Sun'iy Intellekt) — mashinalarning inson kabi fikrlash qobiliyati. Machine Learning, Deep Learning, NLP — asosiy yo'nalishlari.",
            "linux": "Linux — bepul ochiq kodli operatsion tizim. Linus Torvalds tomonidan 1991-yilda yaratilgan. Serverlar, Android asosi.",
            "windows": "Windows — Microsoft kompaniyasining operatsion tizimi. 1985-yildan beri mavjud. Eng ko'p ishlatiladigan desktop OS.",
            "android": "Android — Google tomonidan ishlab chiqilgan mobil OS. Linux kerneli asosida. Dunyodagi eng mashhur mobil tizim.",
            "ios": "iOS — Apple kompaniyasining mobil operatsion tizimi. iPhone va iPad uchun yaratilgan.",
            "react": "React — Facebook tomonidan yaratilgan JavaScript kutubxonasi. UI komponentlar yaratish uchun. Virtual DOM texnologiyasi.",
            "django": "Django — Python web framework. 'Batteries included' prinsipi. Instagram, Pinterest ishlatadi.",
            "git": "Git — versiya boshqaruv tizimi. Linus Torvalds yaratgan. Kod tarixini saqlash va jamoaviy ishlash uchun.",
            "docker": "Docker — konteynerlashtirish platformasi. Dasturlarni izolyatsiyalangan muhitda ishga tushirish uchun.",
            "database": "Database — ma'lumotlar bazasi. MySQL, PostgreSQL, MongoDB — mashhur turlar. Ma'lumotlarni saqlash va boshqarish uchun.",
            "api": "API — Application Programming Interface. Dasturlar orasidagi aloqa protokoli. REST va GraphQL — mashhur turlari.",
            "machine learning": "Machine Learning — mashinani o'rgatish. Ma'lumotlardan naqshlar topadi. Supervised, Unsupervised, Reinforcement — asosiy turlari.",
            "blockchain": "Blockchain — tarqatilgan reester texnologiyasi. Bitcoin va kripto valyutalar asosi. Xavfsiz va shaffof tranzaksiyalar.",
            "cloud": "Cloud Computing — bulutli hisoblash. AWS, Azure, GCP — katta provayderlar. Serverlarni ijaraga olish.",
        }
        
        # Salomlashish javoblari
        self.greetings = [
            "Salom! 👋 Men Neurone — sizning shaxsiy AI yordamchingiz! Qanday yordam bera olaman?",
            "Assalomu alaykum! 🌟 Neurone tayyor! Nima qilamiz bugun?",
            "Hey! 🚀 Xush kelibsiz! Men har qanday savolingizga javob beraman!",
            "Salom do'stim! ✨ Bugun sizga qanday xizmat qila olaman?",
            "Привет! 👋 Я Нейрона — ваш универсальный помощник! Чем помочь?",
        ]
        
        # Xayrlashuv
        self.goodbyes = [
            "Xayr! 👋 Yana ko'rishguncha! Omad tilayman! 🍀",
            "Ko'rishguncha! ✨ Har doim yordam berishga tayyorman!",
            "Baybay! 🌙 Yaxshi kun/kecha bo'lsin!",
        ]
        
        # Maqtov javoblari
        self.thanks_replies = [
            "Arzimaydi! 😊 Yana yordam kerak bo'lsa — doim shu yerdaman!",
            "Rahmat sizga ham! 🙏 Xizmatdaman!",
            "Barakalla! ✨ Yana savollaringiz bo'lsa yozing!",
        ]


    def chat(self, text):
        """Asosiy AI chat — o'zi javob beradi"""
        text_lower = text.lower().strip()
        
        # Salomlashish
        if any(g in text_lower for g in ["salom", "привет", "hello", "hi", "hey",
                                          "assalom", "здравствуй", "хай"]):
            return random.choice(self.greetings)
        
        # Xayrlashuv
        if any(g in text_lower for g in ["xayr", "пока", "bye", "ko'rishguncha",
                                          "hayr", "baybay"]):
            return random.choice(self.goodbyes)
        
        # Rahmat
        if any(g in text_lower for g in ["rahmat", "спасибо", "thanks", "raxmat",
                                          "sag bo'l", "thank"]):
            return random.choice(self.thanks_replies)
        
        # Kim sen?
        if any(k in text_lower for k in ["kim sen", "kimsan", "кто ты", "who are",
                                          "nima qila olasan", "imkoniyat"]):
            return """🤖 Men NEURONE v8.0 — Universal AI Agent!

💪 Mening imkoniyatlarim:
━━━━━━━━━━━━━━━━━━━━━
💬 Chat — savollaringizga javob beraman
💻 Kod — dastur yozib beraman (Python, JS, HTML, va boshqalar)
🎨 Rasm — AI rasm yarataman
🌐 Internet — brauzerda qidiruv
🖥️ Tizim — kompyuterni boshqaraman
🎵 Musiqa — YouTube'dan qo'shiq
📁 Fayllar — fayl yaratish/o'chirish
🧮 Matematika — hisob-kitob

API key kerak EMAS — men o'zim ishlayman! ⚡"""
        
        # Matematika
        if self._is_math(text_lower):
            return self._solve_math(text)
        
        # Vaqt/sana
        if any(k in text_lower for k in ["soat", "vaqt", "time", "время",
                                          "sana", "date", "bugun", "сегодня"]):
            now = datetime.now()
            return f"🕐 Hozir: {now.strftime('%H:%M:%S')}\n📅 Sana: {now.strftime('%Y-%m-%d, %A')}"
        
        # Ob-havo (offline taxminiy)
        if any(k in text_lower for k in ["ob-havo", "weather", "погода", "havo"]):
            return "🌤️ Ob-havo ma'lumoti uchun internet kerak.\n\n💡 Maslahat: 'qidir: ob-havo Toshkent' deb yozing — brauzerda ochib beraman!"
        
        # Bilimlar bazasidan javob
        for key, value in self.knowledge.items():
            if key in text_lower:
                return f"📚 {value}\n\n💡 Batafsil: 'qidir: {key}' buyrug'i bilan internetda qidiring!"
        
        # Maslahat/tavsiya
        if any(k in text_lower for k in ["maslahat", "tavsiya", "совет", "qanday",
                                          "как", "how to", "o'rgan", "учить"]):
            return self._give_advice(text_lower)
        
        # Hazil
        if any(k in text_lower for k in ["hazil", "анекдот", "joke", "kul", "смешн"]):
            return self._tell_joke()
        
        # Umumiy javob
        return self._general_reply(text)


    def _is_math(self, text):
        """Matematik ifoda borligini tekshirish"""
        # Raqamlar va operatorlar bor-yo'qligini tekshirish
        if re.search(r'\d+\s*[\+\-\*\/\%\^]\s*\d+', text):
            return True
        if any(k in text for k in self.math_keywords):
            return True
        return False
    
    def _solve_math(self, text):
        """Matematik masalalarni yechish"""
        try:
            # Ifodani topish
            expr = re.findall(r'[\d\.\+\-\*\/\(\)\%\s\^]+', text)
            if expr:
                # ^ ni ** ga almashtirish
                expression = max(expr, key=len).replace('^', '**').strip()
                if expression and any(c.isdigit() for c in expression):
                    result = eval(expression)
                    return f"🧮 Hisob:\n{expression} = {result}\n\n✅ Javob: {result}"
            
            # Matn ichidagi raqamlarni topib qo'shish
            numbers = re.findall(r'\d+\.?\d*', text)
            if len(numbers) >= 2:
                nums = [float(n) for n in numbers]
                if "+" in text or "qo'sh" in text.lower() or "плюс" in text.lower():
                    return f"🧮 {nums[0]} + {nums[1]} = {nums[0] + nums[1]}"
                elif "-" in text or "ayr" in text.lower() or "минус" in text.lower():
                    return f"🧮 {nums[0]} - {nums[1]} = {nums[0] - nums[1]}"
                elif "*" in text or "ko'pay" in text.lower() or "умнож" in text.lower():
                    return f"🧮 {nums[0]} × {nums[1]} = {nums[0] * nums[1]}"
                elif "/" in text or "bo'l" in text.lower() or "дел" in text.lower():
                    if nums[1] != 0:
                        return f"🧮 {nums[0]} ÷ {nums[1]} = {nums[0] / nums[1]:.4f}"
                    return "❌ Nolga bo'lish mumkin emas!"
                else:
                    return f"🧮 {nums[0]} + {nums[1]} = {nums[0] + nums[1]}"
            
            return "🧮 Matematik ifodani to'g'ri yozing. Masalan: '25 + 37' yoki '100 * 5'"
        except Exception as e:
            return f"🧮 Hisoblashda xatolik. To'g'ri format: '2 + 2', '10 * 5', '100 / 4'"
    
    def _give_advice(self, text):
        """Maslahat berish"""
        if any(k in text for k in ["python", "dasturlash", "programming", "kod"]):
            return """💡 Dasturlashni o'rganish uchun maslahat:

1️⃣ Python'dan boshlang — eng oson va kuchli til
2️⃣ Har kuni 1 soat mashq qiling
3️⃣ Kichik loyihalar qiling (calculator, game)
4️⃣ YouTube'dan bepul darslar ko'ring
5️⃣ GitHub'da boshqalar kodini o'rganing

📚 Resurslar:
• python.org — rasmiy sayt
• w3schools.com — interaktiv darslar
• freecodecamp.org — bepul kurslar

🔥 'kod yoz: python calculator' deb menga buyruq bering!"""
        
        if any(k in text for k in ["ingliz", "english", "til", "язык"]):
            return """💡 Ingliz tilini o'rganish uchun:

1️⃣ Har kuni 30 daqiqa — Duolingo
2️⃣ Ingliz filmlar subtitrlari bilan ko'ring
3️⃣ Ingliz qo'shiqlar tarjimasini o'rganing
4️⃣ ChatGPT/Neurone bilan inglizcha gaplashing
5️⃣ Kuniga 10 ta yangi so'z yod oling

📱 Ilovalar: Duolingo, Anki, BBC Learning English"""
        
        return """💡 Umumiy maslahatlar:

• Maqsad qo'ying va har kuni uning ustida ishlang
• Kichik qadamlardan boshlang
• Internet — eng katta kutubxona, foydalaning
• Xato qilishdan qo'rqmang — bu o'rganish!
• 'qidir: [mavzu]' buyrug'i bilan internetda qidiring!"""
    
    def _tell_joke(self):
        """Hazil aytish"""
        jokes = [
            "😂 Dasturchi nima uchun ochiq oynada ishlaydi?\n— Chunki tizimda 'bug' ko'p! 🐛",
            "😂 — Salom, men AI man.\n— Isbotla!\n— 2+2=4. Endi senga savol: sen odam ekanligni isbotla! 🤖",
            "😂 Dasturchi uylanmoqchi:\n— Qiz topildimi?\n— Ha, lekin 'requirements.txt' ga mos kelmayapti! 📋",
            "😂 Python va Java bahslashdi:\n— Men tezroqman! — dedi Java.\n— Lekin meni 5 daqiqada o'rganish mumkin! — dedi Python. 🐍",
            "😂 Dasturchi ibodat qiladi:\n— Yo Rabbim, kodimda bug bo'lmasin!\n— Kompilyator: 'Error on line 1' 💀",
            "😂 WiFi yo'qolib qoldi. Oila a'zolari bir-biri bilan gaplashishga majbur bo'ldi.\nXulosa: odam yaxshi ekan! 📶",
        ]
        return random.choice(jokes)
    
    def _general_reply(self, text):
        """Umumiy aqlli javob"""
        replies = [
            f"🤔 '{text}' haqida o'ylayapman...\n\n💡 Bu mavzu bo'yicha:\n• 'qidir: {text}' — internetda qidirish\n• 'kod yoz: {text}' — kod yaratish\n\nYoki aniqroq savol bering! 😊",
            f"📝 Tushundim! '{text}' haqida.\n\nMen quyidagilarni qila olaman:\n• Kod yozish — 'kod yoz: ...'\n• Rasm yaratish — 'rasm: ...'\n• Internet qidiruv — 'qidir: ...'\n• Matematika — '25 + 37'\n\nQaysi biri kerak? 🎯",
            f"💬 Qiziqarli savol! '{text}'\n\nAniqroq buyruq bersangiz yaxshiroq yordam beraman:\n• 💻 'kod yoz: [tavsif]'\n• 🎨 'rasm: [tavsif]'\n• 🌐 'qidir: [so'rov]'\n• 🖥️ 'och: [dastur nomi]'",
        ]
        return random.choice(replies)



# ══════════════════════════════════════════════════════════════
# 💻 OFFLINE CODE GENERATOR — O'zi kod yozadi!
# ══════════════════════════════════════════════════════════════

class OfflineCodeGenerator:
    """API keysiz kod yaratish tizimi"""
    
    def __init__(self):
        self.templates = {
            # ═══ PYTHON TEMPLATES ═══
            "calculator": '''# Calculator — Neurone tomonidan yaratildi
def calculator():
    print("═══ KALKULYATOR ═══")
    while True:
        try:
            expr = input("Ifoda kiriting (chiqish: q): ")
            if expr.lower() == 'q':
                break
            result = eval(expr)
            print(f"  Natija: {result}")
        except:
            print("  Xatolik! To'g'ri ifoda kiriting.")

if __name__ == "__main__":
    calculator()
''',
            "snake": '''# Snake Game — Neurone tomonidan yaratildi
import turtle
import time
import random

delay = 0.1
score = 0

# Oyna
wn = turtle.Screen()
wn.title("Snake Game by Neurone")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)

# Ilon
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Ovqat
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

segments = []

# Score
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write(f"Score: {score}", align="center", font=("Courier", 24, "normal"))

def go_up(): head.direction = "up"
def go_down(): head.direction = "down"
def go_left(): head.direction = "left"
def go_right(): head.direction = "right"

def move():
    if head.direction == "up": head.sety(head.ycor() + 20)
    if head.direction == "down": head.sety(head.ycor() - 20)
    if head.direction == "left": head.setx(head.xcor() - 20)
    if head.direction == "right": head.setx(head.xcor() + 20)

wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

while True:
    wn.update()
    # Chegara tekshirish
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        head.goto(0,0); head.direction="stop"
        for seg in segments: seg.goto(1000,1000)
        segments.clear(); score=0
        pen.clear(); pen.write(f"Score: {score}", align="center", font=("Courier",24,"normal"))
    
    # Ovqat yeyish
    if head.distance(food) < 20:
        x=random.randint(-280,280); y=random.randint(-280,280)
        food.goto(x,y); score+=10
        pen.clear(); pen.write(f"Score: {score}", align="center", font=("Courier",24,"normal"))
        seg=turtle.Turtle(); seg.speed(0); seg.shape("square"); seg.color("green"); seg.penup()
        segments.append(seg)
    
    for i in range(len(segments)-1, 0, -1):
        segments[i].goto(segments[i-1].xcor(), segments[i-1].ycor())
    if segments: segments[0].goto(head.xcor(), head.ycor())
    
    move()
    time.sleep(delay)
''',
            "web": '''<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Neurone Web</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #0a0b12, #1a1c2a);
            color: #f0f0ff; min-height: 100vh;
            display: flex; align-items: center; justify-content: center;
        }
        .container {
            text-align: center; padding: 40px;
            background: rgba(18,20,31,0.9);
            border-radius: 20px; border: 1px solid #252840;
            box-shadow: 0 0 30px rgba(176,38,255,0.2);
        }
        h1 { color: #00e5ff; font-size: 2.5em; margin-bottom: 10px; }
        p { color: #7a7e99; font-size: 1.1em; margin-bottom: 20px; }
        .btn {
            background: linear-gradient(45deg, #b026ff, #00e5ff);
            border: none; color: white; padding: 12px 30px;
            border-radius: 25px; font-size: 1em; cursor: pointer;
            transition: transform 0.3s;
        }
        .btn:hover { transform: scale(1.05); }
    </style>
</head>
<body>
    <div class="container">
        <h1>⚡ Neurone Web</h1>
        <p>Universal AI Agent — Web Version</p>
        <button class="btn" onclick="alert('Salom! Men Neurone!')">Bosing!</button>
    </div>
</body>
</html>
''',
            "telegram bot": '''# Telegram Bot — Neurone tomonidan yaratildi
# pip install python-telegram-bot
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "YOUR_BOT_TOKEN_HERE"

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salom! Men Neurone Bot! 🤖\\nMenga xabar yozing!")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"Siz yozdingiz: {text}\\n\\n🤖 Javob: Men hali o'rganmoqdaman!")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    print("Bot ishga tushdi!")
    app.run_polling()

if __name__ == "__main__":
    main()
''',
            "password generator": '''# Password Generator — Neurone tomonidan yaratildi
import random
import string

def generate_password(length=16):
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def check_strength(password):
    score = 0
    if len(password) >= 8: score += 1
    if len(password) >= 12: score += 1
    if any(c.isupper() for c in password): score += 1
    if any(c.islower() for c in password): score += 1
    if any(c.isdigit() for c in password): score += 1
    if any(c in string.punctuation for c in password): score += 1
    
    levels = {0: "Juda zaif", 1: "Zaif", 2: "O\\'rtacha", 
              3: "Yaxshi", 4: "Kuchli", 5: "Juda kuchli", 6: "Mukammal"}
    return levels.get(score, "Noma\\'lum")

if __name__ == "__main__":
    print("═══ PAROL GENERATOR ═══")
    for i in range(5):
        pwd = generate_password()
        strength = check_strength(pwd)
        print(f"  {i+1}. {pwd} [{strength}]")
''',
            "todo": '''# Todo App — Neurone tomonidan yaratildi
import json
import os

DB_FILE = "todos.json"

def load_todos():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(DB_FILE, "w") as f:
        json.dump(todos, f, indent=2)

def show_todos(todos):
    if not todos:
        print("\\n  📋 Hech narsa yo\\'q!")
        return
    print("\\n  📋 VAZIFALAR:")
    for i, t in enumerate(todos, 1):
        status = "✅" if t["done"] else "⬜"
        print(f"  {i}. {status} {t['text']}")

def main():
    todos = load_todos()
    print("═══ TODO APP by Neurone ═══")
    while True:
        show_todos(todos)
        print("\\n  [1]Qo'shish [2]Bajarildi [3]O'chirish [4]Chiqish")
        choice = input("  > ")
        if choice == "1":
            text = input("  Vazifa: ")
            todos.append({"text": text, "done": False})
        elif choice == "2":
            num = int(input("  Raqam: ")) - 1
            if 0 <= num < len(todos): todos[num]["done"] = True
        elif choice == "3":
            num = int(input("  Raqam: ")) - 1
            if 0 <= num < len(todos): todos.pop(num)
        elif choice == "4":
            save_todos(todos); break
        save_todos(todos)

if __name__ == "__main__":
    main()
''',
        }


    def generate(self, prompt, language="python"):
        """Kod generatsiya qilish"""
        prompt_lower = prompt.lower()
        
        # Shablonlardan qidirish
        for key, code in self.templates.items():
            if key in prompt_lower:
                return code
        
        # Til bo'yicha umumiy shablon
        if "html" in prompt_lower or "web" in prompt_lower or "sayt" in prompt_lower:
            return self.templates["web"]
        
        if "bot" in prompt_lower or "telegram" in prompt_lower:
            return self.templates["telegram bot"]
        
        if "game" in prompt_lower or "o'yin" in prompt_lower or "snake" in prompt_lower:
            return self.templates["snake"]
        
        if "parol" in prompt_lower or "password" in prompt_lower:
            return self.templates["password generator"]
        
        if "todo" in prompt_lower or "vazifa" in prompt_lower:
            return self.templates["todo"]
        
        # Umumiy Python shablon
        if language == "python" or "python" in prompt_lower:
            return f'''# {prompt} — Neurone tomonidan yaratildi
# Sana: {datetime.now().strftime("%Y-%m-%d %H:%M")}

def main():
    """
    {prompt}
    """
    print("═══ {prompt.upper()[:40]} ═══")
    print("Dastur ishga tushdi!")
    
    # TODO: Bu yerga asosiy kod yoziladi
    # Neurone sizga asos yaratib berdi!
    
    while True:
        user_input = input("\\n> Buyruq kiriting (q-chiqish): ")
        if user_input.lower() == 'q':
            print("Dastur tugatildi!")
            break
        print(f"  Qabul qilindi: {{user_input}}")

if __name__ == "__main__":
    main()
'''
        
        if language == "javascript" or "js" in prompt_lower:
            return f'''// {prompt} — Neurone tomonidan yaratildi
// Sana: {datetime.now().strftime("%Y-%m-%d %H:%M")}

console.log("═══ {prompt.upper()[:40]} ═══");

function main() {{
    // TODO: Asosiy kod
    console.log("Dastur ishga tushdi!");
}}

main();
'''
        
        # Default
        return self.templates["calculator"]


# ══════════════════════════════════════════════════════════════
# 🛠️ YORDAMCHI FUNKSIYALAR (API KERAK EMAS)
# ══════════════════════════════════════════════════════════════

def get_system_info():
    """Tizim haqida ma'lumot"""
    return {
        "os": platform.system(),
        "os_version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "python": platform.python_version(),
    }

def execute_command(command):
    """Terminal buyrug'ini bajarish"""
    try:
        result = subprocess.run(
            command, shell=True, capture_output=True,
            text=True, timeout=30
        )
        output = result.stdout if result.stdout else result.stderr
        return output.strip() if output else "✓ Bajarildi"
    except subprocess.TimeoutExpired:
        return "⏱️ Vaqt tugadi (30s)"
    except Exception as e:
        return f"❌ Xatolik: {e}"

def open_application(app_name):
    """Dastur ochish"""
    system = platform.system()
    apps = {
        "notepad": "notepad.exe", "bloknot": "notepad.exe",
        "calculator": "calc.exe", "kalkulyator": "calc.exe",
        "chrome": "chrome", "google": "chrome",
        "firefox": "firefox", "brave": "brave",
        "explorer": "explorer.exe", "fayl": "explorer.exe",
        "cmd": "cmd.exe", "terminal": "cmd.exe",
        "paint": "mspaint.exe", "word": "winword.exe",
        "excel": "excel.exe", "vscode": "code", "code": "code",
        "telegram": "telegram", "discord": "discord",
        "spotify": "spotify", "steam": "steam",
    }
    
    cmd = apps.get(app_name.lower().strip(), app_name)
    try:
        if system == "Windows":
            if ".exe" in cmd:
                os.startfile(cmd)
            else:
                subprocess.Popen(f"start {cmd}", shell=True)
        elif system == "Darwin":
            subprocess.Popen(["open", "-a", cmd])
        else:
            subprocess.Popen(cmd, shell=True)
        return f"✅ '{app_name}' ochildi!"
    except:
        # Qidirib ochish
        try:
            if system == "Windows":
                subprocess.Popen(f"start {cmd}", shell=True)
                return f"✅ '{app_name}' ochilmoqda..."
            return f"❌ '{app_name}' topilmadi. To'g'ri nom kiriting."
        except:
            return f"❌ '{app_name}' ochib bo'lmadi."



# ══════════════════════════════════════════════════════════════
# 🖥️ ASOSIY DASTUR INTERFEYSI
# ══════════════════════════════════════════════════════════════

class NeuroneApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("⚡ NEURONE v8.0 — Universal AI Agent [OFFLINE]")
        self.geometry("1150x700")
        self.minsize(900, 550)
        self.configure(fg_color=BG_COLOR)

        # Tizimlar
        self.ai = OfflineAI()
        self.coder = OfflineCodeGenerator()
        self.current_mode = "chat"
        self.is_processing = False

        # Grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main()
        self._show_welcome()

    # ──────────────────────────────────────────────────
    # SIDEBAR
    # ──────────────────────────────────────────────────
    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=230, fg_color=PANEL_COLOR,
                                     corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Logo
        ctk.CTkLabel(self.sidebar, text="⚡ NEURONE",
                     font=ctk.CTkFont(size=22, weight="bold"),
                     text_color=NEON_CYAN).pack(pady=(20, 2), padx=15, anchor="w")
        ctk.CTkLabel(self.sidebar, text="Universal Agent • OFFLINE",
                     font=ctk.CTkFont(size=10),
                     text_color=DIM_TEXT).pack(padx=15, anchor="w")

        ctk.CTkFrame(self.sidebar, height=1,
                     fg_color=BORDER_COLOR).pack(fill="x", padx=12, pady=12)

        # Nav tugmalari
        self.nav_btns = {}
        modes = [
            ("💬  AI Chat", "chat"),
            ("💻  Kod Yozish", "code"),
            ("🎨  Rasm Yaratish", "image"),
            ("🌐  Internet", "search"),
            ("🖥️  Tizim", "system"),
            ("🎵  Musiqa", "music"),
            ("📁  Fayllar", "files"),
            ("🧮  Kalkulyator", "calc"),
        ]
        for label, mode in modes:
            btn = ctk.CTkButton(
                self.sidebar, text=label,
                font=ctk.CTkFont(size=12),
                fg_color="transparent", hover_color=HOVER_COLOR,
                text_color=TEXT_WHITE, anchor="w",
                height=34, corner_radius=8,
                command=lambda m=mode: self._set_mode(m)
            )
            btn.pack(fill="x", padx=8, pady=2)
            self.nav_btns[mode] = btn

        self._highlight("chat")

        # Status (pastda)
        ctk.CTkLabel(self.sidebar, text="● OFFLINE — API kerak emas!",
                     font=ctk.CTkFont(size=10, weight="bold"),
                     text_color=NEON_GREEN).pack(side="bottom", pady=15, padx=15, anchor="w")
        ctk.CTkLabel(self.sidebar, text="v8.0 | Python " + platform.python_version(),
                     font=ctk.CTkFont(size=9),
                     text_color=DIM_TEXT).pack(side="bottom", padx=15, anchor="w")

    def _highlight(self, active):
        for m, btn in self.nav_btns.items():
            btn.configure(fg_color="#1E2040" if m == active else "transparent")


    # ──────────────────────────────────────────────────
    # MAIN AREA
    # ──────────────────────────────────────────────────
    def _build_main(self):
        self.main = ctk.CTkFrame(self, fg_color=BG_COLOR, corner_radius=0)
        self.main.grid(row=0, column=1, sticky="nsew")
        self.main.grid_rowconfigure(1, weight=1)
        self.main.grid_columnconfigure(0, weight=1)

        # Header
        self.header = ctk.CTkFrame(self.main, height=45, fg_color=PANEL_COLOR,
                                    corner_radius=0)
        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_propagate(False)
        self.header_lbl = ctk.CTkLabel(
            self.header, text="💬 AI CHAT — Savolingizni yozing",
            font=ctk.CTkFont(size=14, weight="bold"), text_color=TEXT_WHITE
        )
        self.header_lbl.pack(side="left", padx=18, pady=10)

        # Chat area
        self.chat = ctk.CTkTextbox(
            self.main, font=ctk.CTkFont(family="Consolas", size=12),
            fg_color=CHAT_BG, text_color=TEXT_WHITE,
            corner_radius=0, wrap="word", border_width=0
        )
        self.chat.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        self.chat.configure(state="disabled")

        # Input frame
        inp_frame = ctk.CTkFrame(self.main, fg_color=PANEL_COLOR, height=60,
                                  corner_radius=0)
        inp_frame.grid(row=2, column=0, sticky="ew")
        inp_frame.grid_columnconfigure(0, weight=1)

        self.entry = ctk.CTkEntry(
            inp_frame,
            placeholder_text="💡 Buyruq yozing... (salom, rasm: kosmik, kod: snake, qidir: AI)",
            fg_color=CHAT_BG, text_color=TEXT_WHITE,
            border_color=BORDER_COLOR, border_width=1,
            corner_radius=10, height=38, font=ctk.CTkFont(size=12)
        )
        self.entry.grid(row=0, column=0, sticky="ew", padx=(12, 8), pady=11)
        self.entry.bind("<Return>", lambda e: self._send())
        self.entry.bind("<FocusIn>",
                        lambda e: self.entry.configure(border_color=NEON_CYAN))
        self.entry.bind("<FocusOut>",
                        lambda e: self.entry.configure(border_color=BORDER_COLOR))

        self.send_btn = ctk.CTkButton(
            inp_frame, text="⚡ YUBORISH",
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color=NEON_PURPLE, hover_color="#9020D0",
            text_color="white", corner_radius=10,
            width=120, height=38, command=self._send
        )
        self.send_btn.grid(row=0, column=1, padx=(0, 12), pady=11)


    # ──────────────────────────────────────────────────
    # CHAT DISPLAY HELPERS
    # ──────────────────────────────────────────────────
    def _print(self, text):
        self.chat.configure(state="normal")
        self.chat.insert("end", text + "\n")
        self.chat.configure(state="disabled")
        self.chat.see("end")

    def _user_msg(self, text):
        t = datetime.now().strftime("%H:%M")
        self._print(f"\n ┌─ 🧑 Siz [{t}]")
        self._print(f" │  {text}")
        self._print(f" └{'─'*40}")

    def _bot_msg(self, text, emoji="🤖"):
        t = datetime.now().strftime("%H:%M")
        self._print(f"\n ┌─ {emoji} Neurone [{t}]")
        self._print(f" │")
        for line in text.split("\n"):
            self._print(f" │  {line}")
        self._print(f" │")
        self._print(f" └{'─'*40}")

    # ──────────────────────────────────────────────────
    # WELCOME
    # ──────────────────────────────────────────────────
    def _show_welcome(self):
        w = """
 ╔═══════════════════════════════════════════════════════════╗
 ║         ⚡ NEURONE v8.0 — UNIVERSAL AI AGENT ⚡          ║
 ║              API KEY KERAK EMAS! OFFLINE!                 ║
 ╠═══════════════════════════════════════════════════════════╣
 ║                                                           ║
 ║  💬 Chat      — "salom", savol bering                    ║
 ║  💻 Kod       — "kod: snake game" yoki "kod: calculator" ║
 ║  🎨 Rasm      — "rasm: anime girl" (Pollinations.ai)    ║
 ║  🌐 Internet  — "qidir: python darslar"                  ║
 ║  🖥️ Tizim     — "och: chrome" yoki "tizim info"          ║
 ║  🎵 Musiqa    — "musiqa: lofi beats"                    ║
 ║  📁 Fayllar   — "fayl yarat: test.py"                   ║
 ║  🧮 Hisob     — "25 * 4 + 10" yoki "100 / 7"           ║
 ║                                                           ║
 ║  💡 Shunchaki yozing — men avtomatik tushunaman!         ║
 ╚═══════════════════════════════════════════════════════════╝
"""
        self._print(w)

    # ──────────────────────────────────────────────────
    # MODE SWITCH
    # ──────────────────────────────────────────────────
    def _set_mode(self, mode):
        self.current_mode = mode
        self._highlight(mode)
        titles = {
            "chat": "💬 AI CHAT — Savolingizni yozing",
            "code": "💻 KOD YOZISH — Dastur yarating",
            "image": "🎨 RASM — AI art yarating",
            "search": "🌐 INTERNET — Qidiruv",
            "system": "🖥️ TIZIM — Kompyuter boshqaruvi",
            "music": "🎵 MUSIQA — Media player",
            "files": "📁 FAYLLAR — Fayl boshqaruvi",
            "calc": "🧮 KALKULYATOR — Hisob-kitob",
        }
        hints = {
            "chat": "💡 Har qanday savol yozing...",
            "code": "💡 Masalan: snake game, calculator, web, telegram bot",
            "image": "💡 Masalan: anime girl, sunset, robot, space",
            "search": "💡 Masalan: python tutorial, AI news",
            "system": "💡 Masalan: och chrome, tizim info, ip, cmd: dir",
            "music": "💡 Masalan: lofi beats, Billie Eilish, uzbek music",
            "files": "💡 Masalan: yarat test.py, ko'rsat, o'chir file.txt",
            "calc": "💡 Masalan: 25 * 4, 100 / 7, 2^10",
        }
        self.header_lbl.configure(text=titles.get(mode, ""))
        self.entry.configure(placeholder_text=hints.get(mode, ""))


    # ──────────────────────────────────────────────────
    # SEND & PROCESS
    # ──────────────────────────────────────────────────
    def _send(self):
        text = self.entry.get().strip()
        if not text or self.is_processing:
            return
        self.entry.delete(0, "end")
        self._user_msg(text)
        self.is_processing = True
        self.send_btn.configure(text="⏳...", state="disabled")
        threading.Thread(target=self._process, args=(text,), daemon=True).start()

    def _process(self, text):
        try:
            t = text.lower().strip()
            mode = self.current_mode

            # ═══ AUTO-DETECT ═══

            # 🎨 Rasm
            if any(k in t for k in ["rasm", "chiz", "draw", "art", "picture",
                                     "нарисуй"]) or mode == "image":
                self._do_image(text)
                return

            # 💻 Kod
            if any(k in t for k in ["kod", "code", "dastur", "yozib ber",
                                     "программ"]) or mode == "code":
                self._do_code(text)
                return

            # 🌐 Internet
            if any(k in t for k in ["qidir", "search", "internet", "найди",
                                     "google"]) or mode == "search":
                self._do_search(text)
                return

            # 🖥️ Tizim
            if any(k in t for k in ["och", "open", "tizim", "system", "запусти",
                                     "ip", "cmd", "terminal"]) or mode == "system":
                self._do_system(text)
                return

            # 🎵 Musiqa
            if any(k in t for k in ["musiqa", "music", "qo'shiq", "song",
                                     "play", "youtube"]) or mode == "music":
                self._do_music(text)
                return

            # 📁 Fayllar
            if any(k in t for k in ["fayl", "file", "papka", "folder",
                                     "yarat", "create"]) or mode == "files":
                self._do_files(text)
                return

            # 🧮 Kalkulyator
            if self.ai._is_math(t) or mode == "calc":
                result = self.ai._solve_math(text)
                self._bot_msg(result, "🧮")
                return

            # 💬 Default: AI Chat
            reply = self.ai.chat(text)
            self._bot_msg(reply, "💬")

        except Exception as e:
            self._bot_msg(f"❌ Xatolik: {e}", "⚠️")
        finally:
            self.is_processing = False
            self.send_btn.configure(text="⚡ YUBORISH", state="normal")


    # ══════════════════════════════════════════════════
    # MODULE HANDLERS
    # ══════════════════════════════════════════════════

    def _do_image(self, text):
        """🎨 Rasm yaratish — Pollinations.ai (bepul, API key kerak emas!)"""
        prompt = text.lower()
        for word in ["rasm", "chiz", "draw", "art", "yarat", "picture", ":"]:
            prompt = prompt.replace(word, "")
        prompt = prompt.strip()
        if not prompt:
            prompt = "beautiful anime girl cosmic neon background"

        self._bot_msg(f"🎨 Rasm yaratilmoqda: '{prompt}'\n⏳ Kutilmoqda (10-30 sek)...", "🎨")

        try:
            encoded = urllib.parse.quote(prompt)
            url = f"https://image.pollinations.ai/prompt/{encoded}?width=1024&height=1024&model=flux&enhance=true&nologo=true"
            
            filename = f"neurone_art_{int(datetime.now().timestamp())}.png"
            urllib.request.urlretrieve(url, filename)
            
            full_path = os.path.abspath(filename)
            self._bot_msg(
                f"✅ Rasm tayyor!\n"
                f"📁 Saqlandi: {full_path}\n"
                f"🔗 URL: {url}\n\n"
                f"💡 Rasm ochilmoqda...", "🎨"
            )
            
            # Ochish
            if platform.system() == "Windows":
                os.startfile(full_path)
            elif platform.system() == "Darwin":
                subprocess.run(["open", full_path])
            else:
                subprocess.Popen(["xdg-open", full_path],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception as e:
            url = f"https://image.pollinations.ai/prompt/{urllib.parse.quote(prompt)}?width=1024&height=1024"
            self._bot_msg(
                f"🔗 Rasmni brauzerda ko'ring:\n{url}\n\n"
                f"(Yuklab olishda xatolik: {e})", "🎨"
            )
            webbrowser.open(url)

    def _do_code(self, text):
        """💻 Kod yaratish — offline generator"""
        prompt = text.lower()
        for word in ["kod", "code", "yoz", "yozib ber", "dastur", ":",
                     "программ", "создай"]:
            prompt = prompt.replace(word, "")
        prompt = prompt.strip()
        if not prompt:
            prompt = "calculator"

        self._bot_msg(f"⚙️ Kod yaratilmoqda: '{prompt}'...", "💻")

        code = self.coder.generate(prompt)

        # Faylga saqlash
        ext = ".py"
        if "html" in prompt or "web" in prompt or "sayt" in prompt:
            ext = ".html"
        elif "js" in prompt or "javascript" in prompt:
            ext = ".js"
        
        filename = f"neurone_code_{int(datetime.now().timestamp())}{ext}"
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(code)
            self._bot_msg(
                f"✅ Kod tayyor! Fayl: {filename}\n\n"
                f"{'═'*50}\n{code}\n{'═'*50}\n\n"
                f"▶️ Ishga tushirish: python {filename}", "💻"
            )
        except:
            self._bot_msg(f"✅ Kod tayyor!\n\n{'═'*50}\n{code}\n{'═'*50}", "💻")

    def _do_search(self, text):
        """🌐 Internet qidiruv — brauzerda ochish"""
        query = text.lower()
        for word in ["qidir", "search", "internet", "найди", "google", ":"]:
            query = query.replace(word, "")
        query = query.strip()
        if not query:
            self._bot_msg("❓ Nima qidirmoqchisiz?\nMasalan: 'qidir: python tutorial'", "🌐")
            return

        # DuckDuckGo API (bepul, key kerak emas)
        self._bot_msg(f"🔍 Qidirilmoqda: '{query}'...", "🌐")
        
        try:
            url = f"https://api.duckduckgo.com/?q={urllib.parse.quote(query)}&format=json&no_html=1"
            req = urllib.request.Request(url, headers={"User-Agent": "Neurone/8.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = json.loads(resp.read().decode())
            
            results = []
            if data.get("Abstract"):
                results.append(f"📖 {data['Abstract']}")
            if data.get("RelatedTopics"):
                for topic in data["RelatedTopics"][:5]:
                    if isinstance(topic, dict) and topic.get("Text"):
                        results.append(f"• {topic['Text'][:150]}")
            
            if results:
                self._bot_msg(
                    f"📋 NATIJALAR: '{query}'\n\n" +
                    "\n\n".join(results) +
                    f"\n\n🔗 Batafsil: https://duckduckgo.com/?q={urllib.parse.quote(query)}",
                    "🌐"
                )
            else:
                search_url = f"https://duckduckgo.com/?q={urllib.parse.quote(query)}"
                self._bot_msg(
                    f"🔗 Brauzerda qidirilmoqda...\n{search_url}", "🌐"
                )
                webbrowser.open(search_url)
        except:
            search_url = f"https://duckduckgo.com/?q={urllib.parse.quote(query)}"
            self._bot_msg(f"🌐 Brauzerda ochilmoqda:\n{search_url}", "🌐")
            webbrowser.open(search_url)


    def _do_system(self, text):
        """🖥️ Tizim boshqaruvi"""
        t = text.lower()

        # Dastur ochish
        if any(k in t for k in ["och", "open", "запусти", "ishga"]):
            app = t
            for word in ["och", "open", "запусти", "ishga", "tushir", ":"]:
                app = app.replace(word, "")
            app = app.strip()
            if app:
                result = open_application(app)
                self._bot_msg(result, "🖥️")
            else:
                self._bot_msg("❓ Qaysi dastur? Masalan: 'och chrome'", "🖥️")
            return

        # Tizim info
        if any(k in t for k in ["info", "ma'lumot", "haqida", "tizim"]):
            info = get_system_info()
            try:
                disk = shutil.disk_usage("/")
                disk_free = disk.free // (1024**3)
                disk_total = disk.total // (1024**3)
            except:
                disk_free = "?"
                disk_total = "?"
            
            self._bot_msg(f"""🖥️ TIZIM MA'LUMOTI:
━━━━━━━━━━━━━━━━━━━━━━━━
💻 OS: {info['os']} {info['os_version'][:60]}
⚙️ Arxitektura: {info['machine']}
🔧 Protsessor: {info['processor'][:50]}
🐍 Python: {info['python']}
📂 Papka: {os.getcwd()}
💾 Disk: {disk_free} GB bo'sh / {disk_total} GB jami
━━━━━━━━━━━━━━━━━━━━━━━━""", "🖥️")
            return

        # IP
        if "ip" in t:
            try:
                req = urllib.request.Request("https://api.ipify.org",
                                            headers={"User-Agent": "Neurone/8.0"})
                with urllib.request.urlopen(req, timeout=5) as resp:
                    ip = resp.read().decode()
                self._bot_msg(f"🌐 Sizning IP: {ip}", "🖥️")
            except:
                self._bot_msg("❌ IP olishda xatolik (internet yo'q?)", "🖥️")
            return

        # CMD buyruq
        if any(k in t for k in ["cmd", "terminal", "buyruq", "command"]):
            cmd = t
            for word in ["cmd", "terminal", "buyruq", "command", ":"]:
                cmd = cmd.replace(word, "")
            cmd = cmd.strip()
            if cmd:
                result = execute_command(cmd)
                self._bot_msg(f"⚡ Terminal:\n$ {cmd}\n\n{result}", "🖥️")
            else:
                self._bot_msg("❓ Buyruq? Masalan: 'cmd: dir'", "🖥️")
            return

        # Yordam
        self._bot_msg("""🖥️ TIZIM BUYRUQLARI:
• 'och [dastur]' — dastur ochish (chrome, notepad, vscode...)
• 'tizim info' — kompyuter haqida
• 'ip' — IP manzil
• 'cmd: [buyruq]' — terminal buyrug'i""", "🖥️")

    def _do_music(self, text):
        """🎵 Musiqa — YouTube orqali"""
        query = text.lower()
        for word in ["musiqa", "music", "qo'shiq", "song", "play", ":"]:
            query = query.replace(word, "")
        query = query.strip()
        if not query:
            query = "lofi hip hop beats to study"

        url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
        self._bot_msg(
            f"🎵 Musiqa: '{query}'\n\n"
            f"▶️ YouTube ochilmoqda...\n"
            f"🔗 {url}", "🎵"
        )
        webbrowser.open(url)

    def _do_files(self, text):
        """📁 Fayl boshqaruvi"""
        t = text.lower()

        # Yaratish
        if any(k in t for k in ["yarat", "create", "yangi"]):
            name = t
            for word in ["fayl", "file", "yarat", "create", "yangi", ":"]:
                name = name.replace(word, "")
            name = name.strip()
            if not name:
                name = f"new_file_{int(datetime.now().timestamp())}.txt"
            try:
                with open(name, "w", encoding="utf-8") as f:
                    f.write(f"# {name}\n# Neurone tomonidan yaratildi: {datetime.now()}\n")
                self._bot_msg(f"✅ Fayl yaratildi: {os.path.abspath(name)}", "📁")
            except Exception as e:
                self._bot_msg(f"❌ Xatolik: {e}", "📁")
            return

        # Ko'rsatish
        if any(k in t for k in ["ko'rsat", "list", "show", "dir", "papka"]):
            path = t
            for word in ["ko'rsat", "list", "show", "dir", "papka", "fayl", ":"]:
                path = path.replace(word, "")
            path = path.strip() or "."
            try:
                items = os.listdir(path)
                result = f"📂 {os.path.abspath(path)}\n{'━'*35}\n"
                for item in sorted(items)[:25]:
                    fp = os.path.join(path, item)
                    if os.path.isdir(fp):
                        result += f"📁 {item}/\n"
                    else:
                        sz = os.path.getsize(fp)
                        result += f"📄 {item} ({sz:,} bytes)\n"
                if len(items) > 25:
                    result += f"\n... +{len(items)-25} ta"
                self._bot_msg(result, "📁")
            except Exception as e:
                self._bot_msg(f"❌ {e}", "📁")
            return

        # O'chirish
        if any(k in t for k in ["o'chir", "delete", "remove"]):
            name = t
            for word in ["o'chir", "delete", "remove", "fayl", "file", ":"]:
                name = name.replace(word, "")
            name = name.strip()
            if name and os.path.exists(name):
                os.remove(name)
                self._bot_msg(f"🗑️ O'chirildi: {name}", "📁")
            else:
                self._bot_msg(f"❌ Topilmadi: '{name}'", "📁")
            return

        self._bot_msg("""📁 FAYL BUYRUQLARI:
• 'fayl yarat: test.py' — yangi fayl
• 'ko'rsat' — joriy papkani ko'rish
• 'o'chir: file.txt' — faylni o'chirish""", "📁")



# ══════════════════════════════════════════════════════════════
# 🚀 ISHGA TUSHIRISH
# ══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════╗
    ║  ⚡ NEURONE v8.0 — Universal AI Agent        ║
    ║  🔒 API KEY KERAK EMAS — OFFLINE ISHLAYDI!   ║
    ║  📦 Faqat: pip install customtkinter         ║
    ╚═══════════════════════════════════════════════╝
    """)
    app = NeuroneApp()
    app.mainloop()
