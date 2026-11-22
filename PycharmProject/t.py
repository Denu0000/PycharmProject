import requests
from bs4 import BeautifulSoup

website =
# 1. Add a User-Agent so the website thinks we are a normal web browser
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# Pass the headers into our request
response = requests.get(website, headers=headers)
soup = BeautifulSoup(response.content, "html.parser")

# 2. Tell BeautifulSoup to find the first <h1> tag on the page
headline = soup.find("h1")

# 3. Print just the text, stripping away the messy HTML brackets
if headline:
    print("Article Headline:")
    print("-----------------")
    print(headline.text.strip())
else:
    print("Couldn't find an <h1> tag. The site might be using a different structure.")