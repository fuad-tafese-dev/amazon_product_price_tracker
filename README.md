# Amazon Price Tracker

This is a Python script that watches the price of a product on Amazon and emails me when it drops below my target price. I built it while learning web scraping with BeautifulSoup.

The script requests the product page with browser-like headers, finds the price on the page, and converts it to a number. If the price is below my target, it sends me an email through Gmail with the product link so I can buy it before the price goes back up.

## How to run it

You need Python:

```
pip install requests beautifulsoup4 lxml
python main.py
```

Set your own product URL, target price, and email values (`my_email`, `password`, `to_email`) first. Important: keep your email password in an environment variable or a local file that is not committed to GitHub — never push real passwords to a public repo.

Fuad Tafese — github.com/fuad-tafese-dev
