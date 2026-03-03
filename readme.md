Books To Scrape – Web Scraping Project

Project Overview

This project demonstrates web scraping using Python.  
The data is scraped from the practice website:

https://books.toscrape.com/

The script extracts:

- Book Title
- Book Price
- Star Rating

The scraped data from 50 pages is stored into a CSV file using Pandas.

---

Technologies Used

- Python
- requests
- BeautifulSoup (bs4)
- pandas

---

What This Script Does

1. Sends HTTP requests to 50 pages of the website
2. Parses HTML using BeautifulSoup
3. Extracts:
   - Title (from h3 > a tag)
   - Price (from p.price_color)
   - Star Rating (from p.star-rating class)
4. Stores the data into a list
5. Converts the list into a Pandas DataFrame
6. Saves the data into `scraped_data.csv`

---

Output

The script generates a CSV file:

scraped_data.csv

Columns:
- Title
- Price
- Star_rating

---

Key Concepts Learned

- HTTP Requests using requests
- HTML parsing using BeautifulSoup
- CSS Selectors
- Handling multiple pages
- Extracting attributes from tags
- Data cleaning (removing £ symbol)
- Creating DataFrame using pandas
- Exporting data to CSV

---

Future Improvements

- Add error handling (try-except)
- Scrape availability status
- Store data in database
- Add logging
- Add user-agent headers


