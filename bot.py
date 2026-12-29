import os
import random
import discord
from discord import app_commands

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

@client.tree.command(name="sync", description="Force sync slash commands")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def sync_command(interaction: discord.Interaction):
    await interaction.response.defer(ephemeral=True)
    if interaction.guild:
        client.tree.copy_global_to(guild=interaction.guild)
        await client.tree.sync(guild=interaction.guild)
    await client.tree.sync()
    await interaction.followup.send("Slash commands synced! Refresh Discord (Ctrl+R or restart app) if they don't appear right away.", ephemeral=True)

@client.tree.command(name="ploudyfact", description="Ploudy personal facts! '-'")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def ploudyfact_command(interaction: discord.Interaction):
    facts = [
        "Ploudy is trans gender! but prefers he/him!",
        "Ploudy is 23 years old :D and ploudy's birthday is.. 8/06!",
        "Ploudy loves dream core! :3",
        "Many people says Ploudy is childlish! >:(",
        "Ploudy is canonly from Germany!",
        "Ploudy full name is Ploudy Waffery nny!",
        "Ploudy favorite Unstable character is Pestopasta!",
        "Ploudy evil twin is Floudy!",
        "Ploudy loves cheesecake! yum yum yum!",
        "Ploudy favorite color is white and red!",
        "Ploudy prefers wearing tiara than a crown :0",
        "Ploudy is a bunny! insert bunny sound",
        "Ploudy likes white tulip :0 its so pretty!",
        "Ploudy likes white terracota on Minecraft!",
        "Ploudy can play violin and piano!",
        "Ploudy is 90% Pride and 10% envy :0!",
        "Ploudy is 50% charity, 30% patience, and 20% Gratitude!",
        "Ploudy likes saparata! saparata is :D and Ploudy is :P!",
        "Ploudy is 173Centimeter height and 68 Kilogram!"
    ]
    await interaction.response.send_message(random.choice(facts))

@client.tree.command(name="comfort", description="some comforting word for you!")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def comfort_command(interaction: discord.Interaction):
    facts = [
        "You are strong enough to keep your sanity..",
        "its no use on remembering past, update yourself!",
        "Stay strong.",
        "don't try being someone. Be yourself",
        "everyone is better than you, but you are better being yourself.",
        "don't think about people judgement, they were jealous of you.",
        "you are born to be happy, so don't try to selfkill.",
        "never overthink anyone's choice, think about your choice and path of life",
        "learn to love yourself, before learning to love someone else.",
        "Think about your ability, don't force yourself to do something to can't.",
        "if you're not in the mood, tell them.",
        "no one understand you enough but you.",
        "pick someone is loyal to you if you do not want to be betrayed",
        "life is not forever.",
        "calm yourself..",
        "never hurt someone.. they might comeback for revenge.."
    ]
    await interaction.response.send_message(random.choice(facts))

@client.tree.command(name="creatorfact", description="Share a fun fact about the creator from Ploudy")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def creatorfact_command(interaction: discord.Interaction):
    facts = [
        "Zippy is the most helpfull person i've ever seen!",
        "Zippy is a bestfried of Finnn or should i call *sydney*?",
        "Zippy likes dinosaurs! especially the cute Quetzalqoatlus!",
        "Zippy does not stand a arguement.. please do not force them..",
        "Zippy is a kind hearted one! but corrupted by verbal bullying..",
        "Zippy deeply trust their friend! especially when they help them!",
        "Zippy name is actually ispirated by Fundamental Paper Education character named 'Zip'!",
        "Zippy loves making funfact and making a storyline! how lovely creator!",
        "Zippy is more like a bot! thats why they keep updating!",
        "Zippy favorite flower is Geranium! and the color is blue!",
        "Never ask 'what happend after you got banned from dreamland' to zippy..",
        "Zippy favortie animal is a crow, chicken, parrot, and tiger!",
        "Zippy always think that SquareOne is a fandom",
        "Zippy loves the color orange,green, yellow, and red! :D",
        "Zippy is a muslim! but they respect other religion event!",
        "Hawari is one of Zippy friend! he notice first when zippy is crying..",
        "Zippy fictional parent is three! black is for Mr.Specky, yellow triangle is for Mr.Triangle, and soft yellow is for Mrs.Goofie!",
        "Zippy likes Flamefrags!",
        "Zippy does not have minecraft yet, but soon enough they will have one!",
        "Zippy want to meet Flamefrags! they just couldn't stand a conversation! >_<",
        "C4TMUN1ST Base on Zippy mind is at a snow tundra!",
        "The reason why Zippy make a fact that geranium grow on snow is because they last met Helper on a snowy biome..",
        "Zippy is AroAce! and they does not like romantic or sexual attraction!",
        "Zippy hates people outside. never ask why.",
        "Zippy Can't pvp! thats why they liked Flamefrags!",
        "Zippy is a psycho",
        "Zippy hates meeting stranger! ew, ew, ew!!!",
        "Zippy likes helping!",
        "Zippy always dreamed on they sleep that they met flamefrags and get his signature!!",
        "Zippy can do almost everything! they were just lazy :P",
        "Zippy is 100% wrath. they looked like they were fine.. but behind.. uh..",
        "BECAREFUL OF ZIPPY- A-.. HEL-.. Hello my friend! zippy is So so kind!!",
        "Zippy = IM_lagging!",
        "Zippy first game name is Demonic_faw",
        "Zippy's boss is Demonic_Killer!",
        "Zippy likes playing chess!",
        "Zippy is indonesian, but they hates their country.. do not ask..",
        "Zippy made Floudy to punish me! bad creator >:(",
        "Zippy birthday is 4/12 !!!"
    ]
    await interaction.response.send_message(random.choice(facts))


if __name__ == "__main__":
    client.run(os.environ.get("DISCORD_TOKEN"))
