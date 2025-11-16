import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.imdb.com/chart/top/?ref_=nv_mv_250"

headers ={
    "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}
response = requests.get(url,headers=headers)
soup = BeautifulSoup(response.text,'html.parser')

# first_movie = soup.find('div', class_ = "sc-fc35a1ef-0")
# print(first_movie.text)

all_movie_info = soup.find_all('div', class_ = "sc-fc35a1ef-0 hTMtRz")

titles =[]
years = []
ratings=[]
links = []

for movie in all_movie_info[:25]:
    title_tag = movie.find('h3',class_ = "ipc-title__text ipc-title__text--reduced")
    title = title_tag.text.strip() if title_tag else "N/A"

    year_tag = movie.find('span',class_ = "sc-caa65599-7 eeMIpC cli-title-metadata-item")
    year = year_tag.text.strip('()') if year_tag else "N/A"

    rating_tag = movie.find('span',class_= "ipc-rating-star--rating")
    rating = rating_tag.text if rating_tag else "N/A"

    link = "https://www.imdb.com" + movie.find('a')['href']
    print(title, year, rating, link)

    titles.append(title)
    years.append(year)
    ratings.append(rating)
    links.append(link)

df = pd.DataFrame({
    "titles" : titles,
    "year" : years,
    "ratings" : ratings,
    "links" : links
})

print(df.head())

df.to_csv(r"C:\Users\Hp\Desktop\web scraping\practice.py file output in csv file\movies.csv",index=False)
print("csv file saved sucessfully!")