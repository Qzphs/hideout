import random

import discord

import hideout


@hideout.function
async def roll(interaction: hideout.Interaction):
    await interaction.reply(f"Your random number is {random.randint(1, 6)}")


@hideout.command(
    name="roll",
    description="Generate a random number between 1 and 6.",
)
async def roll_command(interaction: discord.Interaction):
    await roll(hideout.SlashCommand(interaction))


hideout.bot.run()
