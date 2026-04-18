import requests
from bs4 import BeautifulSoup

response = requests.get("https://www.google.com")

# print(response.text)

soup = BeautifulSoup(response.text, 'html.parser')

for heading in soup.find_all("h1"):
    print(heading.text)