import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

class RequestHandler:
    def __init__(self):
        # Инициализация заголовков и куки
        self.ua = UserAgent()
        self.cookies = {
            'sufp': '2cdc1741276746992721',
            '_ym_uid': '1741436023303430676',
            '_ym_d': '1741436023',
            '_ga': 'GA1.1.1042794230.1741436023',
            '_ym_isad': '2',
            'pr_uia': '1741517051',
            '_ga_ZDW3KBMJEM': 'GS1.1.1741517020.5.1.1741517056.0.0.0',
            'pr_alsi': '5',
        }

        self.headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'ru,en;q=0.9',
            'Connection': 'keep-alive',
            # 'Cookie': 'sufp=c2bf1741072730537654; _ga=GA1.1.573565913.1741072732; _ym_uid=1741072732315252873; _ym_d=1741072732; _ym_isad=2; pr_uia=1741351634; pr_alsi=15; _ym_visorc=w; _ga_ZDW3KBMJEM=GS1.1.1741356795.9.1.1741356831.0.0.0',
            'Referer': 'https://word-by-word.ru/ratings/cefr-b1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'same-origin',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': self.ua.random,
            'sec-ch-ua': '"Not A(Brand";v="8", "Chromium";v="132", "YaBrowser";v="25.2", "Yowser";v="2.5"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
        }

    def get_html(self, response):
        # Преобразуем ответ в BeautifulSoup
        return BeautifulSoup(response, 'lxml')

    def run(self, url):
        # Выполняем запрос и возвращаем страницу
        link = f"https://word-by-word.ru{url}"
        response = requests.get(link, headers=self.headers, cookies=self.cookies)
        return self.get_html(response.text)