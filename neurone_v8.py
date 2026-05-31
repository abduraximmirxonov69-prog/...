"""
╔══════════════════════════════════════════════════════════════╗
║   NEURONE HYBRID AGENT v8.0 - UNIVERSAL AI ASSISTANT        ║
║   Barcha funksiyalar bitta dasturda!                        ║
║   Chat | Kod | Rasm | Video | Tizim | Internet | Musiqa    ║
╚══════════════════════════════════════════════════════════════╝
"""

import customtkinter as ctk
import os
import sys
import threading
import subprocess
import json
import webbrowser
import shutil
import platform
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    os.system("pip install requests")
    import requests

try:
    import urllib.request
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


# ══════════════════ API SOZLAMALARI ══════════════════
FREEMODEL_KEY = "fe_oa_5ae4caad07f3b689ecd3db4829d790c198466fc48837d14a"
FREEMODEL_BASE = "https://freemodel.dev"
MODEL_NAME = "claude-t0"

ctk.set_appearance_mode("Dark")

# ══════════════════ YORDAMCHI FUNKSIYALAR ══════════════════

def get_system_info():
    """Tizim haqida ma'lumot olish"""
    info = {
        "os": platform.system(),
        "os_version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "python": platform.python_version(),
    }
    return info

def search_internet(query):
    """Internetdan ma'lumot qidirish"""
    try:
        url = f"https://api.duckduckgo.com/?q={query}&format=json&no_html=1"
        response = requests.get(url, timeout=10)
        data = response.json()
        results = []
        if data.get("Abstract"):
            results.append(data["Abstract"])
        if data.get("RelatedTopics"):
            for topic in data["RelatedTopics"][:5]:
                if isinstance(topic, dict) and topic.get("Text"):
                    results.append(topic["Text"])
        if not results:
            return f"'{query}' bo'yicha qidiruv natijalari topildi. Batafsil: https://duckduckgo.com/?q={query.replace(' ', '+')}"
        return "\n".join(results[:5])
    except:
        return f"Internet qidiruvda xatolik. Brauzerda qidiring: https://duckduckgo.com/?q={query.replace(' ', '+')}"


