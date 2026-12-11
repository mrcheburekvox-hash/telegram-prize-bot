import os
import html
import logging

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.environ.get("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)


async def check_dice(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.effective_message

    if not message or not message.dice:
        return

    # Проверяем игровой эмодзи 🎰
    if message.dice.emoji != "🎰":
        return

    # 64 — три семёрки
    if message.dice.value != 64:
        return

    user = message.from_user

    if not user:
        return

    name = html.escape(user.full_name)
    mention = (
        f'<a href="tg://user?id={user.id}">{name}</a>'
    )

    text = (
        f"🎉 {mention} забирает приз!\n\n"
        "💝 Подарок за 15 ⭐\n\n"
        "✅ Подарок отправлен"
    )

    await message.reply_text(
        text,
        parse_mode=ParseMode.HTML
    )


def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(
        MessageHandler(filters.ALL, check_dice)
    )

    print("Бот запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
