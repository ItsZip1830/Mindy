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

@client.tree.command(name="hi", description="Says hi back to you")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def hi_command(interaction: discord.Interaction):
    await interaction.response.send_message("HELLO!! PLOUDY IS HERE!!")

@client.tree.command(name="ploudy", description="Summon Ploudy")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def ploudy_command(interaction: discord.Interaction):
    await interaction.response.send_message("*insert goofy intro* *hello my buds*")

@client.tree.command(name="sciencefact", description="Share a fun science fact from Ploudy")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def sciencefact_command(interaction: discord.Interaction):
    facts = [
        "Funfact : Sun gas is Helium and Hidrogen! Becareful burning there!",
        "Funfact : Earth gas is Oxygen and Nitrogen! Happy Breathing!",
        "Science is Fun! Try To learn it! and do not forget! A_Zip is always on science olympyc- I MEAN Go learn Science to be Smart! : P",
        "Funfact : The modern sharks we see today first emerged around 195 million years ago, during the Jurassic period!",
        "Funfact : Cows produce a lot of methane, but as foregut fermenters, they tend to belch more than they fart. Horses, nutrias and termites are some of the animals that fart the most",
        "Funfact : Albert Einstein maintained his disbelief in the physical existence of black holes, which were predicted for the first time by his own equations, until his death in 1955",
        "Funfact : War injuries began appearing frequently in archaeological records after 8000 B.C., when humans started transitioning from nomadic life to permanent settlements.",
        "Funfact : Archaeologists have found clues that Viking and Celtic women fought in battle, but some of the clearest evidence for warrior women are the Scythians of eastern Europe and Asia, who may have served as inspiration for stories of the Amazons from ancient Greek mythology.",
        "Funfact : The largest primate was Gigantopithecus, which stood nearly 10 feet (3 m) tall and weighed around 500 pounds (230 kilograms).",
        "Funfact : Cuttlefish send waves of color across their skin to help them hunt, which makes their shape less obvious to prey.",
        "Funfact : Hundreds of millions of years ago, a mountain range known as the Transgondwanan Supermountain may have stood as tall as Mount Everest does now.",
        "Funfact : Writing has been independently invented only around four times in human history. Some scholars think India's Indus Valley script could count as a fifth, but they'll know only once it's deciphered.",
        "Funfact : Despite being farther from the sun than Mercury is, Venus is the hottest planet in the solar system.",
        "Funfact : Every second, about 100 trillion neutrinos and tens to hundreds of muons pass through your body from space.",
        "Funfact : The ancient Roman Aqua Virgo aqueduct, built in 19 B.C., still brings water to Rome today.",
        "Funfact : Elephants, parrots, dolphins and marmosets direct distinct vocalizations at specific individuals — a behavior that might suggest they give each other names.",
        "Funfact : All five nucleobases of DNA and RNA, along with 14 of the 20 amino acids used by living organisms, have been found on asteroids.",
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
        "Why don't skeletons fight each other? They don't have the guts.",
        "Why does the ant doesn't go sick? Because they had a *Ant*iBody!",
        "Why does the chicken cross the road? To get to the other side!",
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
    await interaction.response.send_message(f"You chose {user_choice}, I chose {bot_choice}. {outcome}")

@client.tree.command(name="roll", description="Roll a dice")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def roll_command(interaction: discord.Interaction, sides: int = 6):
    if sides < 2:
        await interaction.response.send_message("Please pick at least 2 sides.")
        return
    result = random.randint(1, sides)
    await interaction.response.send_message(f"You rolled a {result} (1-{sides})!")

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

@client.tree.command(name="fandom", description="i mean.. its a.. fandom?")
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.allowed_installs(guilds=True, users=True)
async def fandom_command(interaction: discord.Interaction):
    facts = [
        "Hello! i'm verity. your personal Helper friend! ask me anything, i Know everything!",
        "Who shines brighter than the Sun? It's Dandy! It’s Dandy! Hey!",
        "The Unstable SMP is the Biggest Hardcore Minecraft Server in the world, with tens of thousands of players online at any given moment. However, on Unstable, you only have one life.",
        "I know imitation is the best form of flattery, but uh-… whatever, put down a sentry here.",
        "I need Iron blocks! i'm out of bricks-... I don't wanna serounded by lava!",
        "Tell me, tell me, please Is this what I think or is it just me? Don't wake me up from this sweet little dream Where we'll be together, forever We're never gonna be apart!",
        "Can't wait to meet you! to join the animatronic family!",
        "Insert epic opening Boboiboy galax- nah, my creator known better than embarras themself!",
        "Avery, whats in your inventory?",
        "an Imperfectness..? i'm trying, I'M TRYING, I'M TRYING! - do not ask '-'",
        "My little Pony, My little pony. AaaAaaAaaA~~~",
        "You already know the deal, Number 75."
    ]
    await interaction.response.send_message(random.choice(facts))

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

if __name__ == "__main__":
    client.run(os.environ.get("DISCORD_TOKEN"))
