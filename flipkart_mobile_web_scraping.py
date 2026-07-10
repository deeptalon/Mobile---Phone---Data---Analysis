import pandas as pd
import requests
from bs4 import BeautifulSoup

        
# #     url = "https://www.flipkart.com/search?q=mobile%20under%2050000&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page="+ str(i)


# #     response = requests.get(url)
# #     # print(response)

# #     soup = BeautifulSoup(response.content, "html.parser")
#             #     # print(soup)



# Product_Name = []
# Product_Prices = []
# Description = []
# Rating = []
# Reviews = []


# for i in range(2, 12):
#     url = f"https://www.flipkart.com/search?q=mobile%20under%2050000&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={i}"
#     response = requests.get(url)


#     soup = BeautifulSoup(response.content, "html.parser")
#     box = soup.find("div", class_ = "DOjaWF _gdgoEp")

#     names = box.find_all("div", class_ = "KzDlHZ")
#     for i in names:
#         name = i.text
#         Product_Name.append(name)
#     print(Product_Name)
#     # print(len(Product_Name))


#     prices = box.find_all("div", class_ = "Nx9bqj _4b5DiR")
#     for i in prices:
#         prices = i.text
#         Product_Prices.append(prices)
#     print(Product_Prices)
#     # print(len(Product_Prices))


#     desc = box.find_all("ul", class_ = "G4BRas")
#     for i in desc:
#         desc = i.text
#         Description.append(desc)
#     print(Description)
#     #print(len(Description))


#     rat = box.find_all("div", class_ = "XQDdHH")
#     for i in rat:
#         rat = i.text
#         Rating.append(rat)
#     print(Rating)
#     print(len(Rating))
#     #print(len(Rating))


# df = pd.DataFrame({"product Name": Product_Name, "Product Prices": Product_Prices, "Description": Description, "Rating": Rating})
# # print(df)








#     # while True:
    # np = soup.find("a", class_ = "_9QVEpD").get("href")
    # cnp = "https://www.flipkart.com" + np
    # print(cnp)

    # # url = cnp
    # response = requests.get(url)
    # soup = BeautifulSoup(response.content, "html.parser")



# import pandas as pd
# import requests
# from bs4 import BeautifulSoup
# import time

# Product_Name = []
# Product_Prices = []
# Description = []
# Rating = []
# Reviews = []

# for page_num in range(2, 12):  # Example page range
#     url = f"https://www.flipkart.com/search?q=mobile%20under%2050000&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={page_num}"
#     headers = {
#         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
#     }

#     try:
#         response = requests.get(url, headers=headers)
#         response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
#         soup = BeautifulSoup(response.content, "html.parser")
#         boxes = soup.find_all("div", class_="_1AtVbE") # A more general container class.

#         for box in boxes:
#             try:
#                 name_element = box.find("div", class_="_4rR01T") # more robust name class
#                 price_element = box.find("div", class_="_30jeq3 _1_WHN1") # more robust price class
#                 desc_element = box.find("ul", class_="_1xgFaf") # more robust description class
#                 rating_element = box.find("div", class_="_3LWZlK")
#                 review_element = box.find("span", class_="_2_R_DZ")

#                 Product_Name.append(name_element.text if name_element else "N/A")
#                 Product_Prices.append(price_element.text if price_element else "N/A")
#                 Description.append(desc_element.text if desc_element else "N/A")
#                 Rating.append(rating_element.text if rating_element else "N/A")
#                 Reviews.append(review_element.text if review_element else "0")

#             except AttributeError:
#                 print(f"Error extracting data from box on page {page_num}")

#         time.sleep(2) # rate limiting.

#     except requests.exceptions.RequestException as e:
#         print(f"Error fetching page {page_num}: {e}")

# if Product_Name: #check if list is empty
#     df = pd.DataFrame({
#         "product Name": Product_Name,
#         "Product Prices": Product_Prices,
#         "Description": Description,
#         "Rating": Rating,
#         "Reviews": Reviews
#     })

#     df.to_csv("D:/flipkart_mobile_unde_50000.csv", index=False)
#     print("Data saved to CSV.")
# else:
#     print("No data extracted.")