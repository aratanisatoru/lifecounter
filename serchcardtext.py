from logging import setLoggerClass
import discord

from urllib import request
import urllib.parse
import re


async def searchword(message):

    search_word = message.content
    search_word = search_word.replace('???','')
    #検索結果が一件もなし
    if(search_word==''):
        await message.channel.send('検索ワードがありません')
        return
    card_text = ""
    text=""
    i = 1
    #ページングの上限まで無限ループしてカード情報を取得
    while True:
        searchurl = 'https://yugioh-list.com/searches/result/page:'+str(i)+'?keyword='+search_word+'&keyword1=0&keyword1=1&keyword2=0&keyword2=1&keyword3=0'
        response = request.urlopen(urllib.parse.quote(searchurl, safe=':=/?&'))
        content = response.read()
        response.close()
        html = content.decode()
        title_result = re.findall(r'id=.*title=.*</a>', html)
        syurui_result = re.findall(r'<td colspan="2">[\s\S]*?</tr>', html)
        cardtext_result = re.findall(r'<span class="card_txt">.*</span>', html)
        addtext_result = re.findall(r'<td colspan="2">[\s\S]*?</tr>[\s\S]*?</tr>', html)

        if not title_result:
            break
        if i == 50:
            break
        for title_search, card_text, syurui, addtext in zip(title_result, cardtext_result, syurui_result, addtext_result):
            split_result = title_search.split('" >')[1]
            title_result = split_result.replace('</a>', '')
            card_text = card_text.replace('<span class="card_txt">', '')
            card_text = card_text.replace('</span>', '')
            card_text = card_text.replace('</a>', '')
            card_text = card_text.replace('<br />', '\r\n')
            card_text = re.sub(r'<.*?>', '', card_text)
            syurui = syurui.replace('<br />', ',')
            syurui = re.sub(r'\n', '', syurui)
            syurui = re.sub(r'\t', '', syurui)
            syurui = re.sub(r'<.*?>', '', syurui)
            if 'モンスター' in syurui:
                addtext = re.sub(r'\n', '', addtext)
                addtext = re.sub(r'\t', '', addtext)
                addtext = re.sub(r'<td colspan="2">.*?alt="', '\r\n属性：', addtext)
                addtext = re.sub(r'" width.*?</a>.*?">', '\r\nレベル・ランク:', addtext)
                addtext = re.sub(r'</td>.*?type_id.*?">', '\r\n種族:', addtext)
                addtext = re.sub(r'</a>.*?">', '\r\n攻撃力:', addtext)
                addtext = re.sub(r'</td>.*?">', '\r\n守備力:', addtext)
                addtext = re.sub(r'<.*?>', '', addtext)
            else:
                addtext = ""
            text='\r\n種類：'+syurui+addtext+'\r\n'+card_text+'\r\n'

            embed = discord.Embed(title=title_result, description=text)
            await message.channel.send(embed=embed)

            i = i+1

            if i == 50:
                await message.channel.send('検索件数の上限に達しました')
                break
    return
