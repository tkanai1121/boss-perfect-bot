# -*- coding: utf-8 -*-
"""
Discord BossBot (Render + CronJob)
- /health: 204 No Content（軽量ヘルスチェック）
- 1分おきにcronが/healthを叩く → Render無料枠のスリープ回避
- Bot本体は前回の内容のまま（省略）。動作に必須な最小要素のみ記載。

環境変数:
  DISCORD_TOKEN  … Discord Bot Token
"""

import os, threading
from flask import Flask, Response
import discord
from discord.ext import commands, tasks
from datetime import datetime
from zoneinfo import ZoneInfo

# ===== ここからボスBOTの本体 =====
# シンプルなプロト（起動確認しやすい最小構成）
JST = ZoneInfo("Asia/Tokyo")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user} at {datetime.now(tz=JST)}")
    if not ticker.is_running():
        ticker.start()

@bot.command()
async def ping(ctx):
    await ctx.reply("pong")

@tasks.loop(seconds=30)
async def ticker():
    # ここにあなたの定期処理（通知/スケジュール）を載せる
    pass

# ===== Flask (Health) =====
app = Flask(__name__)

@app.route("/")
def root():
    return "OK"

@app.route("/health", methods=["GET", "HEAD"])
def health():
    return Response(status=204)

def run_http():
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)

# ===== エントリポイント =====
if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        print("❌ DISCORD_TOKEN is missing (Render → Environment).")
    else:
        # Flaskを別スレッドで起動 → 同一プロセス内でBotと共存
        threading.Thread(target=run_http, daemon=True).start()
        bot.run(token)
