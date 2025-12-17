# Using requests & BeautifulSoup, print the full text of the article in: http://www.vanityfair.com/society/2014/06/monica-lewinsky-humiliation-culture.
# The article is long, so it is split up between 4 pages. 
# Your task is to print out the text to the screen so that you can read the full article without having to click any buttons.

# The entire text of the article is on this single page - no need to move to another URL. The text is placed inside “hidden containers” that are just set to invisible.
# It seems that article text comes inside p elements that are inside div elements of class body that are inside div elements that have classes parbase and cn_text. 
# But it also seems that there are other things like hyperlinks and article comments also fall inside this structure.
# When you select for this in BeautifulSoup, the first 7 elements that come out are links and the introduction, so we just want to ignore those.        
# CSS selectors are complex, and it's best to do some practice & look for sources dabbling with BeautifulSoup & figuring out how CSS selectors behave.

import requests
from bs4 import BeautifulSoup
import json

def func():
    url = 'http://www.vanityfair.com/society/2014/06/monica-lewinsky-humiliation-culture'
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    scripts = soup.find_all('script', type='application/ld+json')

    for script in scripts:
        data = json.loads(script.text) #parse JSON
        if 'articleBody' in data:
            article_text = "\n" + "="*50 + "\n"
            article_text += data['articleBody'].replace('\n', ' ')
            article_text += "\n" + "="*50 + "\n"
            return article_text

func()