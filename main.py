import os
import asyncio
from telegram import Bot

async def main():
    token = os.environ["BOT_TOKEN"]

    bot = Bot(token)
    me = await bot.get_me()

    print(f"BOT AKTIF: @{me.username}")

asyncio.run(main())
