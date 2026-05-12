#!/usr/bin/python3

import telebot
import os

# =========================
# BOT TOKEN
# =========================
BOT_TOKEN = "8763055815:AAHI26YSOgSfDJR1NO9wkiiFAjrXgUSms5Q"

bot = telebot.TeleBot(BOT_TOKEN)

# =========================
# ADMIN IDS
# =========================
admin_id = ["5984965552"]

# =========================
# FILES
# =========================
USER_FILE = "users.txt"
FREE_USER_FILE = "free_users.txt"
LOG_FILE = "log.txt"

# =========================
# FREE USER CREDITS
# =========================
free_user_credits = {}

# =========================
# READ USERS
# =========================
def read_users():
    try:
        with open(USER_FILE, "r") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []

# =========================
# READ FREE USERS
# =========================
def read_free_users():
    try:
        with open(FREE_USER_FILE, "r") as file:
            lines = file.read().splitlines()

            for line in lines:
                if line.strip():
                    user_info = line.split()

                    if len(user_info) == 2:
                        user_id, credits = user_info
                        free_user_credits[user_id] = int(credits)
                    else:
                        print(f"Ignoring invalid line: {line}")

    except FileNotFoundError:
        pass

# =========================
# LOAD USERS
# =========================
allowed_user_ids = read_users()
read_free_users()

# =========================
# LOG COMMAND
# =========================
def log_command(user_id, target, port, time):
    user_info = bot.get_chat(user_id)

    if user_info.username:
        username = "@" + user_info.username
    else:
        username = f"UserID: {user_id}"

    with open(LOG_FILE, "a") as file:
        file.write(
            f"Username: {username}\n"
            f"Target: {target}\n"
            f"Port: {port}\n"
            f"Time: {time}\n\n"
        )

# =========================
# CLEAR LOGS
# =========================
def clear_logs():
    open(LOG_FILE, "w").close()

# =========================
# START COMMAND
# =========================
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🤖 Bot Active Successfully!"
    )

# =========================
# HELP COMMAND
# =========================
@bot.message_handler(commands=['help'])
def help_command(message):

    help_text = """
📌 Available Commands:

/start - Start Bot
/help - Show Help
/ping - Check Bot Status
/logs - Show Logs (Admin)
/clearlogs - Clear Logs (Admin)
"""

    bot.reply_to(message, help_text)

# =========================
# PING COMMAND
# =========================
@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "🏓 Pong!")

# =========================
# SHOW LOGS
# =========================
@bot.message_handler(commands=['logs'])
def show_logs(message):

    if str(message.from_user.id) not in admin_id:
        bot.reply_to(message, "❌ Access Denied")
        return

    if not os.path.exists(LOG_FILE):
        bot.reply_to(message, "No logs found.")
        return

    with open(LOG_FILE, "r") as file:
        logs = file.read()

    if logs.strip() == "":
        logs = "Logs are empty."

    bot.reply_to(message, logs)

# =========================
# CLEAR LOGS COMMAND
# =========================
@bot.message_handler(commands=['clearlogs'])
def clear_logs_command(message):

    if str(message.from_user.id) not in admin_id:
        bot.reply_to(message, "❌ Access Denied")
        return

    clear_logs()
    bot.reply_to(message, "✅ Logs Cleared")

# =========================
# RUN BOT
# =========================
print("Bot is running...")

bot.infinity_polling()

# =========================
# REQUIRED FOLDER FILES
# =========================
# Create these files in same folder:
#
# users.txt
# free_users.txt
# log.txt
#
# Folder Structure:
#
# bot_folder/
# ├── bot.py
# ├── users.txt
# ├── free_users.txt
# └── log.txt
#
# Install Requirement:
# pip install pyTelegramBotAPI
#
# Run Command:
# python3 bot.py
