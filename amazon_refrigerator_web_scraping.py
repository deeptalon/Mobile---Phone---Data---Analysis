# Required Libraries: pandas, requests, Beautifulsoup
import pandas as pd
import requests
from bs4 import BeautifulSoup
import time


# creating empty list to store the data
Product_Name   = []
Product_Prices = []
Description    = []
Rating         = []


# loop through the pages
for page in range(1,5):
    # URL of the page to scrape
    url = f"https://www.flipkart.com/search?q=refrigerator+under+25000+lg&as=on&as-show=on&otracker=AS_Query_OnlineSuffix_7_24_na_na_na&otracker1=AS_Query_OnlineSuffix_7_24_na_na_na&as-pos=7&as-type=RECENT&suggestionld=refrigerator+under+25000+Ig&requestId=6104a570-1dfa-4fec-c58cc0bdde37&as-searchtext=refrigerator+under+25000&page={page}"


    # send a GET requests to thw url
    response = requests.get(url)

    # check if the request was successful
    if response.status_code == 200:
        # parse the whole HTML page using BeautifulSoup
        soup = BeautifulSoup(response.content, "html.parser")
        boxes = soup.find_all("div", class_ = "_1AtVbE")
        # find the main div where all the products name are present
        names = boxes.find_all("div", class_ = "_1AtVbE")

        if names:
            for i in names:
                name = i.text.strip()
                Product_Name.append(name)
                print(Product_Name)
                print(len(Product_Name))
        else:
            print("No products found. web page structue may be changed")

        # find the main div where all the products prices are present
        prices = boxes.find_all("div", class_ = "Nx9bqj _4b5DiR")

        if prices:
            for i in prices:
                price = i.text.strip()
                Product_Prices.append(price)
                print(Product_Prices)
                print(len(Product_Prices))
        else:
            print("No prices found. web page structue may be changed")

        # find the main div where all the products description are present
        desc = boxes.find_all("ul", class_ = "G4BRas")

        if desc:
            for i in desc:
                desc_text = [item.text.strip() for item in i.find_all("li")] 
                Description.append(desc)
                print(Description)
                print(len(Description))
        else:
            print("No description found. web page structue may be changed")

        # find the main div where all the products rating are present
        rar = boxes.find_all("div", class_ = "XQDdHH")
        
        if rar:
            for i in rar:
                rat = i.text.strip()
                Rating.append(rar)
                print(Rating)
                print(len(Rating))
        else:
            print("No rating found. web page structue may be changed")

    else:
        print(f"Failed to load the page. response code {response.status_code}")
        break

# create a dictionary of the data
df = pd.DataFrame({"Product Name": Product_Name, "Product Price": Product_Prices, "Description": Description, "Rating": Rating})
print(df)
df.to_csv("refrigerator.csv", index = False)