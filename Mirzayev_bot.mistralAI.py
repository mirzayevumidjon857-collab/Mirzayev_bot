import asyncio
import os
from types import LambdaType

from dotenv import load_dotenv
from mistralai import Mistral
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, BotCommand, KeyboardButton, ReplyKeyboardMarkup
from buttons import menu, kurslar, mentorlar

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID=os.getenv("ADMIN_ID")
API_KEY = os.getenv("MISTRAL_API_KEY")

dp = Dispatcher()

#Foydalanuvchi tilini saqlash
user_language = {}

async def set_comands(bot: Bot):
    commands = [
        BotCommand(command="start",description="Botni ishga tushirish"),
    ]
    await bot.set_my_commands(commands)

# /start
@dp.message(Command("start"))
async def command_start_handler(message: Message):
    await message.answer("""SALOM! Men suniy intelekt bilan ishlaydigan botman. 
    Har qanday savolinga javob beraman.
    """,reply_markup=menu)

# /help
@dp.message(Command("help"))
async def command_help_handler(msg: Message):
    await msg.answer("Sizga qanday yordam bera olaman?")

# /info
@dp.message(Command("info"))
async def command_info_handler(msg: Message):
    await msg.answer("Bu bot Mistral sun'iy intellekti yordamida javob beradi.")

# /language — tugmalar bilan
@dp.message(Command("language"))
async def command_language_handler(msg: Message):
    buttons = [
        [KeyboardButton(text="1. 🇺🇿 Uzbek")],
        [KeyboardButton(text="2. 🇷🇺 Russian")],
        [KeyboardButton(text="3. 🇬🇧 English")]
    ]
    kb = ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
    await msg.answer("Iltimos, tilni tanlang:", reply_markup=kb)

# til tanlashni qayta ishlash
@dp.message(F.text.in_({"1. 🇺🇿 Uzbek", "2. 🇷🇺 Russian", "3. 🇬🇧 English"}))
async def save_language(msg: Message):
    user_id = msg.from_user.id
    text = msg.text

    if text == "1. 🇺🇿 Uzbek":
        user_language[user_id] = "uz"
        await msg.answer("Til O'zbek tiliga o'rnatildi!")
    elif text == "2. 🇷🇺 Russian":
        user_language[user_id] = "ru"
        await msg.answer("Язык изменён на русский!")
    elif text == "3. 🇬🇧 English":
        user_language[user_id] = "en"
        await msg.answer("Language changed to English!")



# Qisqa javoblar
@dp.message(F.text.lower() == "salom")
async def handler_saloms(msg: Message):
    await msg.answer("Salom")

@dp.message(F.text.lower() == "assalomu alaykum")
async def bot(msg: Message):
    await msg.answer("Va alaykum assalom 😊")

@dp.message(F.text.lower() == "qaleysan")
async def handler_qalesan(msg: Message):
    await msg.answer("Yaxshi, o'zingchi?")

@dp.message(F.text.lower() == "yaxshi")
async def handler_yaxshi(msg: Message):
    await msg.answer("Zo'r 😊")

@dp.message(F.text=="IT Live o'quv markazi haqida")
async def bot(msg: Message):
    await msg.answer("""Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yll tashkil etilgan va hozirgacha
faoliyat olib kelmoqda.
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga
bo'linadi, -Kelajak kasblariga oʼqitish -IT sohasida xizmatlarini
yetkazib berish dan iborat.
Bizning akademiyamiz axborot texnologiyalarining barcha
tendenslyalari bilan yaqindan tanishtiradi.
Shinam o'quv binosi va zamonaviy texnologiyalarga asoslangan
kurslar dasturi bilan yurtimizning eng yirik, xalqaro
kompanlyalarlda IT karyerangizni boshlaysiz.
""")

@dp.message(F.text=="Kurslar")
async def bot_kurslar(msg: Message):
    await msg.answer("Kurslarimiz",reply_markup=kurslar)

@dp.message(F.text=="Mentorlar")
async def bot_mentorlar(msg: Message):
    await msg.answer("IT Live Mentorlarimiz",reply_markup=mentorlar)

@dp.message(F.text=="Faundation-Muhammadali Eshonqulov")
async def bot_faundation(msg: Message):
    await msg.answer("""IT Park rezidenti, bir necha yirik ta'lim markazlarining asoschisi va
dasturlash asoslari bo'yicha eng faol targ'ibotchilardan.""")

@dp.message(F.text=="Fronted-Akmaljon Odilov")
async def bot_fronted(msg: Message):
    await msg.answer("""Web-dizayn va Frontend dasturlash bo'yicha chuqur kurslari va 
ta'limiy kontentlari bilan mashhur.""")

@dp.message(F.text=="Beckent-Ulug'bek Samig'jonov")
async def bot_beckent(msg: Message):
    await msg.answer("""Python/Django va umumiy Backend arxitekturasi bo'yicha kuchli bilimga ega, 
faol o'qituvchi va mentor.""")

@dp.message(F.text=="Suniy intelelkt-Isroilov Ravshanbek")
async def bot_suniy_intelekt(msg: Message):
    await msg.answer("""Ma'lumotlar tahlili (Data Science) va 
Sun'iy Intellekt (AI) bo'yicha bilim ulashuvchi!.""")

@dp.message(F.text=="Robototexnika-Sanjar Saidov")
async def bot_robototexnika(msg: Message):
    await msg.answer("""Axborot xavfsizligi, penetratsion testlash (Pentesting) va
kiberhimoya bo'yicha faol mutaxassis va amaliyotchi.""")

@dp.message(F.text=="🔙")
async def bot_back(msg: Message):
    await msg.answer("Asosiy menyu", reply_markup=menu)

@dp.message(F.text=="Lokatsiyamiz")
async def bot_location(msg:Message):
    await msg.answer("Bizning lokatsiyamiz")
    await msg.answer_location(40.497375090517394,68.76732035258377)

@dp.message(lambda message: message.contact is not None)
async def contact_handler(msg: Message,bot:Bot):
    contact=msg.contact


    text=f"""Ism:{msg.from_user.first_name}
Raqami: {contact.phone_number}"""
    await bot.send_message(ADMIN_ID,text)
    await msg.answer("Malumotlaringiz yuborildi")

# Mistral AI javoblari
@dp.message(F.text)
async def ai_answer(msg: Message):
    with Mistral(api_key=API_KEY) as mistral:
        res = mistral.chat.complete(
            model="mistral-small-latest",
            messages=[{"role": "user", "content": msg.text}],
            stream=False
        )
        answer = res.choices[0].message.content
        await msg.answer(answer)

# Run bot
async def main():
    bot = Bot(token=TOKEN)
    print("🤖 Bot ishga tushdi!")
    await set_comands(bot)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
