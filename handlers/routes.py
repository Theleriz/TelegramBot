from aiogram import Router
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command

router = Router()

@router.message(Command(""))
async def handl_empty(message: Message):
    await message.answer("Используй /help что бы получить список комманд.")

@router.message(Command("start"))
async def handl_start(message: Message):
    # there must be loging of sessions
    print("Start session with: \t " + message.from_user.full_name)
    await message.answer(f'Привет {message.from_user.full_name} выбери свою роль! \n')

@router.message(Command("help"))
async def handl_help(message: Message):
    await message.answer(
        "/start - для запуска бота \n"
        "/help - все доступные команды \n"
        "/instruction - базовая инструкция как работать с ботом \n"
        )

@router.message(Command("instruction"))
async def handl_instruction(message: Message):
    await message.answer("<b><i>здесь будет инструкция по работе с ботом для кальянного мастера</i></b>", parse_mode="HTML")