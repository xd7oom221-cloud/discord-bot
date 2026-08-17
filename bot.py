import os
from datetime import timedelta
import discord
from discord.ext import commands

# إعداد الصلاحيات (Intents)
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

# آي دي الروم الوهمي
TARGET_CHANNEL_ID = 1538866951747805304

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")

    channel = bot.get_channel(TARGET_CHANNEL_ID)
    if channel:
        async for message in channel.history(limit=5):
            if message.author == bot.user:
                return

        # رسالة التنبيه المحدثة (تتكلم عن التايم أوت بدل الحظر)
        embed = discord.Embed(
            description=(
                "⚠️ **Do NOT post in this channel | لا ترسل في هذا الروم** ⚠️\n\n"
                "هذا الروم مخصص لرصد البوتات المزعجة والسبام. أي رسالة تُرسل هنا "
                "ستؤدي إلى إسكاتك (Timeout) لمدة 7 أيام وتغيير اسمك!\n\n"
                "**This channel exists to catch spam bots. Any message sent here "
                "will trigger an automatic 7-day timeout and a nickname change**"
            ),
            color=discord.Color.gold(),
        )
        await channel.send(embed=embed)

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.id == TARGET_CHANNEL_ID:
        try:
            # 1. حذف الرسالة فوراً
            await message.delete()

            # 2. إعطاء التايم أوت (إسكات) لمدة 7 أيام
            timeout_duration = timedelta(days=7)
            await message.author.timeout(
                timeout_duration,
                reason="Honeypot Triggered: Sent message in restricted channel",
            )
            
            # 3. تغيير اسم الشخص إلى "متهكر" بعد التايم أوت
            await message.author.edit(nick="متهكر", reason="Honeypot Triggered")
            
        except Exception as e:
            print(f"Error handling spam punishment: {e}")

    await bot.process_commands(message)

# تشغيل البوت
TOKEN = os.getenv("BOT_TOKEN")
bot.run(TOKEN)
