import json

import aiohttp
import discord

with open("config.json", "r") as f:
    config = json.load(f)

BOT_TOKEN = config["bot_token"]
CHANNEL_WEBHOOKS = {int(k): v for k, v in config["channels"].items()}

client = discord.Client()


@client.event
async def on_ready():
    print(f"Ready: {client.user}")


@client.event
async def on_message(message):
    # Only check if the channel is in our webhook mapping
    if message.channel.id not in CHANNEL_WEBHOOKS:
        return

    # Collect everything
    parts = []

    if message.content:
        parts.append(message.content)

    # Attachments
    parts.extend(attachment.url for attachment in message.attachments)

    # Stickers
    for sticker in message.stickers:
        if sticker.url:
            parts.append(sticker.url)

    async with aiohttp.ClientSession() as session:
        webhook = discord.Webhook.from_url(
            CHANNEL_WEBHOOKS[message.channel.id], session=session
        )

        # Send text content
        if parts:
            await webhook.send(
                content="\n".join(parts),
                username=message.author.display_name,
                avatar_url=message.author.avatar.url if message.author.avatar else None,
                allowed_mentions=discord.AllowedMentions.none(),
                embeds=[e for e in message.embeds if e.type in ["rich", "article"]],
            )
        # Handle case with only embeds
        elif message.embeds:
            await webhook.send(
                username=message.author.display_name,
                avatar_url=message.author.avatar.url if message.author.avatar else None,
                allowed_mentions=discord.AllowedMentions.none(),
                embeds=[e for e in message.embeds if e.type in ["rich", "article"]],
            )


client.run(BOT_TOKEN)
