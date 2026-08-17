import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# استبدل الرقم التالي بـ ID الروم الوهمي (Honeypot) في سيرفرك
TARGET_CHANNEL_ID =  1538866951747805304 

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.id == TARGET_CHANNEL_ID:
        try:
            await message.delete()
            await message.guild.ban(
                message.author, 
                reason="Spam Bot Detection: Sent a message in the restricted honeypot channel."
            )
            print(f"Banned {message.author} for sending a message in the trap channel.")
        except Exception as e:
            print(f"حدث خطأ: {e}")

    await bot.process_commands(message)

# قراءة التوكن بأمان من بيئة النظام
TOKEN = os.environ.get("BOT_TOKEN")
bot.run(TOKEN)
