# To scrap Quotes to Scrape

# required packages
import requests
import pandas as pd 
from bs4 import BeautifulSoup

data = []
for i in range(1,11):
    # request to  Quotes to Scrape web 
    req = requests.get(f"https://quotes.toscrape.com/page/{i}")

    # extract html
    soup = BeautifulSoup(req.content , "html.parser")

    # get all quotes class html in the thoughts
    thoughts  = soup.find_all("div" , "quote")

    for thought in thoughts:
        # extract data inside tag
        text = thought.find("span" , class_ = "text").text
        author = thought.find("small" , class_ = "author").text
        
        to_tag = thought.find("a" , class_ = "tag")
       
        # append all scraped data inside data list
        data.append([text , author , to_tag])

# create data frame 
df = pd.DataFrame(data , columns= ["Thought" , "Author" , "To_tag"])

# put df inside quotes_to_scrape.csv
df.to_csv("quotes_to_scrape.csv" , index=False)



