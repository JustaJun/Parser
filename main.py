from classes  import RequestHandler
from database import *
from bs4 import BeautifulSoup
import time
from random import randint

handler = RequestHandler()
db = CSVManager('Parsing/c2_parsed.csv')
soup = handler.run("/ratings/cefr-c2")
pagination = int(soup.find('ul', class_='page-navigator').find_all('li')[-1].text)
#print(soup.find('ul', class_='page-navigator'))
db.create_file(["en_word", "speech", "ru_words"])
for i in range(1, pagination + 1):
    soup = handler.run(f"/ratings/cefr-c2?page={i}")
    words = soup.find('ul', class_ = "word-list").find_all('li', class_ = "word-card")
    for word in words:
        en_word = word.find('span', class_ = 'spelling').text
        speech = word.find('span', class_ = 'part-of-speech').text
        list_ru_words = word.find('div', class_ = 'trs').find_all('span', attrs={'data-n-sp': True})
        ru_words = []
        for word1 in list_ru_words:
            ru_words.append(word1.text)
        ru_words = ','.join(ru_words)
        db.add_row({"en_word": en_word, "speech": speech, "ru_words": ru_words})
    time.sleep(randint(1, 5))