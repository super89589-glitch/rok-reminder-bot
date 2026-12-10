import asyncio
import os
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher
from aiogram.types import FSInputFile

TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = Bot(token=TOKEN)
dp = Dispatcher()

events = [
    {"name": "AOO Registration", "start": datetime(2026, 12, 10, 0, 0), "photo": "aoo.jpg", "text": "Правитель : AOO Registration начинается через 24 часа"},
    {"name": "20 Gold Head", "start": datetime(2026, 12, 11, 0, 0), "photo": "goldhead.jpg", "text": "Правитель : 20 Gold Head Event начинается через 24 часа"},
    {"name": "Egg Hammer", "start": datetime(2026, 12, 11, 0, 0), "photo": "egg.jpg", "text": "Правитель : Egg / Hammer Event начинается через 24 часа"},
    {"name": "Ark of Osiris", "start": datetime(2026, 12, 12, 0, 0), "photo": "ark.jpg", "text": "Правитель : Ark of Osiris начинается через 24 часа"},
    {"name": "Champions of Olympia", "start": datetime(2026, 12, 12, 0, 0), "photo": "champions.jpg", "text": "Правитель : Champions of Olympia начинается через 24 часа"},
    {"name": "MGE Infantry", "start": datetime(2026, 12, 14, 0, 0), "photo": "mge.jpg", "text": "Правитель : МГЕ Infantry начинается через 24 часа"},
    {"name": "Realm of Mystique", "start": datetime(2026, 12, 14, 0, 0), "photo": "realm.jpg", "text": "Правитель : Realm of Mystique начинается через 24 часа"},
    {"name": "Wheel of Fortune", "start": datetime(2026, 12, 15, 0, 0), "photo": "wheel.jpg", "text": "Правитель : Колесо Фортуны начинается через 24 часа"},
    {"name": "Golden Kingdom", "start": datetime(2026, 12, 15, 0, 0), "photo": "golden.jpg", "text": "Правитель : Golden Kingdom начинается через 24 часа"},
    {"name": "Ceroli Crisis", "start": datetime(2026, 12, 21, 0, 0), "photo": "ceroli.jpg", "text": "Правитель : Ceroli Crisis начинается через 24 часа"},
    {"name": "Dhalruk Puzzle", "start": datetime(2026, 12, 21, 0, 0), "photo": "puzzle.jpg", "text": "Правитель : Dhalruk's Puzzle Box начинается через 24 часа"},
    {"name": "AOO Registration 2", "start": datetime(2026, 12, 23, 0, 0), "photo": "aoo.jpg", "text": "Правитель : AOO Registration начинается через 24 часа"},
    {"name": "20 Gold Head 2", "start": datetime(2026, 12, 25, 0, 0), "photo": "goldhead.jpg", "text": "Правитель : 20 Gold Head Event начинается через 24 часа"},
    {"name": "Egg Hammer 2", "start": datetime(2026, 12, 25, 0, 0), "photo": "egg.jpg", "text": "Правитель : Egg / Hammer Event начинается через 24 часа"},
    {"name": "Strategic Reserve", "start": datetime(2026, 12, 26, 0, 0), "photo": "strategic.jpg", "text": "Правитель : Strategic Reserve начинается через 24 часа"},
    {"name": "Ark of Osiris 2", "start": datetime(2026, 12, 26, 0, 0), "photo": "ark.jpg", "text": "Правитель : Ark of Osiris начинается через 24 часа"},
    {"name": "MGE Archer", "start": datetime(2026, 12, 28, 0, 0), "photo": "mge.jpg", "text": "Правитель : МГЕ Archer начинается через 24 часа"},
    {"name": "Wheel of Fortune Archer", "start": datetime(2026, 12, 29, 0, 0), "photo": "wheel.jpg", "text": "Правитель : Колесо Фортуны (Archer) начинается через 24 часа"},
    {"name": "More Than Gems", "start": datetime(2027, 1, 2, 0, 0), "photo": "gems.jpg", "text": "Правитель : More Than Gems начинается через 24 часа"},
    {"name": "Ceroli Crisis 2", "start": datetime(2027, 1, 4, 0, 0), "photo": "ceroli.jpg", "text": "Правитель : Ceroli Crisis начинается через 24 часа"},
    {"name": "Armament", "start": datetime(2027, 1, 4, 0, 0), "photo": "armament.jpg", "text": "Правитель : Armament, Reveal Thyself начинается через 24 часа"},
    {"name": "AOO Registration 3", "start": datetime(2027, 1, 6, 0, 0), "photo": "aoo.jpg", "text": "Правитель : AOO Registration начинается через 24 часа"},
    {"name": "20 Gold Head 3", "start": datetime(2027, 1, 8, 0, 0), "photo": "goldhead.jpg", "text": "Правитель : 20 Gold Head Event начинается через 24 часа"},
    {"name": "Egg Hammer 3", "start": datetime(2027, 1, 8, 0, 0), "photo": "egg.jpg", "text": "Правитель : Egg / Hammer Event начинается через 24 часа"},
    {"name": "Ark of Osiris 3", "start": datetime(2027, 1, 9, 0, 0), "photo": "ark.jpg", "text": "Правитель : Ark of Osiris начинается через 24 часа"},
]

sent = set()

async def check_reminders():
    while True:
        now = datetime.utcnow()
        for event in events:
            key = f"{event['name
