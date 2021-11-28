#関数の読み込み
import browstext
import serchcardtext
# インストールした discord.py を読み込む
import discord
import random

# 自分のBotのアクセストークンに置き換えてください
TOKEN = 'ODk1OTE3MDg5MzEzOTM1Mzgw.YV_hzw.CAu0Nf4NL8iVNqnaliR6F7WfvI4'

# 接続に必要なオブジェクトを生成
client = discord.Client()

startLife_A = 8000
startLife_B = 8000

# 起動時に動作する処理
@client.event
async def on_ready():
    # 起動したらターミナルにログイン通知が表示される
    print('ログインしました')

# メッセージ受信時に動作する処理
@client.event
async def on_message(message):
#初期ライフの設定
    global lifeA
    global lifeB

    # メッセージ送信者がBotだった場合は無視する
    if message.author.bot:
        return
    # startでライフをリセット
    if message.content == 'start':
        lifeA=startLife_A
        lifeB=startLife_B
        await message.channel.send('A```fix\r\n' + str(lifeA) + '\r\n```B```css\r\n' + str(lifeB) + '\r\n```')
    
    # -+でライフを計算
    if 'a-' in message.content:
        lifemin=message.content.split('-')
        lifeA=lifeA-int(lifemin[1])
        lifeB=lifeB
        await message.channel.send('A```fix\r\n' + str(lifeA) + '\r\n```B```css\r\n' + str(lifeB) + '\r\n```')
    
    if 'a+' in message.content:
        lifemin=message.content.split('+')
        lifeA=lifeA+int(lifemin[1])
        lifeB=lifeB
        await message.channel.send('A```fix\r\n' + str(lifeA) + '\r\n```B```css\r\n' + str(lifeB) + '\r\n```')

    if 'b-' in message.content:
        lifemin=message.content.split('-')
        lifeA=lifeA
        lifeB=lifeB-int(lifemin[1])
        await message.channel.send('A```fix\r\n' + str(lifeA) + '\r\n```B```css\r\n' + str(lifeB) + '\r\n```')
    
    if 'b+' in message.content:
        lifemin=message.content.split('+')
        lifeA=lifeA
        lifeB=lifeB+int(lifemin[1])
        await message.channel.send('A```fix\r\n' + str(lifeA) + '\r\n```B```css\r\n' + str(lifeB) + '\r\n```')

    if message.content == 'a/':
        lifeA=int(lifeA/2)
        lifeB=lifeB
        await message.channel.send('A```fix\r\n' + str(lifeA) + '\r\n```B```css\r\n' + str(lifeB) + '\r\n```')

    if message.content == 'b/':
        lifeA=lifeA
        lifeB=int(lifeB/2)
        await message.channel.send('A```fix\r\n' + str(lifeA) + '\r\n```B```css\r\n' + str(lifeB) + '\r\n```')
    
    #現在のライフを返す
    if message.content == 'now':
        await message.channel.send('A```fix\r\n' + str(lifeA) + '\r\n```B```css\r\n' + str(lifeB) + '\r\n```')

    #サイコロを振る
    if message.content == 'dice':
        await message.channel.send(random.randint(1,6))
    #先攻後攻を決める
    if message.content == 'rice':
        senkou=random.randint(1,2)
        if senkou == 1:
            await message.channel.send('あなたが先行です')
        else:
            await message.channel.send('あなたが後攻です')

    #コインを投げる
    if message.content == 'coin':
        resulttext = '表'
        coinresult = random.randint(1,2)
        if coinresult == 1:
            resulttext = '表'
        if coinresult == 2:
            resulttext = '裏'
        await message.channel.send(resulttext)

    await browstext.addfunk(message)

    #検索処理へ
    if '???' in message.content:
        await serchcardtext.searchword(message)

# Botの起動とDiscordサーバーへの接続
client.run(TOKEN)
