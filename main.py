import argparse
from scraper import fetch_page, parse_books, BASE_URL
from utils import save_to_csv, save_to_json
import time
import logging



logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("scraper.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pages", type=int, default=1)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--min-rating", type=int, default=0)
    parser.add_argument("--min-price", type=float, default=0.0)
    parser.add_argument(
        "--format",
        choices=["csv", "json", "both"],
        default="csv",
        help="Formato de saída dos dados"
    )
    parser.add_argument(
        "--sort-by",
        choices=["price", "rating"],
        default=None,
        help="Campo para ordenação"
    )

    parser.add_argument(
        "--order",
        choices=["asc", "desc"],
        default="asc",
        help="Ordem da ordenação"
    )

    args = parser.parse_args()

    all_books = []

    for page in range(1, args.pages + 1):
        logger.info(f"Coletando página {page}...")

        url = BASE_URL.format(page)
        html = fetch_page(url)

        if not html:
            continue

        books = parse_books(html)

        for book in books:
            if args.limit and len(all_books) >= args.limit:
                break
            if book["rating"] >= args.min_rating and book["price"] >= args.min_price:
                all_books.append(book)

        if args.limit and len(all_books) >= args.limit:
            break
        time.sleep(1)

    logger.info(f"Total coletado: {len(all_books)} livros")

    if args.sort_by:
        reverse_order = True if args.order == "desc" else False

        all_books.sort(
            key=lambda book: book[args.sort_by],
            reverse=reverse_order
        )

        print(f"\nDados ordenados por {args.sort_by} ({args.order})")

    if args.format == "csv":
        save_to_csv(all_books)

    elif args.format == "json":
        save_to_json(all_books)

    elif args.format == "both":
        save_to_csv(all_books)
        save_to_json(all_books)


if __name__ == "__main__":
    main()