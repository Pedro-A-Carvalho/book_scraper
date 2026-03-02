import aiohttp
import asyncio
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


async def fetch_page(session, url):
    async with session.get(url) as response:
        return await response.text()


def parse_books(html):
    soup = BeautifulSoup(html, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    results = []

    for book in books:
        title = book.h3.a["title"]
        price_text = book.find("p", class_="price_color").text
        price = float(price_text.replace("£", "").replace("Â", ""))

        rating_text = book.find("p", class_="star-rating")["class"][1]

        rating_map = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5
        }

        rating = rating_map.get(rating_text, 0)

        results.append({
            "title": title,
            "price": price,
            "rating": rating
        })

    return results


async def main(pages=5):
    async with aiohttp.ClientSession() as session:
        tasks = []

        for page in range(1, pages + 1):
            url = BASE_URL.format(page)
            tasks.append(fetch_page(session, url))

        html_pages = await asyncio.gather(*tasks)

        all_books = []

        for html in html_pages:
            all_books.extend(parse_books(html))

        print(f"Total coletado (async): {len(all_books)} livros")


if __name__ == "__main__":
    asyncio.run(main())