@dp.message(Command("events"))
async def cmd_events(message: types.Message):
    await message.answer("📅 События на месяц:")
    
    russian_names = {
        "AOO Registration": "Регистрация АОО",
        "20 Gold Head": "20 Золотых Голов",
        "Egg Hammer": "Яйцо / Молот",
        "Ark of Osiris": "Ковчег Осириса",
        "Champions of Olympia": "Чемпионы Олимпии",
        "MGE Infantry": "МГЕ Пехота",
        "Realm of Mystique": "Царство Мистики",
        "Wheel of Fortune": "Колесо Фортуны",
        "Golden Kingdom": "Золотое Королевство",
        "Ceroli Crisis": "Кризис Сероли",
        "Dhalruk Puzzle": "Головоломка Дхалрука",
        "AOO Registration 2": "Регистрация АОО",
        "20 Gold Head 2": "20 Золотых Голов",
        "Egg Hammer 2": "Яйцо / Молот",
        "Strategic Reserve": "Стратегический Резерв",
        "Ark of Osiris 2": "Ковчег Осириса",
        "MGE Archer": "МГЕ Лучники",
        "Wheel of Fortune Archer": "Колесо Фортуны (Лучники)",
        "More Than Gems": "Больше Чем Драгоценности",
        "Ceroli Crisis 2": "Кризис Сероли",
        "Armament": "Вооружение, Яви Себя",
        "AOO Registration 3": "Регистрация АОО",
        "20 Gold Head 3": "20 Золотых Голов",
        "Egg Hammer 3": "Яйцо / Молот",
        "Ark of Osiris 3": "Ковчег Осириса",
    }
    
    for i, event in enumerate(events):
        date_str = event["start"].strftime("%d.%m.%Y")
        name_ru = russian_names.get(event["name"], event["name"])
        caption = f"• {name_ru} — {date_str}"
        photo_name = photos[i % len(photos)]
        try:
            photo = FSInputFile(photo_name)
            await message.answer_photo(photo=photo, caption=caption)
        except Exception as e:
            await message.answer(f"{caption}\n(Errore foto: {e})")
