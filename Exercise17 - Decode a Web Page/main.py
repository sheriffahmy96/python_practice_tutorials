# Use the BeautifulSoup & requests Python packages to print out a list of all the article titles on the New York Times homepage.

import requests
from bs4 import BeautifulSoup

url = 'http://www.nytimes.com'
r = requests.get(url)
r_html = r.text
soup = BeautifulSoup(r_html, "html.parser")
titles = soup.find_all(["p"])

for tag in titles:
    text = tag.get_text(strip=True)
    if len(text.split()) > 3:
        print(text)