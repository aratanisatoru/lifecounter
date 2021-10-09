import discord

async def addfunk(message):

    await addtext(message)

async def addtext(message):
    if message.content == 'ブルーアイズ':
        await message.channel.send('ホワイトドラゴン')
        return

