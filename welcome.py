import discord
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime, timedelta
import asyncio
from discord import app_commands
import os

TOKEN = 'MTM3ODAyNjY5MzYxMjAxMTUyMA.Gm6jWY.29YfweuPxlHAlbmGxjLlfAch1PwrZ_Xh-2rBwc'  # 절대 깃허브, 채팅 등에 그대로 올리지 말 것
TARGET_CHANNEL_ID = 1344929633472352307
TARGET_USER_ID = 1048860200360230962
TARGET_USER_IDS = [728255330445951047]
JUNHYUK_USER_ID = 1035162636553298023
DISBOARD_BOT_ID = 302050872383242240
BUMP_CHANNEL_ID = 1344930144682377246
TEST_GUILD_ID = 1378026816412979281  # 테스트 서버 ID

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
intents.guilds = True
intents.members = True
intents.dm_messages = True

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)  # Slash Command 등록용 Tree
scheduler = AsyncIOScheduler()
# --------- 기존 hello 명령어 ---------
@tree.command(
    name="hello",
    description="Say hello",
    guild=discord.Object(id=TEST_GUILD_ID)
)
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message("hello")

# --------- JS에서 변환된 test 명령어 ---------
@tree.command(
    name="test",
    description="testtest",
    guild=discord.Object(id=TEST_GUILD_ID)
)
async def test_command(interaction: discord.Interaction):
    await interaction.response.send_message("테스트 명령어 실행됨!")

# --------- 봇 실행 시 ---------
@client.event
async def on_ready():
    print(f'✅ 봇 로그인: {client.user}')

    activity = discord.Game(name="봇 개발 | sofyume")
    await client.change_presence(status=discord.Status.online, activity=activity)

    scheduler.start()
    scheduler.add_job(send_checkin_dm, 'cron', hour=0, minute=0)

    # 슬래시 명령어 동기화
    try:
        await tree.sync(guild=discord.Object(id=TEST_GUILD_ID))
        print(f"📌 슬래시 명령어 동기화 완료 (Guild ID: {TEST_GUILD_ID})")
    except Exception as e:
        print("❌ 슬래시 명령어 동기화 실패:", e)

# --------- 출석 체크 DM ---------
async def send_checkin_dm():
    for user_id in TARGET_USER_IDS:
        try:
            user = await client.fetch_user(user_id)
            await user.send("똥쟁이들 출첵해라")
            print(f"✅ DM 전송 완료: {user.name}")
        except Exception as e:
            print(f"❌ DM 전송 실패 ({user_id}): {e}")

# --------- 범프 알림 ---------
async def send_bump_reminder():
    try:
        user = await client.fetch_user(JUNHYUK_USER_ID)
        await user.send("Bump")
        print(f"✅ 범프 DM 전송 완료: {user.name}")
    except Exception as e:
        print(f"❌ 범프 DM 전송 실패: {e}")

# --------- 메시지 이벤트 ---------
@client.event
async def on_message(message):
    if message.author.bot:
        if message.channel and message.channel.id == BUMP_CHANNEL_ID and message.author.id == DISBOARD_BOT_ID:
            run_time = datetime.now() + timedelta(hours=2)
            scheduler.add_job(send_bump_reminder, 'date', run_date=run_time)
            print(f"⏳ Disboard 메시지 감지: 2시간 후 범프 알림 예약 완료 ({run_time})")
        return

    # DM 포워딩
    if message.guild is None:
        try:
            admin_user = await client.fetch_user(TARGET_USER_ID)
            content = f"📩 **{message.author}** 님이 봇에게 DM:\n```\n{message.content}\n```"
            await admin_user.send(content)
            print(f"✅ DM 포워딩 완료: {message.author}")
        except Exception as e:
            print(f"❌ DM 포워딩 실패: {e}")
        return

    # 환영 메시지
    if message.channel.id == TARGET_CHANNEL_ID and message.content.startswith("!"):
        if message.mentions:
            mentioned_user = message.mentions[0]
            await message.channel.send(
                f"🎉 안녕하세요 {mentioned_user.mention}님 환영합니다! 🎊\n"
                f"<#1344929301035880489> 자기소개 필수 작성 부탁드립니다!"
            )

client.run(TOKEN)