import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
import os

TOKEN = os.getenv("BOT_TOKEN")  # توکن رو از متغیر محیطی می‌خونه

bot = Bot(token=TOKEN)
dp = Dispatcher()

def main_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="نمایش محصولات")],
            [KeyboardButton(text="ساخت اکانت")]
        ],
        resize_keyboard=True
    )
    return keyboard

@dp.message(CommandStart())
async def start_handler(message: types.Message):
    user_name = message.from_user.first_name or "دوست عزیز"
    text = f"""سلام {user_name} 👋
به جمع ایکس‌باکس گیمرها خوش اومدی!

چه کاری می‌خوای انجام بدی؟"""
    await message.answer(text, reply_markup=main_keyboard())

async def main():
    print("ربات با موفقیت روشن شد...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())