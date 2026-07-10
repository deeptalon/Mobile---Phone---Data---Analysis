import pandas as pd
import requests
from bs4 import BeautifulSoup
import time

# Creating empty lists to store the data
Product_Name = []
Product_Prices = []
Description = []
Rating = []

# Loop through the pages
for page in range(1, 5):  # Loop through pages 1 to 4
    # URL of the page to scrape
    url = f"https://www.flipkart.com/search?q=refrigerator+under+25000+lg&as=on&as-show=on&otracker=AS_Query_OnlineSuffix_7_24_na_na_na&otracker1=AS_Query_OnlineSuffix_7_24_na_na_na&as-pos=7&as-type=RECENT&suggestionld=refrigerator+under+25000+Ig&requestId=6104a570-1dfa-4fec-c58cc0bdde37&as-searchtext=refrigerator+under+25000&page={page}"

    # Send a GET request to the URL
    response = requests.get(url)

    # Check if the request was successful
    if response.status_code == 200:
        # Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.content, "html.parser")

        # Find the main container for all products
        products = soup.find_all("div", class_="_1AtVbE")  # Update class name if necessary

        # Loop through each product
        for product in products:
            # Extract product name
            name = product.find("div", class_="_4rR01T")  # Update class name if necessary
            if name:
                Product_Name.append(name.text.strip())
            else:
                Product_Name.append("N/A")

            # Extract product price
            price = product.find("div", class_="_30jeq3 _1_WHN1")  # Update class name if necessary
            if price:
                Product_Prices.append(price.text.strip())
            else:
                Product_Prices.append("N/A")

            # Extract product description
            desc = product.find("ul", class_="_1xgFaf")  # Update class name if necessary
            if desc:
                desc_text = [item.text.strip() for item in desc.find_all("li")]
                Description.append(", ".join(desc_text))
            else:
                Description.append("N/A")

            # Extract product rating
            rating = product.find("div", class_="_3LWZlK")  # Update class name if necessary
            if rating:
                Rating.append(rating.text.strip())
            else:
                Rating.append("N/A")

        # Add a delay between requests to avoid being blocked
        time.sleep(2)

    else:
        print(f"Failed to load page {page}. Status code: {response.status_code}")
        break

# Create a DataFrame from the collected data
df = pd.DataFrame({
    "Product Name": Product_Name,
    "Product Price": Product_Prices,
    "Description": Description,
    "Rating": Rating
})

# Save the DataFrame to a CSV file
df.to_csv("D:/refrigerator.csv", index=False)
print("Data saved to refrigerator.csv")