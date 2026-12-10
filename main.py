import asyncio
import os
from datetime import datetime, timedelta, timezone
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import FSInputFile

TOKEN = os.getenv("BOT_TOKEN")
PERSONAL_CHAT_ID = os.getenv("CHAT_ID")
GROUP_CHAT_ID = "-5323164639"

bot = Bot(token=TOKEN)
dp = Dispatcher()

CHAT_IDS = [cid for cid in [PERSONAL_CHAT_ID, GROUP_CHAT_ID] if cid]

photos = [
    "aoo.jpg",
    "goldhead.jpg",
    "egghammer.jpg",
    "ark.jpg",
    "olympia.jpg",
    "mge_infantry.jpg",
    "mystique.jpg",
    "wheel.jpg",
    "golden.jpg",
    "ceroli.jpg",
    "dhalruk.jpg",
    "aoo.jpg",
    "goldhead.jpg",
    "egghammer.jpg",
    "reserve.jpg",
    "ark.jpg",
    "mge_archer.jpg",
    "wheel.jpg",
    "gems.jpg",
    "ceroli.jpg",
    "armament.jpg",
    "aoo.jpg",
    "goldhead.jpg",
    "egghammer.jpg",
    "ark.jpg",
]

events = [
    {"name": "Регистрация АОО", "start": datetime(2026, 12, 10, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Регистрация АОО начинается через 24 часа"},
    {"name": "20 Золотых Голов", "start": datetime(2026, 12, 11, 0, 0, tzinfo=timezone.utc), "text": "Правитель : 20 Золотых Голов начинается через 24 часа"},
    {"name": "Яйцо / Молот", "start": datetime(2026, 12, 11, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Яйцо / Молот начинается через 24 часа"},
    {"name": "Ковчег Осириса", "start": datetime(2026, 12, 12, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Ковчег Осириса начинается через 24 часа"},
    {"name": "Чемпионы Олимпии", "start": datetime(2026, 12, 12, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Чемпионы Олимпии начинается через 24 часа"},
    {"name": "МГЕ Пехота", "start": datetime(2026, 12, 14, 0, 0, tzinfo=timezone.utc), "text": "Правитель : МГЕ Пехота начинается через 24 часа"},
    {"name": "Царство Мистики", "start": datetime(2026, 12, 14, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Царство Мистики начинается через 24 часа"},
    {"name": "Колесо Фортуны", "start": datetime(2026, 12, 15, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Колесо Фортуны начинается через 24 часа"},
    {"name": "Золотое Королевство", "start": datetime(2026, 12, 15, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Золотое Королевство начинается через 24 часа"},
    {"name": "Кризис Сероли", "start": datetime(2026, 12, 21, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Кризис Сероли начинается через 24 часа"},
    {"name": "Головоломка Дхалрука", "start": datetime(2026, 12, 21, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Головоломка Дхалрука начинается через 24 часа"},
    {"name": "Регистрация АОО", "start": datetime(2026, 12, 23, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Регистрация АОО начинается через 24 часа"},
    {"name": "20 Золотых Голов", "start": datetime(2026, 12, 25, 0, 0, tzinfo=timezone.utc), "text": "Правитель : 20 Золотых Голов начинается через 24 часа"},
    {"name": "Яйцо / Молот", "start": datetime(2026, 12, 25, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Яйцо / Молот начинается через 24 часа"},
    {"name": "Стратегический Резерв", "start": datetime(2026, 12, 26, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Стратегический Резерв начинается через 24 часа"},
    {"name": "Ковчег Осириса", "start": datetime(2026, 12, 26, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Ковчег Осириса начинается через 24 часа"},
    {"name": "МГЕ Лучники", "start": datetime(2026, 12, 28, 0, 0, tzinfo=timezone.utc), "text": "Правитель : МГЕ Лучники начинается через 24 часа"},
    {"name": "Колесо Фортуны (Лучники)", "start": datetime(2026, 12, 29, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Колесо Фортуны (Лучники) начинается через 24 часа"},
    {"name": "Больше Чем Драгоценности", "start": datetime(2027, 1, 2, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Больше Чем Драгоценности начинается через 24 часа"},
    {"name": "Кризис Сероли", "start": datetime(2027, 1, 4, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Кризис Сероли начинается через 24 часа"},
    {"name": "Вооружение, Яви Себя", "start": datetime(2027, 1, 4, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Вооружение, Яви Себя начинается через 24 часа"},
    {"name": "Регистрация АОО", "start": datetime(2027, 1, 6, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Регистрация АОО начинается через 24 часа"},
    {"name": "20 Золотых Голов", "start": datetime(2027, 1, 8, 0, 0, tzinfo=timezone.utc), "text": "Правитель : 20 Золотых Голов начинается через 24 часа"},
    {"name": "Яйцо / Молот", "start": datetime(2027, 1, 8, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Яйцо / Молот начинается через 24 часа"},
    {"name": "Ковчег Осириса", "start": datetime(2027, 1, 9, 0, 0, tzinfo=timezone.utc), "text": "Правитель : Ковчег Осириса начинается через 24 часа"},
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
    await message.answer("📅 События на месяц:")
    for i, event in enumerate(events):
        date_str = event["start"].strftime("%d.%m.%Y")
        caption = f"• {event['name']} — {date_str}"
        photo_name = photos[i % len(photos)]
        try:
            photo = FSInputFile(photo_name)
            await message.answer_photo(photo=photo, caption=caption)
        except Exception as e:
            await message.answer(f"{caption}\n(Errore foto: {e})")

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
