import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from dataclasses import dataclass
from pprint import pprint

url = 'https://habr.com/ru/articles/top/daily/'


def get_url_html(html_url: str) -> str:
    res = requests.get(
        url=html_url,
        headers={
            'User-Agent': UserAgent().googlechrome,
        }
    )
    return res.text


def get_soup(html_text: str) -> BeautifulSoup:
    return BeautifulSoup(html_text, features='lxml')

@dataclass
class ArticleData:
    title: str
    views: str
    link: str


def get_all_habr_posts(soup: BeautifulSoup) -> list[ArticleData]:
    posts_data = []
    all_articles_soup = soup.find_all(name='article', class_='tm-articles-list__item')
    for article_soup in all_articles_soup:
        article_title: str = article_soup.find(name='a', class_='tm-title__link').find('span').text
        article_views = article_soup.find(name='span', class_='tm-icon-counter__value').text
        article_link = article_soup.find(name='a', class_='tm-title__link').get('href')
        posts_data.append(ArticleData(
            title=article_title,
            views=article_views,
            link=article_link,
        ))
    return posts_data


def main():
    html = get_url_html(html_url=url)
    soup = get_soup(html_text=html)
    posts = get_all_habr_posts(soup=soup)
    pprint(posts)


if __name__ == '__main__':
    main()
