# books-scraper
A simple web scraper for books.toscrape.com to extract books details and save them into a JSON file.

## Built With

* `requests` — to fetch the web page HTML directly from the target URL
* `BeautifulSoup` (`beautifulsoup4`) — to parse HTML and extract book details
* `json` — to save the scraped data into `data.json`
* `logging` — to log script execution progress, status, and errors

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/thavidu210/books-scraper.git](https://github.com/thavidu210/books-scraper.git)
   pip install -r requirements.txt
   cd books-scraper
