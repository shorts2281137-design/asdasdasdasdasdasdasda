import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton

# Конфигурация
BOT_TOKEN = "8536601401:AAGiENDJZ5zfvY937M77LtQFDtEfCl4qhSM"
WEB_APP_URL = "https://nimble-basbousa-7c77ae.netlify.app/"

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Инициализация
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_command(message: types.Message):
    """Обработчик команды /start"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🌐 Открыть веб-приложение",
                    web_app=WebAppInfo(url=WEB_APP_URL)
                )
            ]
        ]
    )
    await message.answer(
        text="👋 Нажмите кнопку, чтобы открыть приложение:",
        reply_markup=keyboard
    )

async def main():
    logger.info("Запускаю простую версию бота для проверки соединения...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())