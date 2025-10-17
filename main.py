import discord
import os
from dotenv import load_dotenv
import requests 
import json
import random

# load environment variables from .env file
load_dotenv()

# Use default intents
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

sad_words = ["sad", "depressed", "unhappy", "angry", "miserable", "depressing"]

compliments = [
    "You're amazing!",
    "You light up the room!",
    "You're one of a kind!",
    "You're incredibly talented!",
    "Your smile is contagious!",
    "You're stronger than you think!",
    "You make a difference!",
    "You're awesome!"
]

fun_facts = [
    "Honey never spoils. Archaeologists have found 3000-year-old honey that's still edible!",
    "Octopuses have three hearts!",
    "A group of flamingos is called a 'flamboyance'!",
    "Bananas are berries, but strawberries aren't!",
    "The shortest war in history lasted 38 minutes!",
    "A day on Venus is longer than its year!",
    "Sea otters hold hands when they sleep so they don't drift apart!"
]

# File to store encouragements
DATA_FILE = "encouragements.json"

def load_encouragements():
    """Load encouragements from file, or return defaults if file doesn't exist"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    else:
        return [
            "Cheer up!",
            "Hang it there!",
            "You are a great person!"
        ]

def save_encouragements(encouragements):
    """Save encouragements to file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(encouragements, f, indent=2)

# Load encouragements at startup
starter_encouragement = load_encouragements()

def get_quote():
    response = requests.get("https://zenquotes.io/api/random")    
    json_data = json.loads(response.text)
    quote = json_data[0]['q'] + " - " + json_data[0]['a']
    return quote

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    msg = message.content

    if msg.startswith('$inspire'):
        quote = get_quote()
        await message.channel.send(quote)
        return
    
    if msg.startswith('$new'):
        encouraging_message = msg.split('$new ', 1)[1]
        starter_encouragement.append(encouraging_message)
        save_encouragements(starter_encouragement)  # Save to file
        await message.channel.send(f'Added: "{encouraging_message}" to encouragements!')
        return
    
    if msg.startswith('$list'):
        if starter_encouragement:
            encouragement_list = "\n".join([f"{i+1}. {msg}" for i, msg in enumerate(starter_encouragement)])
            await message.channel.send(f"**Encouragement Messages:**\n{encouragement_list}")
        else:
            await message.channel.send("No encouragements added yet!")
        return
    
    if msg.startswith('$del'):
        encouragements = []
        if len(starter_encouragement) == 0:
            await message.channel.send("No encouragements to delete!")
            return
        
        try:
            index = int(msg.split('$del ', 1)[1])
            if 0 <= index < len(starter_encouragement):
                removed = starter_encouragement.pop(index)
                save_encouragements(starter_encouragement)  # Save to file
                await message.channel.send(f'Removed: "{removed}"')
            else:
                await message.channel.send(f"Invalid index! Please choose between 0 and {len(starter_encouragement)-1}")
        except (ValueError, IndexError):
            await message.channel.send("Usage: $del <index>")
        return
        
    if any(word in msg for word in sad_words):
        await message.channel.send(random.choice(starter_encouragement))

client.run(os.getenv('TOKEN'))
