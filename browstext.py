import discord
import simpleaudio
from pathlib import Path
folder = Path(__file__).resolve().parent

async def addfunk(message):

    await addtext(message)

    await playmusic(message)

async def addtext(message):
    if message.content == 'ブルーアイズ':
        await message.channel.send('ホワイトドラゴン')
        return

async def playmusic(message):
#相対パスのディレクトリ
    if message.content == 'gyakuten':
        musicpath = str(folder) + '/soundlib/熱き決闘者たち.wav'
        wav_obj = simpleaudio.WaveObject.from_wave_file((musicpath))
        play_obj = wav_obj.play()
    if message.content == 'stop':
        simpleaudio.stop_all()
    return
