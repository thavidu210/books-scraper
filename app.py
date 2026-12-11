import requests
from bs4 import BeautifulSoup
import json
import logging

#log file format
logging.basicConfig(
    filename='app.log',  # Name of the log file
    filemode='a',  # Append mode ('a' to append, 'w' to overwrite)
    level=logging.ERROR,  # Log messages with severity ERROR or higher
    format='%(asctime)s - %(levelname)s - %(message)s'  # Log message format
)

try:

  url ="https://books.toscrape.com/" #add url

  response = requests.get(url)
  response.raise_for_status()
  #print(response.text)
  soup=BeautifulSoup(response.text,"html.parser")

  books=soup.find_all("article",class_="product_pod")

  book_data=[]

  for book in books: 
   #print("="*50)
   product_title=book.h3.a["title"]
   product_link=url+book.div.a["href"]
   product_image=url+book.div.img["src"]
   product_rating=str(book.p["class"][1])
   price=str(book.find("p",class_="price_color").text[1:])
   stock=book.find("p",class_="instock availability").text.strip()
   #print("="*50)
  
   book_info={
       "product_title": product_title,
        "product_link": product_link,
        "product_image": product_image,
        "product_rating": product_rating,
        "price": price.replace('\u00a3',''),
        "stock": stock
     }
   book_data.append(book_info)
  #print(book_data)
  with open("data.json","w") as file:
   json.dump(book_data,file,indent=4)#indent use to spase add to file(that useful for reading)
  print("="*4+" data saved "+"="*5)

except Exception as err:
  logging.error(f"Somthing went worng!{err}")
