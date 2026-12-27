import os
import random
import threading
import discord
from discord import app_commands
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

class MyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.dm_messages = True
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

client = MyBot()

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')

@client.tree.command(name="hi", description="Says hi back to you")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def hi_command(interaction: discord.Interaction):
    await interaction.response.send_message("I'm here my fella's!")

@client.tree.command(name="ploudy", description="Summon Ploudy")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def ploudy_command(interaction: discord.Interaction):
    await interaction.response.send_message("I'm here my fella's!")

@client.tree.command(name="sciencefact", description="Share a fun science fact from Ploudy")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def sciencefact_command(interaction: discord.Interaction):
    facts = [
        "Ploudy : Funfact : Sun gas is Helium and Hidrogen! Becareful burning there!",
        "Ploudy : Funfact : Earth gas is Oxygen and Nitrogen! Happy Breathing!",
        "Ploudy : Science is Fun! Try To learn it! and do not forget! A_Zip is always on science olympyc- I MEAN Go learn Science to be Smart! : P"
    ]
    await interaction.response.send_message(random.choice(facts))

@client.tree.command(name="creatorfact", description="Share a fun fact about the creator from Ploudy")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def creatorfact_command(interaction: discord.Interaction):
    facts = [
        "Ploudy : they were a non-binary!",
        "Ploudy : They had a Z initial!",
        "Ploudy : They were a C4TMUN1ST"
    ]
    await interaction.response.send_message(random.choice(facts))

@client.tree.command(name="8ball", description="Ask the magic 8-ball a question")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def eightball_command(interaction: discord.Interaction, question: str):
    responses = [
        "It is certain.",
        "Without a doubt.",
        "Yes, definitely.",
        "Ask again later.",
        "Better not tell you now.",
        "Don't count on it.",
        "My sources say no.",
        "Very doubtful."
    ]
    await interaction.response.send_message(f"**Question:** {question}\n**Answer:** {random.choice(responses)}")

@client.tree.command(name="joke", description="Tell a random joke")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def joke_command(interaction: discord.Interaction):
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "What do you call a fake noodle? An impasta!",
        "Why don't skeletons fight each other? They don't have the guts."
    ]
    await interaction.response.send_message(random.choice(jokes))

@client.tree.command(name="rps", description="Play Rock, Paper, Scissors against the bot")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.choices(choice=[
    app_commands.Choice(name="Rock", value="rock"),
    app_commands.Choice(name="Paper", value="paper"),
    app_commands.Choice(name="Scissors", value="scissors")
])
async def rps_command(interaction: discord.Interaction, choice: app_commands.Choice[str]):
    bot_choice = random.choice(["rock", "paper", "scissors"])
    user_choice = choice.value
    if user_choice == bot_choice:
        outcome = "It's a tie!"
    elif (user_choice == "rock" and bot_choice == "scissors") or \
         (user_choice == "paper" and bot_choice == "rock") or \
         (user_choice == "scissors" and bot_choice == "paper"):
        outcome = "You win!"
    else:
        outcome = "I win!"
    await interaction.response.send_message(f"You chose **{user_choice}**, I chose **{bot_choice}**. {outcome}")

@client.tree.command(name="roll", description="Roll a dice")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def roll_command(interaction: discord.Interaction, sides: int = 6):
    if sides < 2:
        await interaction.response.send_message("Please pick at least 2 sides.")
        return
    result = random.randint(1, sides)
    await interaction.response.send_message(f"You rolled a **{result}** (1-{sides})!")

@client.tree.command(name="roast", description="Send a playful roast to someone")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def roast_command(interaction: discord.Interaction, user: discord.User = None):
    target = user or interaction.user
    roasts = [
        f"{target.mention}, you're the reason the gene pool needs a lifeguard.",
        f"{target.mention}, if I wanted to kill myself I'd climb your ego and jump to your IQ.",
        f"{target.mention}, you bring everyone so much joy... when you leave the room.",
        f"{target.mention}, I'd agree with you, but then we'd both be wrong."
    ]
    await interaction.response.send_message(random.choice(roasts))

if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    client.run(os.environ.get("DISCORD_TOKEN"))
