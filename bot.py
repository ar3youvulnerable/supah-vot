import os
import discord
from discord.ext import commands
from datetime import timezone

PREFIX = "s"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print(f"Prefix: {PREFIX}")
    print("Bot is ready.")


@bot.command(name="com", help="Show the available bot commands.")
async def com(ctx):
    embed = discord.Embed(
        title="Supah Powers",
        description=(
            "`scom` — show this help message\n"
            "`sping` — check the bot's latency\n"
            "`scheck [@member]` — show basic account information"
        ),
        color=discord.Color.blurple(),
    )
    await ctx.reply(embed=embed, mention_author=False)


@bot.command(name="ping", help="Check the bot's latency.")
async def ping(ctx):
    latency_ms = round(bot.latency * 1000)
    await ctx.reply(f"Pong! `{latency_ms} ms`", mention_author=False)


@bot.command(name="check", help="Show basic information about a member.")
async def check(ctx, member: discord.Member = None):
    member = member or ctx.author
    created = member.created_at.strftime("%Y-%m-%d %H:%M:%S UTC")

    embed = discord.Embed(
        title="User information",
        color=discord.Color.blurple(),
    )
    embed.add_field(name="Username", value=member.name, inline=True)
    embed.add_field(name="Display name", value=member.display_name, inline=True)
    embed.add_field(name="User ID", value=str(member.id), inline=False)
    embed.add_field(name="Account created", value=created, inline=False)

    if member.display_avatar:
        embed.set_thumbnail(url=member.display_avatar.url)

    await ctx.reply(embed=embed, mention_author=False)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.reply("A required argument is missing. Use `scom` for help.", mention_author=False)
        return
    if isinstance(error, commands.BadArgument):
        await ctx.reply("I couldn't understand that argument.", mention_author=False)
        return
    raise error


def main():
    token = os.getenv("DISCORD_BOT_TOKEN")
    if not token:
        raise SystemExit(
            "Missing DISCORD_BOT_TOKEN. Copy .env.example to .env and add your bot token."
        )
    bot.run(token)


if __name__ == "__main__":
    main()
