#!/usr/bin/python3

import os
from dotenv import load_dotenv
from datetime import datetime
import lmstudio as lms
import discord
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

model = lms.llm("llama-3.1-8b-instruct")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

async def send_message(interaction, llm_response):
    user = interaction.user
    channel = await bot.fetch_channel(interaction.channel_id)

    if len(llm_response) <= 2000:
        await interaction.followup.send(llm_response)
    else:
        for chunk in split_message(llm_response):
            await interaction.followup.send(chunk)

def split_message(text, max_length=2000):
    lines = text.splitlines(keepends=True)
    chunks = []
    current_chunk = ""

    for line in lines:
        if len(current_chunk) + len(line) <= max_length:
            current_chunk += line
        else:
            chunks.append(current_chunk)
            current_chunk = line
    if current_chunk:
        chunks.append(current_chunk)

    return chunks

@bot.event
async def on_ready():
    print(f'[Discord] Logged in as {bot.user} (ID: {bot.user.id})')
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s).")
    except Exception as e:
        print(f"Error syncing commands: {e}")

@bot.tree.command(name="ask", description="Ask the bot a question")
async def ask(interaction: discord.Interaction, prompt: str):
    await interaction.response.defer()

    timestamp = datetime.now().strftime("%m-%d-%Y %H:%M:%S")
    print(f'{timestamp} {interaction.user.name}: {prompt}')
    llm_response = model.respond(prompt)
    print(f'{timestamp} LLM: {llm_response}')

    await send_message(interaction, str(llm_response))

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if bot.user in message.mentions:
        await message.reply(f'{message.author.mention} Ask me a question with the /ask command')

bot.run(TOKEN)
