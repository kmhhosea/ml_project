import requests
from bs4 import BeautifulSoup
import os


url = "https://maktaba.tetea.org/past-papers/acsee/computerscience/ComputerScience1-F6-2024-Solutions.pdf"
response = requests.get(url)


if response.status_code == 200:
    soup = BeautifulSoup(response.content, 'html.parser')

else:
    print('Failed +tp retrieve the webpage.')
    exit()


document_link = soup.find('a', {'class': 'past-paper-link'})['href']
print('Document Link found:', document_link)

'''document_link = soup.find('a', {'class': 'past-paper-link'})['href']
# Handle relative URLs
base_url = 'https://maktaba.tetea.org/resources/form-5-6/#compsci'  # The base URL of the website
full_url = os.path.join(base_url, document_link)

print('Full URL:', full_url)'''
