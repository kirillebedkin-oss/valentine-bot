import asyncio
from datetime import datetime
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import FSInputFile
import os
from dateutil.relativedelta import relativedelta

TOKEN = "8554064581:AAGuI0IwX81YBXLf_OoX3hR_yNWosd1bPB8"

DATES = {
    "znakomstvo": {"date": datetime(2012, 9, 1), "name": "ДЕНЬ НАШЕГО ЗНАКОМСТВА", "photo": "znakomstvo.jpg"},
    "startlove": {"date": datetime(2015, 1, 5), "name": "НАЧАЛО ОТНОШЕНИЙ", "photo": "startlove.jpg"},
    "trip": {"date": datetime(2019, 2, 6), "name": "ПЕРВАЯ ПОЕЗДКА ЗА ГРАНИЦУ", "photo": "trip.jpg"},
    "baby1": {"date": datetime(2018, 4, 18), "name": "ПОЯВЛЕНИЕ ПЕРВОГО МАЛЫШАРИКА", "photo": "baby1.jpg"},
    "wedding": {"date": datetime(2020, 9, 5), "name": "НАША СВАДЬБА", "photo": "wedding.jpg"},
    "baby2": {"date": datetime(2024, 6, 26), "name": "ПОЯВЛЕНИЕ ВТОРОГО МАЛЫШАРИКА", "photo": "baby2.jpg"},
    "party90": {"date": datetime(2025, 9, 11), "name": "ГОДОВЩИНА В СТИЛЕ 90-Х", "photo": "party90.jpg"},
}

bot = Bot(token=TOKEN)
dp = Dispatcher()

def format_time_diff_full(event_date):
    now = datetime.now()
    diff = relativedelta(now, event_date)
    parts = []
    if diff.years > 0: parts.append(f"{diff.years} лет")
    if diff.months > 0: parts.append(f"{diff.months} месяцев")
    if diff.days > 0: parts.append(f"{diff.days} дней")
    if diff.hours > 0: parts.append(f"{diff.hours} часов")
    if diff.minutes > 0: parts.append(f"{diff.minutes} минут")
    if diff.seconds > 0: parts.append(f"{diff.seconds} секунд")
    if not parts:
        return "Событие ещё не наступило 🥰❤️"
    return "Прошло: " + ", ".join(parts) + " 🥰❤️"

def count_valentines_days(start_date):
    now = datetime.now()
    count = 0
    for year in range(start_date.year, now.year + 1):
        valentine = datetime(year, 2, 14)
        if valentine >= start_date and valentine <= now:
            count += 1
    return count

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    text = "НАШИ ВАЖНЫЕ ДАТЫ\n\nВыбери команду:\n" + "\n".join(f"/{cmd}" for cmd in DATES)
    await message.answer(text)

@dp.message(Command("clear"))
async def clear_cmd(message: types.Message):
    await message.delete()
    status_msg = await message.answer("🧹 Очищаю историю...")
    await asyncio.sleep(1)
    await status_msg.delete()
    for _ in range(5):
        empty_msg = await message.answer("‎")
        await asyncio.sleep(0.3)
        await empty_msg.delete()
    final_msg = await message.answer("✅ История очищена")
    await asyncio.sleep(2)
    await final_msg.delete()
    await start_cmd(message)

@dp.message(Command(*(DATES.keys())))
async def all_dates_handler(message: types.Message):
    cmd = message.text[1:].split()[0]
    if cmd not in DATES:
        return
    cmd_info = DATES[cmd]
    caption = (f"{cmd_info['name']}\n"
               f"{cmd_info['date'].strftime('%d.%m.%Y')}\n\n"
               f"{format_time_diff_full(cmd_info['date'])}")
    if cmd == "startlove":
        valentines = count_valentines_days(cmd_info['date'])
        caption += f"\n\n💕 Вместе встретили {valentines} раз 14 февраля"
    photo_filename = cmd_info['photo']
    if os.path.isfile(photo_filename):
        photo_file = FSInputFile(photo_filename)
        await message.answer_photo(photo=photo_file, caption=caption)
    else:
        await message.answer(caption)
    await start_cmd(message)

async def main():
    print("✅ Бот запущен и готов к работе!")
    print(f"Рабочая папка: {os.getcwd()}")
    print("Доступные команды:", ", ".join(f"/{cmd}" for cmd in DATES))
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())