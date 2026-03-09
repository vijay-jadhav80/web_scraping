Quotes Scraper Project

This project is a simple **Web Scraping application using Python** that extracts quotes from the website **Quotes to Scrape**.

The scraper collects:
- Quote text
- Author name
- Tag related to the quote

All extracted data is stored in a **CSV file** using Pandas.

---

 Project Overview

The script sends HTTP requests to multiple pages of the website and parses the HTML content to extract quote information.

The data is then structured into a **Pandas DataFrame** and exported as a CSV file.

---

Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas

---

Project Workflow

1. Send HTTP request to the website pages
2. Parse HTML using BeautifulSoup
3. Extract quote text
4. Extract author name
5. Extract quote tag
6. Store the data in a list
7. Convert the list to a Pandas DataFrame
8. Export the data to a CSV file

---

Data Extracted

The scraper collects the following information:

| Column | Description |
|------|-------------|
| Thought | Quote text |
| Author | Author of the quote |
| To_tag | Tag associated with the quote |

