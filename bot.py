import asyncio
import random
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
import os
import sys

# Render автоматически установит aiogram, если мы ему скажем
if "RENDER" in os.environ:
    os.system("pip install aiogram")

# ===== ТВОИ ДАННЫЕ =====
TOKEN = "9134073830:AAGwxz-319xCIKdMub91Z9elrOP3RU3T6eI"
HER_CHAT_ID = 9259646482
# ========================

bot = Bot(token=TOKEN)
dp = Dispatcher()

HER_NAME = "солнышко"

HOURLY = [
    "просто напоминаю: ты у меня самая лучшая",
    "как ты там? я думаю о тебе",
    "скучаю. вот и всё, что хотел сказать",
    "ты сегодня уже улыбнулась? если нет — вот тебе повод",
    "маленький привет от меня",
    "ты моё любимое уведомление",
]

CHAT_REPLIES = [
    "я рядом. расскажи, как прошел день",
    "очень скучаю по тебе",
    "ты у меня самая лучшая, помни это",
    "просто хотел напомнить, что я тебя люблю",
    "как ты там? я думаю о тебе",
    "давай встретимся скорее",
    "ты сегодня что-нибудь ела? не забывай отдыхать",
    "обнимаю тебя крепко",
    "я всегда на связи, если что",
]

def bday_text():
    return (
        "с днём рождения, солнышко.\n\n"
        "я очень хотел оказаться рядом в эту минуту, но раз не получилось — вот тебе мой маленький цифровой сюрприз.\n"
        "спасибо, что ты есть. ты делаешь мою жизнь намного лучше, просто находясь в ней.\n\n"
        "надеюсь, этот год принесёт тебе столько же радости, сколько ты приносишь мне. люблю."
    )

@dp.message(Command("start"))
async def start(message: Message):
    today = datetime.now()
    if today.month == 11 and today.day == 29:
        await message.answer(bday_text())
        
    welcome_text = (
        f"привет, {HER_NAME}.\n\n"
        "я собрал здесь для тебя кое-что. если тебе станет скучно или просто захочешь что-то сказать — пиши прямо сюда, я отвечу."
    )
    await message.answer(welcome_text)

@dp.message(F.text & ~F.text.startswith('/'))
async def chat_with_ai(message: Message):
    await bot.send_chat_action(message.chat.id, "typing")
    await asyncio.sleep(1.5)
    await message.answer(random.choice(CHAT_REPLIES))

async def hourly_loop():
    while True:
        now = datetime.now()
        if 9 <= now.hour < 23:
            if HER_CHAT_ID:
                try:
                    await bot.send_message(HER_CHAT_ID, random.choice(HOURLY))
                except Exception as e:
                    print("ошибка отправки:", e)
            await asyncio.sleep(3 * 3600)
        else:
            target = now.replace(hour=9, minute=0, second=0, microsecond=0)
            if target <= now:
                target += timedelta(days=1)
            await asyncio.sleep((target - now).total_seconds())

async def bday_push():
    while True:
        now = datetime.now()
        target = datetime(now.year, 11, 29, 0, 0, 0)
        if now >= target:
            target = datetime(now.year + 1, 11, 29, 0, 0, 0)
        wait = (target - now).total_seconds()
        await asyncio.sleep(wait)
        if HER_CHAT_ID:
            try:
                await bot.send_message(HER_CHAT_ID, bday_text())
            except Exception as e:
                print("ошибка пуша:", e)
        await asyncio.sleep(86400)

async def main():
    asyncio.create_task(hourly_loop())
    asyncio.create_task(bday_push())
    print("бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
