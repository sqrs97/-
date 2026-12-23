import asyncio
import os
from telegram import Bot

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@sqrs97mart"

async def main():
    async with Bot(TOKEN) as bot:
        await bot.send_message(
            chat_id=CHANNEL,
            text="🎉 أهلاً بكم في صيد العروض!\n\n💰 عروض وتخفيضات مختارة من أشهر المتاجر.\nتابعونا لكل جديد ❤️"
        )
        print("Message sent successfully!")

asyncio.run(main())
