"""
Лабораторна робота 7. Ехо-бот для Telegram.

Бот повторює повідомлення користувача в одному з режимів:
  normal  - повторює текст як є
  reverse - перевертає текст задом наперед
  upper   - пише текст ВЕЛИКИМИ ЛІТЕРАМИ
Також бот повертає назад стікери, фото, голосові та інші вкладення
і рахує, скільки повідомлень надіслав кожен користувач.

Токен бота зберігається у файлі .env і читається бібліотекою python-dotenv.
"""

import os

import telebot
from dotenv import load_dotenv

# Режими роботи: код режиму -> назва для користувача
MODES = {
    "normal": "звичайний",
    "reverse": "перевернутий",
    "upper": "ВЕЛИКІ ЛІТЕРИ",
}

# Дані користувачів зберігаються в пам'яті, поки бот запущений
user_modes = {}   # chat_id -> режим
user_counts = {}  # chat_id -> кількість повідомлень


def transform(text: str, mode: str) -> str:
    """Змінює текст відповідно до вибраного режиму."""
    if mode == "reverse":
        return text[::-1]
    if mode == "upper":
        return text.upper()
    return text


def create_bot() -> telebot.TeleBot:
    """Завантажує токен з файлу .env, створює бота і реєструє обробники."""
    load_dotenv()
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("Не знайдено BOT_TOKEN. Створіть файл .env (див. .env.example).")

    bot = telebot.TeleBot(token)

    @bot.message_handler(commands=["start"])
    def cmd_start(message):
        name = message.from_user.first_name
        user_modes[message.chat.id] = "normal"
        bot.send_message(
            message.chat.id,
            f"Привіт, {name}! Я ехо-бот.\n"
            "Надішли мені текст, стікер або фото, і я поверну його назад.\n"
            "Список команд: /help",
        )

    @bot.message_handler(commands=["help"])
    def cmd_help(message):
        bot.send_message(
            message.chat.id,
            "Команди:\n"
            "/start - почати роботу\n"
            "/help - список команд\n"
            "/normal - повторювати текст як є\n"
            "/reverse - повторювати текст задом наперед\n"
            "/upper - повторювати ВЕЛИКИМИ ЛІТЕРАМИ\n"
            "/mode - показати поточний режим\n"
            "/stats - скільки повідомлень ти надіслав",
        )

    @bot.message_handler(commands=["normal", "reverse", "upper"])
    def cmd_set_mode(message):
        # message.text має вигляд "/reverse", тому відкидаємо символ "/"
        mode = message.text.split()[0][1:].split("@")[0]
        user_modes[message.chat.id] = mode
        bot.send_message(message.chat.id, f"Режим змінено: {MODES[mode]}")

    @bot.message_handler(commands=["mode"])
    def cmd_mode(message):
        mode = user_modes.get(message.chat.id, "normal")
        bot.send_message(message.chat.id, f"Поточний режим: {MODES[mode]}")

    @bot.message_handler(commands=["stats"])
    def cmd_stats(message):
        count = user_counts.get(message.chat.id, 0)
        bot.send_message(message.chat.id, f"Ти надіслав мені {count} повідомлень.")

    @bot.message_handler(content_types=["text"])
    def echo_text(message):
        user_counts[message.chat.id] = user_counts.get(message.chat.id, 0) + 1
        mode = user_modes.get(message.chat.id, "normal")
        bot.send_message(message.chat.id, transform(message.text, mode))

    @bot.message_handler(content_types=["sticker", "photo", "voice", "video", "document", "audio"])
    def echo_media(message):
        user_counts[message.chat.id] = user_counts.get(message.chat.id, 0) + 1
        # copy_message надсилає копію повідомлення назад у той самий чат
        bot.copy_message(message.chat.id, message.chat.id, message.message_id)

    return bot


def main():
    """Точка входу: створює бота і запускає постійне опитування серверів Telegram."""
    bot = create_bot()
    print("Бот запущений. Для зупинки натисніть Ctrl+C.")
    bot.infinity_polling()


if __name__ == "__main__":
    main()
