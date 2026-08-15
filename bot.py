import random

import discord

import hideout


@hideout.command(
    name="echo",
    description="Repeat after you.",
)
async def echo_command(interaction: discord.Interaction, message: str):
    async with hideout.SlashCommand(interaction) as command:
        await command.require_whitelisted()
        await command.respond(message)


@hideout.command(
    name="roll",
    description="Generate a random number between 1 and 6.",
)
async def roll_command(interaction: discord.Interaction):
    async with hideout.SlashCommand(interaction) as command:
        await command.require_whitelisted()
        await command.respond(f"Your random number is {random.randint(1, 6)}")


hideout.bot.run()
