import os 
from bs4 import BeautifulSoup as soup
from urllib.request import Request, urlopen

my_url = "https://www.flipkart.com/search?q=iphone&page=4"

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.159 Safari/537.36'}
req = Request(my_url, headers=headers)

uClient = urlopen(req)
page_html = uClient.read()
uClient.close()

page_soup = soup(page_html, "html.parser")

containers = page_soup.find_all("div", {"class": "nZIRY7"}) 
print(f"Found {len(containers)} items")

filename = "products.csv"
file_exists = os.path.isfile(filename)
f = open(filename, "a", encoding="utf-8") 
if not file_exists:
    headers = "Product_Name, Pricing, Ratings\n"
    f.write(headers)

for container in containers:
    product_name = container.div.img["alt"]
    price_container = container.find_all("div", {"class": "hZ3P6w DeU9vF"})
    if len(price_container) > 0:
        price = price_container[0].text.strip()
        final_price = price.replace(",", "") 
    else:
        final_price = "0"

    rating_container = container.find_all("div", {"class": "MKiFS6"})
    if len(rating_container) > 0:
        rating = rating_container[0].text
    else:
        rating = "No Rating"

    print("Product_Name: " + product_name)
    print("Price: " + final_price)
    print("Ratings: " + rating)
    print("-" * 30) 
    clean_name = product_name.replace(",", "|") 
    write_line = clean_name + "," + final_price + "," + rating + "\n"
    f.write(write_line)

f.close() 
print("Data appended to products.csv successfully!")