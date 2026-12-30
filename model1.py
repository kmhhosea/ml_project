import requests
from bs4 import BeautifulSoup
import pandas as pd

url = 'https://www.worldometers.info/world-population/tanzania-population/'

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/116.0.5845.96 Safari/537.36"
}


response = requests.get(url, headers=headers)

if response.status_code != 200:
    print("Request failed:", response.status_code)
    exit()

soup = BeautifulSoup(response.content, 'html.parser')

# Safe title access
if soup.title:
    print("Title:", soup.title.text)
else:
    print("No title found")

# Wikipedia tables usually have class 'wikitable'
table = soup.find('table', class_='wikitable')

if table is None:
    print("Table not found")
    exit()

rows = table.find_all('tr')

headers = [th.text.strip() for th in rows[0].find_all('th')]

data = []
for row in rows[1:]:
    cols = [td.text.strip() for td in row.find_all('td')]
    if cols:
        data.append(cols)

df = pd.DataFrame(data, columns=headers)
print(df.head())

df.to_csv('scraped_data.csv', index=False)