def generate_code(prompt, language="python"):
    """Kod generatsiya qilish"""
    try:
        headers = {
            "Authorization": f"Bearer {FREEMODEL_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": MODEL_NAME,
            "messages": [
                {"role": "system", "content": f"Sen professional dasturchi. {language} tilida kod yoz. Faqat kod qaytar, izoh berma."},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 4000
        }
        response = requests.post(f"{FREEMODEL_BASE}/v1/chat/completions", headers=headers, json=payload, timeout=60)
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Kod generatsiyada xatolik: {e}"

def execute_system_command(command):
    """Tizim buyrug'ini bajarish"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
        output = result.stdout if result.stdout else result.stderr
        return output if output else "Buyruq bajarildi ✓"
    except subprocess.TimeoutExpired:
        return "Buyruq vaqti tugadi (30s)"
    except Exception as e:
        return f"Xatolik: {e}"

def open_application(app_name):
    """Ilovani ochish"""
    system = platform.system()
    app_map = {
        "notepad": "notepad.exe",
        "bloknot": "notepad.exe",
        "calculator": "calc.exe",
        "kalkulyator": "calc.exe",
        "chrome": "chrome",
        "firefox": "firefox",
        "explorer": "explorer.exe",
        "fayl": "explorer.exe",
        "cmd": "cmd.exe",
        "terminal": "cmd.exe",
        "paint": "mspaint.exe",
    }
    
    cmd = app_map.get(app_name.lower(), app_name)
    try:
        if system == "Windows":
            os.startfile(cmd) if ".exe" in cmd else subprocess.Popen(cmd, shell=True)
        elif system == "Linux":
            subprocess.Popen(cmd, shell=True)
        elif system == "Darwin":
            subprocess.Popen(["open", "-a", cmd])
        return f"'{app_name}' ochildi ✓"
    except:
        return f"'{app_name}' ochishda xatolik"


# ══════════════════ ASOSIY DASTUR KLASSI ══════════════════

class NeuroneApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("⚡ NEURONE v8.0 — Universal Hybrid AI Agent")
        self.geometry("1200x750")
        self.minsize(1000, 600)
        self.configure(fg_color=BG_COLOR)

        # Holat o'zgaruvchilari
        self.balance = 100.00
        self.current_mode = "chat"
        self.chat_history = []
        self.is_processing = False

        # Grid sozlash
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._create_sidebar()
        self._create_main_area()
        self._show_welcome()

    def _create_sidebar(self):
        """Chap panel - navigatsiya"""
        self.sidebar = ctk.CTkFrame(self, width=240, fg_color=PANEL_COLOR, corner_radius=0, border_width=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Logo
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo_frame.pack(fill="x", padx=15, pady=(20, 5))
        
        ctk.CTkLabel(logo_frame, text="⚡ NEURONE", font=ctk.CTkFont(size=24, weight="bold"), text_color=NEON_CYAN).pack(anchor="w")
        ctk.CTkLabel(logo_frame, text="Universal AI Agent v8.0", font=ctk.CTkFont(size=11), text_color=DIM_TEXT).pack(anchor="w")

        # Ajratuvchi chiziq
        ctk.CTkFrame(self.sidebar, height=1, fg_color=BORDER_COLOR).pack(fill="x", padx=15, pady=15)

        # Balans
        self.balance_frame = ctk.CTkFrame(self.sidebar, fg_color="#1A1D30", corner_radius=10)
        self.balance_frame.pack(fill="x", padx=15, pady=(0, 15))
        self.balance_label = ctk.CTkLabel(self.balance_frame, text=f"💰 Balans: ${self.balance:.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color=NEON_GREEN)
        self.balance_label.pack(pady=10)


        # Navigatsiya tugmalari
        self.nav_buttons = {}
        nav_items = [
            ("💬  Chat AI", "chat", NEON_CYAN),
            ("💻  Kod Yozish", "code", NEON_PURPLE),
            ("🎨  Rasm Yaratish", "image", NEON_PINK),
            ("🎬  Video Yaratish", "video", NEON_ORANGE),
            ("🌐  Internet Qidiruv", "search", NEON_CYAN),
            ("🖥️  Tizim Boshqaruv", "system", NEON_GREEN),
            ("🎵  Musiqa/Media", "music", NEON_PINK),
            ("🎮  O'yin Modlar", "gaming", NEON_ORANGE),
            ("📁  Fayl Manager", "files", NEON_CYAN),
        ]

        for text, mode, color in nav_items:
            btn = ctk.CTkButton(
                self.sidebar, text=text, font=ctk.CTkFont(size=13),
                fg_color="transparent", hover_color=HOVER_COLOR,
                text_color=TEXT_WHITE, anchor="w", height=38,
                corner_radius=8,
                command=lambda m=mode: self._switch_mode(m)
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.nav_buttons[mode] = btn

        # Active mode ko'rsatish
        self._highlight_nav("chat")

        # Status
        self.status_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.status_frame.pack(side="bottom", fill="x", padx=15, pady=15)
        self.status_indicator = ctk.CTkLabel(self.status_frame, text="● ONLINE — Barcha tizimlar tayyor", font=ctk.CTkFont(size=10), text_color=NEON_GREEN)
        self.status_indicator.pack(anchor="w")

    def _highlight_nav(self, active_mode):
        """Aktiv tugmani belgilash"""
        for mode, btn in self.nav_buttons.items():
            if mode == active_mode:
                btn.configure(fg_color="#1E2040", border_width=0)
            else:
                btn.configure(fg_color="transparent")


    def _create_main_area(self):
        """O'ng asosiy panel"""
        self.main_frame = ctk.CTkFrame(self, fg_color=BG_COLOR, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=(0, 0), pady=0)
        self.main_frame.grid_rowconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Yuqori panel - rejim nomi
        self.header = ctk.CTkFrame(self.main_frame, height=50, fg_color=PANEL_COLOR, corner_radius=0)
        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_propagate(False)
        self.header_label = ctk.CTkLabel(self.header, text="💬 AI CHAT — Neyronaga savol bering", font=ctk.CTkFont(size=15, weight="bold"), text_color=TEXT_WHITE)
        self.header_label.pack(side="left", padx=20, pady=10)

        # Chat display
        self.chat_frame = ctk.CTkFrame(self.main_frame, fg_color=BG_COLOR)
        self.chat_frame.grid(row=1, column=0, sticky="nsew", padx=15, pady=10)
        self.chat_frame.grid_rowconfigure(0, weight=1)
        self.chat_frame.grid_columnconfigure(0, weight=1)

        self.chat_display = ctk.CTkTextbox(
            self.chat_frame, font=ctk.CTkFont(family="Consolas", size=13),
            fg_color=CHAT_BG, text_color=TEXT_WHITE, corner_radius=12,
            border_width=1, border_color=BORDER_COLOR, wrap="word"
        )
        self.chat_display.grid(row=0, column=0, sticky="nsew")
        self.chat_display.configure(state="disabled")

        # Input panel
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color=PANEL_COLOR, height=70, corner_radius=0)
        self.input_frame.grid(row=2, column=0, sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)

        self.entry = ctk.CTkEntry(
            self.input_frame, placeholder_text="💡 Buyruq yozing... (rasm chiz, kod yoz, qidir, oч...)",
            fg_color=CHAT_BG, text_color=TEXT_WHITE, border_color=BORDER_COLOR,
            border_width=1, corner_radius=10, height=42,
            font=ctk.CTkFont(size=13)
        )
        self.entry.grid(row=0, column=0, sticky="ew", padx=(15, 10), pady=14)
        self.entry.bind("<Return>", lambda e: self._send())
        self.entry.bind("<FocusIn>", lambda e: self.entry.configure(border_color=NEON_CYAN))
        self.entry.bind("<FocusOut>", lambda e: self.entry.configure(border_color=BORDER_COLOR))

        self.send_btn = ctk.CTkButton(
            self.input_frame, text="⚡ YUBORISH", font=ctk.CTkFont(size=13, weight="bold"),
            fg_color=NEON_PURPLE, hover_color="#9020D0", text_color="white",
            corner_radius=10, width=130, height=42, command=self._send
        )
        self.send_btn.grid(row=0, column=1, padx=(0, 15), pady=14)


    def _show_welcome(self):
        """Salomlashish xabari"""
        welcome = """
╔══════════════════════════════════════════════════════════════════╗
║            ⚡ NEURONE v8.0 — UNIVERSAL AI AGENT ⚡               ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  🚀 Xush kelibsiz! Men sizning universal AI yordamchingizman!   ║
║                                                                  ║
║  📋 IMKONIYATLARIM:                                              ║
║  ────────────────────────────────────────────────────────────    ║
║  💬 Chat AI      — Har qanday savolga javob (ChatGPT kabi)      ║
║  💻 Kod Yozish   — Har qanday tilda kod yaratish (Claude kabi)  ║
║  🎨 Rasm Yaratish — AI bilan rasm chizish (DALL-E kabi)         ║
║  🎬 Video Yaratish — AI video generatsiya (Runway kabi)         ║
║  🌐 Internet     — Har qanday ma'lumotni topish                  ║
║  🖥️ Tizim        — Kompyuterni boshqarish (Alisa kabi)          ║
║  🎵 Musiqa       — Qo'shiq qo'yish, media boshqarish           ║
║  🎮 O'yin Mod    — O'yinlarga mod/hack yaratish                 ║
║  📁 Fayllar      — Fayl yaratish, o'chirish, boshqarish         ║
║                                                                  ║
║  💡 MISOL BUYRUQLAR:                                             ║
║  • "salom" — salomlashish                                        ║
║  • "rasm chiz: kosmik qiz" — rasm yaratish                      ║
║  • "kod yoz: snake game python" — kod yaratish                   ║
║  • "qidir: python tutorial" — internet qidiruv                   ║
║  • "och: chrome" — dastur ochish                                 ║
║  • "tizim: disk info" — tizim ma'lumoti                          ║
║  • "fayl yarat: test.py" — fayl yaratish                         ║
║  • "musiqa: lofi hip hop" — YouTube'dan musiqa                   ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""
        self._append_bot(welcome)

    def _switch_mode(self, mode):
        """Rejimni almashtirish"""
        self.current_mode = mode
        self._highlight_nav(mode)
        
        headers = {
            "chat": "💬 AI CHAT — Neyronaga savol bering",
            "code": "💻 KOD YOZISH — Har qanday tilda kod yarating",
            "image": "🎨 RASM YARATISH — AI Art Generator",
            "video": "🎬 VIDEO YARATISH — AI Video Generator",
            "search": "🌐 INTERNET QIDIRUV — Dunyo ma'lumotlarini toping",
            "system": "🖥️ TIZIM BOSHQARUV — Kompyuter nazorati",
            "music": "🎵 MUSIQA/MEDIA — Qo'shiq va video",
            "gaming": "🎮 O'YIN MODLAR — Mod va hack yaratish",
            "files": "📁 FAYL MANAGER — Fayllarni boshqaring",
        }
        self.header_label.configure(text=headers.get(mode, ""))
        
        hints = {
            "chat": "Har qanday savol yozing...",
            "code": "Masalan: 'snake game python' yoki 'website html css'",
            "image": "Masalan: 'kosmik qiz anime style' yoki 'sunset mountain'",
            "video": "Masalan: 'robot dancing in city'",
            "search": "Masalan: 'python o'rganish' yoki 'AI yangiliklar'",
            "system": "Masalan: 'och chrome' yoki 'disk info' yoki 'ip address'",
            "music": "Masalan: 'lofi hip hop' yoki 'Billie Eilish'",
            "gaming": "Masalan: 'minecraft speed hack' yoki 'gta v money mod'",
            "files": "Masalan: 'yarat test.py' yoki 'ko'rsat C:/Users'",
        }
        self.entry.configure(placeholder_text=f"💡 {hints.get(mode, 'Buyruq yozing...')}")


    def _append_bot(self, text):
        """Bot xabarini qo'shish"""
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", f"{text}\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def _append_user(self, text):
        """Foydalanuvchi xabarini qo'shish"""
        self.chat_display.configure(state="normal")
        timestamp = datetime.now().strftime("%H:%M")
        self.chat_display.insert("end", f"\n┌─ 🧑 Siz [{timestamp}]\n│  {text}\n└─────────────────────────────\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def _append_response(self, text, emoji="🤖"):
        """Javob qo'shish"""
        self.chat_display.configure(state="normal")
        timestamp = datetime.now().strftime("%H:%M")
        self.chat_display.insert("end", f"\n┌─ {emoji} Neurone [{timestamp}]\n│\n")
        for line in text.split("\n"):
            self.chat_display.insert("end", f"│  {line}\n")
        self.chat_display.insert("end", f"│\n└─────────────────────────────\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def _send(self):
        """Xabar yuborish"""
        text = self.entry.get().strip()
        if not text or self.is_processing:
            return
        
        self.entry.delete(0, "end")
        self._append_user(text)
        self.is_processing = True
        self.send_btn.configure(text="⏳ ...", state="disabled")
        
        threading.Thread(target=self._process, args=(text,), daemon=True).start()


    def _process(self, text):
        """Asosiy ishlov berish"""
        try:
            text_lower = text.lower().strip()
            mode = self.current_mode

            # ═══ AUTO-DETECT MODE ═══
            # Rasm yaratish
            if any(k in text_lower for k in ["rasm", "chiz", "draw", "нарисуй", "art", "picture"]) or mode == "image":
                self._handle_image(text)
                return

            # Kod yozish  
            if any(k in text_lower for k in ["kod yoz", "code", "yozib ber", "создай", "dastur"]) or mode == "code":
                self._handle_code(text)
                return

            # Internet qidiruv
            if any(k in text_lower for k in ["qidir", "search", "internet", "найди", "top"]) or mode == "search":
                self._handle_search(text)
                return

            # Tizim boshqaruvi
            if any(k in text_lower for k in ["och", "open", "tizim", "system", "запусти", "disk", "ip"]) or mode == "system":
                self._handle_system(text)
                return

            # Musiqa
            if any(k in text_lower for k in ["musiqa", "music", "qo'shiq", "song", "play", "youtube"]) or mode == "music":
                self._handle_music(text)
                return

            # Video
            if any(k in text_lower for k in ["video", "видео", "clip", "animate"]) or mode == "video":
                self._handle_video(text)
                return

            # O'yin mod
            if any(k in text_lower for k in ["mod", "hack", "cheat", "game", "o'yin", "minecraft", "gta"]) or mode == "gaming":
                self._handle_gaming(text)
                return

            # Fayl boshqaruvi
            if any(k in text_lower for k in ["fayl", "file", "yarat", "create", "o'chir", "delete", "papka"]) or mode == "files":
                self._handle_files(text)
                return

            # Default: AI Chat
            self._handle_chat(text)

        except Exception as e:
            self._append_response(f"❌ Xatolik yuz berdi: {e}", "⚠️")
        finally:
            self.is_processing = False
            self.send_btn.configure(text="⚡ YUBORISH", state="normal")


    # ═══════════════════════════════════════════════════════════
    # 💬 CHAT AI MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_chat(self, text):
        """AI Chat - FreeModel orqali"""
        try:
            # Avval lokal Ollama, keyin FreeModel
            reply = self._call_freemodel_chat(text)
            self._append_response(reply, "💬")
        except:
            # Fallback - oddiy javoblar
            reply = self._smart_local_reply(text)
            self._append_response(reply, "💬")

    def _call_freemodel_chat(self, prompt):
        """FreeModel API orqali chat"""
        headers = {
            "Authorization": f"Bearer {FREEMODEL_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": MODEL_NAME,
            "messages": [
                {"role": "system", "content": """Sen Neurone - universal AI yordamchi. 
Sen juda aqlli, do'stona va foydali sun'iy intellektsan.
Har qanday savolga batafsil va aniq javob berasan.
O'zbek, Rus va Ingliz tillarida gaplasha olasan.
Javoblaringni emoji bilan bezatib ber.
Qisqa va aniq javob ber (3-5 jumla)."""},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 2000,
            "temperature": 0.7
        }
        response = requests.post(f"{FREEMODEL_BASE}/v1/chat/completions", headers=headers, json=payload, timeout=60)
        data = response.json()
        
        if "choices" in data:
            self.balance -= 0.01
            self.balance_label.configure(text=f"💰 Balans: ${self.balance:.2f}")
            return data["choices"][0]["message"]["content"]
        elif "error" in data:
            return f"API xatolik: {data['error'].get('message', 'Noma\'lum xatolik')}"
        else:
            return self._smart_local_reply(prompt)

    def _smart_local_reply(self, text):
        """Lokal aqlli javoblar (API ishlamaganda)"""
        text_lower = text.lower()
        
        greetings = ["salom", "привет", "hello", "hi", "hey", "assalom"]
        if any(g in text_lower for g in greetings):
            return "Salom! 👋 Men Neurone — sizning universal AI yordamchingizman! Qanday yordam bera olaman? 🚀"
        
        if "kim" in text_lower and ("sen" in text_lower or "siz" in text_lower):
            return "Men Neurone v8.0 — Universal AI Agent! 🤖 Kod yozish, rasm chizish, internet qidirish, tizim boshqarish — hammasi menga!"
        
        if "nima qila olasan" in text_lower or "imkoniyat" in text_lower:
            return "💪 Men juda ko'p narsa qila olaman:\n• 💬 Chat — savollarga javob\n• 💻 Kod yozish\n• 🎨 Rasm yaratish\n• 🌐 Internet qidiruv\n• 🖥️ Kompyuter boshqarish\n• 🎵 Musiqa qo'yish\n• 🎮 O'yin modlari"
        
        if "rahmat" in text_lower or "спасибо" in text_lower or "thanks" in text_lower:
            return "Arzimaydi! 🥰 Yana yordam kerak bo'lsa, yozing! ✨"
        
        return f"Men sizning so'rovingizni qabul qildim: '{text}'\n\n💡 Aniqroq buyruq bering yoki chap paneldan rejim tanlang!\n\nMasalan:\n• 'kod yoz: calculator python'\n• 'rasm chiz: anime girl'\n• 'qidir: python darslari'"


    # ═══════════════════════════════════════════════════════════
    # 💻 CODE MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_code(self, text):
        """Kod yaratish"""
        self._append_response("⚙️ Kod generatsiya qilinmoqda...", "💻")
        
        # Tilni aniqlash
        languages = {"python": "python", "js": "javascript", "javascript": "javascript",
                    "html": "html", "css": "css", "java": "java", "c++": "cpp",
                    "c#": "csharp", "rust": "rust", "go": "go", "php": "php"}
        
        detected_lang = "python"
        for lang_key, lang_val in languages.items():
            if lang_key in text.lower():
                detected_lang = lang_val
                break
        
        code = generate_code(text, detected_lang)
        
        # Faylga saqlash
        ext_map = {"python": ".py", "javascript": ".js", "html": ".html", "css": ".css",
                  "java": ".java", "cpp": ".cpp", "csharp": ".cs", "rust": ".rs", "go": ".go", "php": ".php"}
        
        ext = ext_map.get(detected_lang, ".txt")
        filename = f"neurone_code_{int(datetime.now().timestamp())}{ext}"
        
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(code)
            self._append_response(f"✅ Kod tayyor! Fayl saqlandi: {filename}\n\n{'='*50}\n{code}\n{'='*50}", "💻")
        except:
            self._append_response(f"✅ Kod tayyor!\n\n{'='*50}\n{code}\n{'='*50}", "💻")
        
        self.balance -= 0.02
        self.balance_label.configure(text=f"💰 Balans: ${self.balance:.2f}")

    # ═══════════════════════════════════════════════════════════
    # 🎨 IMAGE MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_image(self, text):
        """Rasm yaratish - Pollinations AI"""
        # Prompt tozalash
        clean_prompt = text.lower().replace("rasm", "").replace("chiz", "").replace("yarat", "").replace("draw", "").replace(":", "").strip()
        if not clean_prompt:
            clean_prompt = "beautiful anime girl cosmic background"
        
        self._append_response(f"🎨 Rasm yaratilmoqda: '{clean_prompt}'...\nIltimos kuting (10-30 soniya)...", "🎨")
        
        try:
            formatted = clean_prompt.replace(" ", "%20")
            url = f"https://image.pollinations.ai/prompt/{formatted}?width=1024&height=1024&model=flux&enhance=true&nologo=true"
            
            output_path = f"neurone_art_{int(datetime.now().timestamp())}.png"
            urllib.request.urlretrieve(url, output_path)
            
            self._append_response(f"✅ Rasm tayyor!\n📁 Saqlandi: {os.path.abspath(output_path)}\n🔗 URL: {url}\n\n💡 Rasm avtomatik ochilmoqda...", "🎨")
            
            # Rasmni ochish
            if platform.system() == "Windows":
                os.startfile(output_path)
            elif platform.system() == "Darwin":
                subprocess.run(["open", output_path])
            else:
                subprocess.run(["xdg-open", output_path], capture_output=True)
                
        except Exception as e:
            # Brauzerda ochish
            url = f"https://image.pollinations.ai/prompt/{clean_prompt.replace(' ', '%20')}?width=1024&height=1024"
            self._append_response(f"🔗 Rasmni brauzerda ko'ring:\n{url}\n\n(Xatolik: {e})", "🎨")
            webbrowser.open(url)


    # ═══════════════════════════════════════════════════════════
    # 🎬 VIDEO MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_video(self, text):
        """Video yaratish"""
        clean_prompt = text.lower().replace("video", "").replace("yarat", "").replace(":", "").strip()
        if not clean_prompt:
            clean_prompt = "robot dancing in futuristic city"
        
        self._append_response(f"🎬 Video generatsiya qilinmoqda: '{clean_prompt}'...", "🎬")
        
        try:
            # Pollinations video API
            video_url = f"https://video.pollinations.ai/prompt/{clean_prompt.replace(' ', '%20')}?model=fast-svd"
            self._append_response(f"✅ Video tayyor!\n🔗 Ko'rish uchun link:\n{video_url}\n\n💡 Brauzerda ochilmoqda...", "🎬")
            webbrowser.open(video_url)
        except Exception as e:
            self._append_response(f"❌ Video yaratishda xatolik: {e}\n\n💡 Alternativ: RunwayML.com saytida sinab ko'ring", "🎬")

    # ═══════════════════════════════════════════════════════════
    # 🌐 INTERNET SEARCH MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_search(self, text):
        """Internet qidiruv"""
        query = text.lower().replace("qidir", "").replace("search", "").replace("internet", "").replace(":", "").strip()
        if not query:
            self._append_response("❓ Nima qidirmoqchisiz? Masalan: 'qidir: python tutorial'", "🌐")
            return
        
        self._append_response(f"🔍 Qidirilmoqda: '{query}'...", "🌐")
        
        result = search_internet(query)
        
        # Qo'shimcha brauzer link
        search_url = f"https://duckduckgo.com/?q={query.replace(' ', '+')}"
        
        self._append_response(f"📋 NATIJALAR:\n\n{result}\n\n🔗 Batafsil: {search_url}", "🌐")

    # ═══════════════════════════════════════════════════════════
    # 🖥️ SYSTEM CONTROL MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_system(self, text):
        """Tizim boshqaruvi"""
        text_lower = text.lower()
        
        # Dastur ochish
        if any(k in text_lower for k in ["och", "open", "запусти", "ishga"]):
            app_name = text_lower.replace("och", "").replace("open", "").replace(":", "").replace("запусти", "").strip()
            if app_name:
                result = open_application(app_name)
                self._append_response(result, "🖥️")
            else:
                self._append_response("❓ Qaysi dasturni ochay? Masalan: 'och chrome'", "🖥️")
            return
        
        # Tizim ma'lumoti
        if any(k in text_lower for k in ["info", "ma'lumot", "haqida", "system"]):
            info = get_system_info()
            result = f"""🖥️ TIZIM MA'LUMOTI:
━━━━━━━━━━━━━━━━━━━━━━━
💻 OS: {info['os']} {info['os_version'][:50]}
⚙️ Arxitektura: {info['machine']}
🔧 Protsessor: {info['processor'][:50]}
🐍 Python: {info['python']}
📂 Joriy papka: {os.getcwd()}
💾 Disk: {shutil.disk_usage('/').free // (1024**3)} GB bo'sh
━━━━━━━━━━━━━━━━━━━━━━━"""
            self._append_response(result, "🖥️")
            return
        
        # IP Address
        if "ip" in text_lower:
            try:
                ip = requests.get("https://api.ipify.org", timeout=5).text
                self._append_response(f"🌐 Sizning IP manzilingiz: {ip}", "🖥️")
            except:
                self._append_response("IP olishda xatolik", "🖥️")
            return
        
        # Custom buyruq
        if any(k in text_lower for k in ["cmd", "terminal", "buyruq", "command"]):
            cmd = text.replace("cmd", "").replace("terminal", "").replace("buyruq", "").replace(":", "").strip()
            if cmd:
                result = execute_system_command(cmd)
                self._append_response(f"⚡ Natija:\n{result}", "🖥️")
            else:
                self._append_response("❓ Qanday buyruq? Masalan: 'cmd: dir'", "🖥️")
            return
        
        # Default
        self._append_response("🖥️ Tizim buyruqlari:\n• 'och [dastur]' — dastur ochish\n• 'tizim info' — tizim haqida\n• 'ip' — IP manzil\n• 'cmd: [buyruq]' — terminal buyrug'i", "🖥️")


    # ═══════════════════════════════════════════════════════════
    # 🎵 MUSIC/MEDIA MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_music(self, text):
        """Musiqa va media"""
        query = text.lower().replace("musiqa", "").replace("music", "").replace("qo'shiq", "").replace("play", "").replace(":", "").strip()
        if not query:
            query = "lofi hip hop beats"
        
        # YouTube qidiruv
        youtube_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        
        self._append_response(f"🎵 Musiqa: '{query}'\n\n▶️ YouTube'da ochilmoqda...\n🔗 {youtube_url}\n\n💡 Spotify/Apple Music'da ham qidirishingiz mumkin!", "🎵")
        webbrowser.open(youtube_url)

    # ═══════════════════════════════════════════════════════════
    # 🎮 GAMING MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_gaming(self, text):
        """O'yin modlari va cheatlari"""
        text_lower = text.lower()
        
        self._append_response(f"🎮 O'yin mod so'rovi qabul qilindi: '{text}'\n\nMod/script generatsiya qilinmoqda...", "🎮")
        
        # AI orqali mod kodi yaratish
        game_prompt = f"""O'yin uchun mod/script yoz: {text}
Faqat ishlashga tayyor kod ber. Izoh bilan yoz.
Agar Minecraft bo'lsa - Java/datapack formatda.
Agar GTA bo'lsa - Lua/ASI formatda.
Agar boshqa o'yin bo'lsa - eng mos formatda."""
        
        try:
            code = generate_code(game_prompt, "python")
            filename = f"game_mod_{int(datetime.now().timestamp())}.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(code)
            self._append_response(f"✅ Mod tayyor!\n📁 Saqlandi: {filename}\n\n{'='*40}\n{code[:2000]}\n{'='*40}\n\n⚠️ Ehtiyot: Modlarni faqat single-player'da ishlating!", "🎮")
            self.balance -= 0.02
            self.balance_label.configure(text=f"💰 Balans: ${self.balance:.2f}")
        except Exception as e:
            self._append_response(f"❌ Mod yaratishda xatolik: {e}\n\n💡 'kod yoz' rejimida qayta urinib ko'ring", "🎮")

    # ═══════════════════════════════════════════════════════════
    # 📁 FILE MANAGER MODULE
    # ═══════════════════════════════════════════════════════════
    def _handle_files(self, text):
        """Fayl boshqaruvi"""
        text_lower = text.lower()
        
        # Fayl yaratish
        if any(k in text_lower for k in ["yarat", "create", "yangi"]):
            filename = text.replace("fayl", "").replace("yarat", "").replace("create", "").replace("yangi", "").replace(":", "").strip()
            if not filename:
                filename = f"new_file_{int(datetime.now().timestamp())}.txt"
            try:
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(f"# {filename} - Neurone tomonidan yaratildi\n# {datetime.now()}\n")
                self._append_response(f"✅ Fayl yaratildi: {os.path.abspath(filename)}", "📁")
            except Exception as e:
                self._append_response(f"❌ Fayl yaratishda xatolik: {e}", "📁")
            return
        
        # Papka ko'rish
        if any(k in text_lower for k in ["ko'rsat", "list", "show", "dir"]):
            path = text.replace("ko'rsat", "").replace("list", "").replace("show", "").replace("dir", "").replace(":", "").strip()
            if not path:
                path = "."
            try:
                items = os.listdir(path)
                result = f"📂 Papka: {os.path.abspath(path)}\n{'━'*40}\n"
                for item in sorted(items)[:30]:
                    full_path = os.path.join(path, item)
                    if os.path.isdir(full_path):
                        result += f"📁 {item}/\n"
                    else:
                        size = os.path.getsize(full_path)
                        result += f"📄 {item} ({size} bytes)\n"
                if len(items) > 30:
                    result += f"\n... va yana {len(items)-30} ta fayl"
                self._append_response(result, "📁")
            except Exception as e:
                self._append_response(f"❌ Xatolik: {e}", "📁")
            return
        
        # O'chirish
        if any(k in text_lower for k in ["o'chir", "delete", "remove"]):
            filename = text.replace("o'chir", "").replace("delete", "").replace("remove", "").replace("fayl", "").replace(":", "").strip()
            if filename and os.path.exists(filename):
                os.remove(filename)
                self._append_response(f"🗑️ O'chirildi: {filename}", "📁")
            else:
                self._append_response(f"❌ Fayl topilmadi: {filename}", "📁")
            return
        
        self._append_response("📁 Fayl buyruqlari:\n• 'fayl yarat: nom.txt' — yangi fayl\n• 'ko'rsat' — papka ichini ko'rish\n• 'o'chir: nom.txt' — faylni o'chirish", "📁")



# ═══════════════════════════════════════════════════════════
# 🚀 DASTURNI ISHGA TUSHURISH
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════╗
    ║   ⚡ NEURONE v8.0 ishga tushmoqda...     ║
    ║   Universal AI Agent yuklandi!           ║
    ╚══════════════════════════════════════════╝
    """)
    
    app = NeuroneApp()
    app.mainloop()
