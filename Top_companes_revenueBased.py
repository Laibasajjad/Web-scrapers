from bs4 import BeautifulSoup
import requests
import pandas as pd

url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"
#user agent
headers = {
    "User-Agent": "Mozilla/5.0 (compatible; MyWebScraper/1.0)"
}

page = requests.get(url,headers=headers)

soup = BeautifulSoup(page.text,'html.parser')

# table = soup.find_all('table')[0]  less reliable 

tables = soup.find('table', class_='wikitable sortable') #more reliable

# print(tables)

world_titles = tables.find_all('th')
# print(world_titles)


world_table_titles = [title.text.strip() for title in world_titles]
print(world_table_titles)

df = pd.DataFrame(columns = world_table_titles)
print(df)


col_data = tables.find_all('tr')
for rows in col_data[1:]:
    row_data = rows.find_all('td')
    ind_row_data = [data.text.strip() for data in row_data]
    print(ind_row_data)

    length = len(df)
    df.loc[length] = ind_row_data


print(df)
df.to_csv(r'C:\Users\Hp\Desktop\web scraping\practice.py file output in csv file\companies.csv',index = False)
print("CSV File saved succesfully!")