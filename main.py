from logic import Pokemon

import discord
from discord.ext import commands

import os
from dotenv import load_dotenv
load_dotenv(override=True)

TOKEN = os.environ.get("DISCORD_TOKEN")

intents = discord.Intents.all()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user.name} is ready")

@bot.command("go")
async def go(ctx):
    author = ctx.author.name
    if author not in Pokemon.pokemons.keys():
        pokemon = Pokemon(author)
        await pokemon.set_stats()
        Pokemon.pokemons[author] = pokemon
        image_url = await pokemon.get_image()
        if image_url:
            embed = discord.Embed()
            embed.set_image(url = image_url)
            await ctx.author.send(embed=embed)
            await ctx.author.send(await pokemon.info())
        else:
            await ctx.send("The pokemon couln't be loaded!")
            # Send sad.jpg

    else:
        info_msg = await Pokemon.pokemons[author].info()
        await ctx.send(f"Zaten bir pokemonun var\n{info_msg}")
@bot.command("söylesene")
async def info(ctx):
    await ctx.send("Say !go to start grinding for robux!😆😆😆😆😆")
@bot.command("Attack")
async def attack(ctx):
    target = ctx.message.mentions[0]
    if target:
        if target.name in Pokemon.pokemons:
            enemy = Pokemon.pokemons[target.name]
            attacker = Pokemon.pokemons[ctx.author.name]
            result = await attacker.attack(enemy)
            await ctx.send(result)
        else: 
            await ctx.send("Savaşmak için iki tarafın da pokemonu olmalı")
    else:
        await ctx.send("saldıracağın kişiyi etiketlemedin")


bot.run(TOKEN)
