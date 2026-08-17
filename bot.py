import os
import discord
from discord.ext import commands

# إعداد الصلاحيات (Intents)
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

# هنا تحط آي دي الروم الوهمي اللي يرسل فيه التنبيه ويراقب منه السبام
TARGET_CHANNEL_ID = 1538866951747805304  # آي دي الروم حقك

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")
    
    # أول ما يشتغل البوت، يرسل رسالة التنبيه في الروم الوهمي
    channel = bot.get_channel(TARGET_CHANNEL_ID)
    if channel:
        # فحص إذا الرسالة موجودة مسبقاً عشان ما يكررها كل ما يشتغل البوت
        async for message in channel.history(limit=5):
            if message.author == bot.user:
                return  # إذا البوت مرسلها من قبل، لا ترسلها مرة ثانية
        
        # تصميم الرسالة (Embed) نفس الصورة بالضبط
        embed = discord.Embed(
            description=(
                "⚠️ **Do NOT post in this channel | لا ترسل في هذا الروم** ⚠️\n\n"
                "هذا الروم مخصص لرصد البوتات المزعجة والسبام. أي رسالة تُرسل هنا ستؤدي إلى حظر تلقائي\n\n"
                "**This channel exists to catch spam bots. Any message sent here will trigger an automatic ban**"
            ),
            color=discord.Color.gold()  # اللون الأصفر ع الجنب
        )
        await channel.send(embed=embed)

@bot.event
async def on_message(message):
    # تجاهل رسائل البوت نفسه عشان ما يحظر نفسه
    if message.author.bot:
        return

    # إذا أحد كتب في الروم الوهمي المحدد
    if message.channel.id == TARGET_CHANNEL_ID:
        try:
            # حذف الرسالة
            await message.delete()
            # حظر المستخدم من السيرفر
            await message.guild.ban(message.author, reason="Honeypot Triggered: Spam Bot Detected")
        except Exception as e:
            print(f"Error handling spam: {e}")

    await bot.process_commands(message)

# تشغيل البوت باستخدام التوكن من المتغيرات البيئية
TOKEN = os.getenv("BOT_TOKEN")
bot.run(TOKEN)
