# Web Product Scraper 

A Python web scraping tool that extracts product information (Name, Price, Ratings) from Flipkart search results and appends the data to a CSV file.

##  Features
- **Data Extraction:** Scrapes Product Name, Price, and Star Ratings.
- **CSV Support:** Automatically creates `products.csv` if it doesn't exist, and **appends** new data if it does.
- **Error Handling:** Handles missing ratings or prices (e.g., "No Rating" or "0") to prevent crashes.
- **Anti-Bot Evasion:** Uses a User-Agent header to mimic a real browser and bypass basic 403 Forbidden errors.

##  Technologies Used
- **Python 3.x**
- **BeautifulSoup4** (For parsing HTML)
- **Urllib** (Standard Python library for HTTP requests)

