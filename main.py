import asyncio
import os
from datetime import datetime, timedelta, timezone
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import FSInputFile

TOKEN = os.getenv("BOT_TOKEN")
PERSONAL_CHAT_ID = os.getenv("CHAT_ID")          # chat personale
GROUP_CHAT_ID = "-5323164639"                    # chat del gruppo

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Invia sia alla chat personale che al gruppo (ignora None se manca la variabile)
CHAT_IDS = [cid for cid in [PERSONAL_CHAT_ID, GROUP_CHAT_ID] if cid]

photos = [
    "grok_1796866095547.jpg",
    "grok_1796866145392.jpg",
    "grok_1796866147525.jpg",
    "grok_1796866156954.jpg",
    "grok_1796866202942.jpg",
    "grok_1796866207126.jpg",
    "grok_1796866209031.jpg",
    "grok_1796866212538.jpg",
]

events = [
    {"name": "AOO Registration", "start": datetime(2026, 12, 10, 0, 0, tzinfo=timezone.utc), "text": "Правитель : AOO Registration начинается через 24 часа"},
    {"name": "20 Gold Head", "start": datetime(2026, 12, 11, 0, 0, tzinfo=timezone.utc), "text": "Правитель : 20 Gold Head Event начинается через 24 часа"},
    {"name": "Egg Hammer", "start": datetime(2026, 12, 11, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Egg / Hammer Event начинается через 24 часа"},
    {"name": "Ark of Osiris", "start": datetime(2026, 12, 12, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Ark of Osiris начинается через 24 часа"},
    {"name": "Champions of Olympia", "start": datetime(2026, 12, 12, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Champions of Olympia начинается через 24 часа"},
    {"name": "MGE Infantry", "start": datetime(2026, 12, 14, 0, 0, tzinfo=timezone.utc), "text": "Правитель : МГЕ Infantry начинается через 24 часа"},
    {"name": "Realm of Mystique", "start": datetime(2026, 12, 14, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Realm of Mystique начинается через 24 часа"},
    {"name": "Wheel of Fortune", "start": datetime(2026, 12, 15, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Колесо Фортуны начинается через 24 часа"},
    {"name": "Golden Kingdom", "start": datetime(2026, 12, 15, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Golden Kingdom начинается через 24 часа"},
    {"name": "Ceroli Crisis", "start": datetime(2026, 12, 21, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Ceroli Crisis начинается через 24 часа"},
    {"name": "Dhalruk Puzzle", "start": datetime(2026, 12, 21, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Dhalruk's Puzzle Box начинается через 24 часа"},
    {"name": "AOO Registration 2", "start": datetime(2026, 12, 23, 0, 0, tzinfo=timezone.utc), "text": "Правитель : AOO Registration начинается через 24 часа"},
    {"name": "20 Gold Head 2", "start": datetime(2026, 12, 25, 0, 0, tzinfo=timezone.utc), "text": "Правитель : 20 Gold Head Event начинается через 24 часа"},
    {"name": "Egg Hammer 2", "start": datetime(2026, 12, 25, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Egg / Hammer Event начинается через 24 часа"},
    {"name": "Strategic Reserve", "start": datetime(2026, 12, 26, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Strategic Reserve начинается через 24 часа"},
    {"name": "Ark of Osiris 2", "start": datetime(2026, 12, 26, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Ark of Osiris начинается через 24 часа"},
    {"name": "MGE Archer", "start": datetime(2026, 12, 28, 0, 0, tzinfo=timezone.utc), "text": "Правитель : МГЕ Archer начинается через 24 часа"},
    {"name": "Wheel of Fortune Archer", "start": datetime(2026, 12, 29, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Колесо Фортуны (Archer) начинается через 24 часа"},
    {"name": "More Than Gems", "start": datetime(2027, 1, 2, 0, 0, tzinfo=timezone.utc), "text": "Правитель : More Than Gems начинается через 24 часа"},
    {"name": "Ceroli Crisis 2", "start": datetime(2027, 1, 4, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Ceroli Crisis начинается через 24 часа"},
    {"name": "Armament", "start": datetime(2027, 1, 4, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Armament, Reveal Thyself начинается через 24 часа"},
    {"name": "AOO Registration 3", "start": datetime(2027, 1, 6, 0, 0, tzinfo=timezone.utc), "text": "Правитель : AOO Registration начинается через 24 часа"},
    {"name": "20 Gold Head 3", "start": datetime(2027, 1, 8, 0, 0, tzinfo=timezone.utc), "text": "Правитель : 20 Gold Head Event начинается через 24 часа"},
    {"name": "Egg Hammer 3", "start": datetime(2027, 1, 8, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Egg / Hammer Event начинается через 24 часа"},
    {"name": "Ark of Osiris 3", "start": datetime(2027, 1, 9, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Ark of Osiris начинается через 24 часа"},
]

sent = set()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет, Правитель!\n\n"
        "Я буду напоминать о событиях RoK за 24 часа до начала.\n\n"
        "Команды:\n"
        "/events — показать все события на месяц"
    )

@dp.message(Command("events"))
async def cmd_events(message: types.Message):
    text = "📅 События на месяц:\n\n"
    for event in events:
        date_str = event["start"].strftime("%d.%m.%Y")
        text += f"• {event['name']} — {date_str}\n"
    await message.answer(text)

async def check_reminders():
    while True:
        now = datetime.now(timezone.utc)
        for i, event in enumerate(events):
            key = f"{event['name']}_{event['start'].date()}"
            reminder_time = event["start"] - timedelta(hours=24)

            if key not in sent and reminder_time <= now < reminder_time + timedelta(minutes=15):
                photo_name = photos[i % len(photos)]
                for chat_id in CHAT_IDS:
                    try:
                        photo = FSInputFile(photo_name)
                        await bot.send_photo(
                            chat_id=chat_id,
                            photo=photo,
                            caption=event["text"]
                        )
                    except Exception as e:
                        print(f"Ошибка отправки в {chat_id}: {e}")
                sent.add(key)
                print("Отправлено:", event["name"])
        await asyncio.sleep(60)

async def main():
    asyncio.create_task(check_reminders())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
