 # 📚 Book Scraper CLI

 A professional command-line web scraper built with Python.  
 This project demonstrates pagination handling, filtering, sorting, retry strategies, structured logging, and multi-format export (CSV & JSON).

 ---

 ## 🚀 Features

 - Pagination support
 - Global result limit
 - Filter by minimum rating
 - Filter by minimum price
 - Sorting by price or rating
 - CSV export
 - JSON export
 - Retry strategy for failed requests
 - Session-based HTTP requests
 - Custom headers (User-Agent)
 - Structured logging system

 ---

 ## 🛠 Tech Stack

 - Python 3
 - requests
 - BeautifulSoup4
 - argparse
 - logging

 ---

 ## 📦 Installation

 Clone the repository:

 ```bash
 git clone https://github.com/your-username/book_scraper.git
 cd book_scraper
 ```

 Create a virtual environment (recommended):

 ```bash
 python -m venv venv
 ```

 Activate it:

 Windows:

 ```bash
 venv\Scripts\activate
 ```

 Linux / Mac:

 ```bash
 source venv/bin/activate
 ```

 Install dependencies:

 ```bash
 pip install -r requirements.txt
 ```

 ---

 ## ▶️ Usage Examples

 Scrape 3 pages:

 ```bash
 python main.py --pages 3
 ```

 Filter by rating:

 ```bash
 python main.py --pages 5 --min-rating 4
 ```

 Filter by price:

 ```bash
 python main.py --min-price 40
 ```

 Sort by price (descending):

 ```bash
 python main.py --sort-by price --order desc
 ```

 Export JSON:

 ```bash
 python main.py --format json
 ```

 Export both CSV and JSON:

 ```bash
 python main.py --format both
 ```

 ---

 ## 📁 Output Files

 The scraper generates:

 - books.csv
 - books.json
 - scraper.log

 ---

 ## 🧠 What This Project Demonstrates

 - Clean modular architecture
 - Separation of concerns
 - Defensive scraping practices
 - Data normalization
 - CLI tool design
 - Production-style logging
 - HTTP session management with retry

 ---

 ## 📌 Future Improvements

 - Async version (aiohttp)
 - Database storage (SQLite / PostgreSQL)
 - Docker containerization
 - Unit tests
 - CI pipeline