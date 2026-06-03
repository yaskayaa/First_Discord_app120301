import asyncio
import random
import time

import discord
from discord.ext import commands
import logging
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv('DISCORD_TOKEN')
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='+', intents=intents)

roles_list = ["coolrole"]  # Replace with actual role names you want to assign

@bot.event
async def on_ready():
    print(f"{bot.user.name} is ready!")

@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the server, {member.name}!")

@bot.event
async def on_message(message):
    list_of_banned_words = ["badword1", "badword2", "badword3"]  # Replace with actual banned words

    if message.author == bot.user:
        return

    if any(banned_word in message.content.lower() for banned_word in list_of_banned_words):
        await message.delete()
        await message.channel.reply(f"{message.author.mention}, please watch your language!")

    await bot.process_commands(message)

@bot.command(name='ping')
async def ping(ctx):
    await ctx.reply('Pong!')

@bot.command(name='hello')
async def hello(ctx):
    await ctx.reply(f"Hello, {ctx.author.mention}! :3")

@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=roles_list[0]) # Replace with logic to select the appropriate role
    if role:
        await ctx.author.add_roles(role)
        await ctx.reply(f"{ctx.author.mention}, you have been assigned the role: {role.name}")
    else:
        await ctx.reply(f"Role not found. Please make sure the role exists and try again!!")

@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name=roles_list[0]) # Replace with logic to select the appropriate role
    if role:
        await ctx.author.remove_roles(role)
        await ctx.reply(f"{ctx.author.mention}, the role: {role.name} has been removed from you.")
    else:
        await ctx.reply(f"Role not found. Please make sure the role exists and try again!!")

@bot.command()
async def rockpaperscissors(ctx):
    rock_paper_scissors = ["rock", "paper", "scissors"]
    await ctx.send("Let's play Rock, Paper, Scissors! Type your choice (rock, paper, or scissors).")
    if ctx.author == bot.user:
        return
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel and m.content.lower() in rock_paper_scissors
    try:
        user_choice = await bot.wait_for('message', check=check, timeout=30.0)
        bot_choice = random.choice(rock_paper_scissors)
        await ctx.send(f"You chose {user_choice.content.lower()}, I chose {bot_choice}.")

        if user_choice.content.lower() == bot_choice:
            await ctx.send("It's a tie!")
        elif (user_choice.content.lower() == "rock" and bot_choice == "scissors") or \
             (user_choice.content.lower() == "paper" and bot_choice == "rock") or \
             (user_choice.content.lower() == "scissors" and bot_choice == "paper"):
            await ctx.send("You win!")
        else:
            time.sleep(1)  # Adding a small delay for dramatic effect
            await ctx.send("I win! >:3 *hehe*")
    except asyncio.TimeoutError:
        await ctx.send("You took too long to respond! Please try again.")
    finally:
        time.sleep(1)
        await ctx.send("Aw, thanks for playing! :3")

@bot.command()
async def poll(ctx,*, question):
    embed = discord.Embed(title="Poll", description=question)
    Poll_message = await ctx.send(embed=embed)
    await Poll_message.add_reaction("✅")
    await Poll_message.add_reaction("❌")

@bot.command()
async def timer(ctx, time_in_seconds: int):
    await ctx.send(f"Timer started for {time_in_seconds} seconds! ⏳")
    await asyncio.sleep(time_in_seconds)
    await ctx.send(f"Time's up, {ctx.author.mention}! ⏰")

@bot.command()
async def coinflip(ctx):
    result = random.choice(["Heads", "Tails"])
    await ctx.send(f"The coin landed on: {result}!")

@bot.command()
async def saysomething(ctx,):
    await ctx.send("What the gub")

