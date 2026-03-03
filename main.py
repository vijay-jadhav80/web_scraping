# Import required libraries
import requests              # To send HTTP request to website
from bs4 import BeautifulSoup  # To parse HTML content
import pandas as pd          

items = []

# Loop through 50 pages of the website
for i in range(1, 51):
    
    # Send GET request to each page
    content = requests.get(f"https://books.toscrape.com/catalogue/page-{i}.html", timeout=5)

    # Parse the HTML content using BeautifulSoup
    soup = BeautifulSoup(content.text, "html.parser")
    
    # Select all book articles from page
    articles = soup.select("article.product_pod")

    # Loop through each book
    for article in articles:
        
        # Extract book title
        title = article.find("h3").find("a")["title"]
        
        # Extract book price (remove £ symbol)
        price = article.select_one("p.price_color").text.split("£")[1]
        
        # Extract rating class (e.g., One, Two, Three, Four, Five)
        element_rat = article.select_one("p.star-rating")
        rating = element_rat['class'][1]
        
        # Append data into list
        items.append([title, price, rating])

# Create DataFrame from scraped data
df = pd.DataFrame(items, columns=["Title", "Price", "Star_rating"])

# Save DataFrame into CSV file
df.to_csv("scraped_data.csv", index=False)

# Print success message
print("Web scraping completed successfully. Data saved in scraped_data.csv file.")