# lmstudio-discord

## Installation

1. Download LM Studio (https://lmstudio.ai)
2. Install `llama-3.1-8b-instruct` in LM Studio
3. Run the LM Studio local server in the Developer tab (green terminal icon)
4. Rename `.env.example` to `.env` and add your Discord bot token to `DISCORD_TOKEN=""`
5. Create Python virtual env with `python3 -m venv venv` and install required packages with `pip install -r requirements.txt`
5. Run the bot with `python3 bot.py` and ask it questions with `/ask`