@bot.command()
async def funfacts(ctx):
    fun_facts = [
        "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3,000 years old and still perfectly edible!",
        "Octopuses have three hearts. Two pump blood to the gills, while the third pumps it to the rest of the body.",
        "Bananas are berries, but strawberries aren't. Botanically speaking, a berry is a fruit produced from the ovary of a single flower with seeds embedded in the flesh.",
        "The Eiffel Tower can be 15 cm taller during the summer due to thermal expansion of the metal.",
        "A group of flamingos is called a 'flamboyance'.",
        "Wombat poop is cube-shaped. This unique shape helps prevent the poop from rolling away and allows wombats to mark their territory effectively."
    ]
    await ctx.send(random.choice(fun_facts))

@bot.command()
async def sendrandomgif(ctx):
    gifs = [
        "https://media.giphy.com/media/3o6Zt481isNVuQI1l6/giphy.gif",
        "https://media.giphy.com/media/l0MYt5jPR6QX5pnqM/giphy.gif",
        "https://media.giphy.com/media/26ufdipQqU2lhNA4/giphy.gif",
        "https://media.giphy.com/media/3oEjI6SIIHBdRxXI40/giphy.gif",
        "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif",
        "https://images-ext-1.discordapp.net/external/l43KgEXWy2V23H7znOYmdahyCG0St-W_TnoJneNEJ5Y/https/media.tenor.com/wrhkMa-K8G0AAAPo/optical-illusion-cubes-are-not-moving.mp4"
    ]
    await ctx.send(random.choice(gifs))

@bot.command()
async def isthisguycool(ctx):
    result = random.choice(["Yes, this guy is super cool! :3", "No, this guy is not cool. :c"])
    await ctx.send(result)

@bot.command()
async def tictactoe(ctx):
    board = ["()" for _ in range(9)]
    current_player = "X"
    current_bot_player = "O"

    def check_winner():
        for _ in range(3):
            #checks Cross and Diagonal
            if board[0] == board[4] == board[8] != "()":
                return board[0]
            if board[2] == board[4] == board[6] != "()":
                return board[2]
            #checks Rows
            if board[0] == board[1] == board[2] != "()":
                return board[0]
            if board[3] == board[4] == board[5] != "()":
                return board[3]
            if board[6] == board[7] == board[8] != "()":
                return board[6]
            #checks Columns
            if board[0] == board[3] == board[6] != "()":
                return board[0]
            if board[1] == board[4] == board[7] != "()":
                return board[1]
            if board[2] == board[5] == board[8] != "()":
                return board[2]
        
            if all(space != "()" for space in board):
                return "Tie"
            return None

    def print_board():
        return (
        f"{board[0]} | {board[1]} | {board[2]}\n"
        f"{board[3]} | {board[4]} | {board[5]}\n"
        f"{board[6]} | {board[7]} | {board[8]}")
    
    await ctx.reply("Let's play Tic Tac Toe! You are X and I am O. Type the number corresponding to the position you want to place your X (1-9).")
    await ctx.send(print_board())
    if ctx.author == bot.user:
        return
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel and m.content.isdigit() and 1 <= int(m.content) <= 9 and board[int(m.content) - 1] == "()"
    for _ in range(9):
        try:
            while check_winner() is None:
                user_move = await bot.wait_for('message', check=check, timeout=20.0)
                board[int(user_move.content) - 1] = current_player
                await ctx.send(print_board())
                if check_winner() == current_player:
                    await ctx.reply("Congratulations, you win! :3")
                    return
                if check_winner() == "Tie":
                    await ctx.reply("It's a tie!")
                    return
                bot_move = random.choice([i for i in range(9) if board[i] == "()"])
                board[bot_move] = current_bot_player
                await ctx.send(print_board())
                if check_winner() == current_bot_player:
                    await ctx.reply("I win! Better luck next time! >:3")
                    return
                if check_winner() is None:
                    await ctx.reply("Your turn! Type the number corresponding to the position you want to place your X (1-9).")
        except asyncio.TimeoutError:
            await ctx.send("You took too long to respond! Please try again.")
            return
        finally:
            time.sleep(1)
            await ctx.send("Thanks for playing! :3")

bot.run(token)