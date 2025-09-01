#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram Daily Reminder Bot - dərhal sınaq mesajı ilə
"""

import time
import schedule
from datetime import date
from telegram import Bot

# =================== CONFIG ===================
BOT_TOKEN = "7877711113:AAF7MvFneN3Y-arx6VVMfqCUl_KahcX0omo"
CHAT_ID   = "6442758865"
SEND_AT   = "19:00"
START_DATE = "2025-09-01"
# ==============================================

bot = Bot(token=BOT_TOKEN)

# 16-week plan
WEEKLY_PLAN = [
    {"week": 1,  "topic": "HTML əsasları",                        "task": "CV sayt (yalnız HTML)"},
    {"week": 2,  "topic": "CSS əsasları: box model, flex, grid",  "task": "CV saytını CSS ilə stil et"},
    {"week": 3,  "topic": "Bootstrap: grid, komponentlər",        "task": "Bootstrap ilə blog şablonu"},
    {"week": 4,  "topic": "JS: əsaslar (dəyişən, funksiya)",      "task": "Sadə kalkulyator"},
    {"week": 5,  "topic": "JS: massivlər, obyektlər, dövrlər",    "task": "Todo List (v1)"},
    {"week": 6,  "topic": "DOM & Eventlər, localStorage",         "task": "Todo List (v2) – yaddaşla"},
    {"week": 7,  "topic": "React: komponent, props, state",       "task": "Counter app"},
    {"week": 8,  "topic": "React: hook-lar (useState/useEffect)", "task": "Weather App (API ilə)"},
    {"week": 9,  "topic": "React Router & Formlar",               "task": "Mini Blog frontend"},
    {"week":10,  "topic": "ASP.NET Core: MVC əsasları",           "task": "Hello World web app"},
    {"week":11,  "topic": "Entity Framework (CRUD)",              "task": "Book API – CRUD"},
    {"week":12,  "topic": "REST API & Postman testləri",          "task": "Book API-ni test et"},
    {"week":13,  "topic": "React + API inteqrasiyası",            "task": "Frontend-i Book API-yə bağla"},
    {"week":14,  "topic": "ASP.NET Identity – Auth",              "task": "Login/Register sistemi"},
    {"week":15,  "topic": "Fullstack layihəyə hazırlıq",          "task": "Layihə ideyası & skop"},
    {"week":16,  "topic": "Final Project (CRUD + Auth + API)",    "task": "Task Management System"},
]

def parse_date(yyyy_mm_dd: str) -> date:
    y, m, d = map(int, yyyy_mm_dd.split("-"))
    return date(y, m, d)

COURSE_START = parse_date(START_DATE)

def plan_for_today(today: date) -> dict:
    days_from_start = (today - COURSE_START).days
    if days_from_start < 0:
        return {"title": "Kurs hələ başlamayıb", "body": f"Plan {COURSE_START.isoformat()} tarixində start verir. Hazırlıq: VS Code, Git, Node.js, .NET SDK quraşdır."}
    week_idx = min(days_from_start // 7, len(WEEKLY_PLAN) - 1)
    day_in_week = days_from_start % 7
    week_info = WEEKLY_PLAN[week_idx]
    week_no   = week_info["week"]
    topic     = week_info["topic"]
    task      = week_info["task"]
    if day_in_week <= 4:
        weekday_names = ["B.e.", "Ç.a.", "Çər.", "C.a.", "Cüm."]
        weekday_plan = f"{weekday_names[day_in_week]} fokus: {topic} — Tapşırıq: {task}"
    elif day_in_week == 5:
        weekday_plan = f"Şənbə: praktik gün ✅ — {task} üzərində mini-proyekt, kodu refactor et, README yaz."
    else:
        weekday_plan = "Bazar: təkrar 🔁 — həftənin mövzularını təkrar et, 1 səhvini seç və düzəlt, GitHub-a push et."
    return {"title": f"Week {week_no}: {topic}", "body": weekday_plan}

def send_daily_plan():
    today = date.today()
    p = plan_for_today(today)
    msg = f"📅 {today.isoformat()}\n📘 {p['title']}\n🧭 {p['body']}\n\n💡 Xatırlatma: 25–45 dəq fokus + 5–10 dəq fasilə (Pomodoro)."
    bot.send_message(chat_id=CHAT_ID, text=msg)

def main():
    # Dərhal sınaq mesajını göndər
    send_daily_plan()
    # Schedule once per day at SEND_AT
    schedule.every().day.at(SEND_AT).do(send_daily_plan)
    print(f"Bot running. Will send daily message at {SEND_AT} (local time). Start date: {COURSE_START.isoformat()}")
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
