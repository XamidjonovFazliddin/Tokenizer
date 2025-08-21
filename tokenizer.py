from bs4 import BeautifulSoup
import requests


url_name = "https://kun.uz/news/category/uzbekiston?next=1747225342"
BASE_URL = "https://kun.uz"

response = requests.get(url_name)
soup = BeautifulSoup(response.text, "html.parser")
news_divs = soup.find_all("div", class_="news-page__list")
a = news_divs[0].find_all("a")
a_tags = news_divs[0].find_all("a", class_="news-page__item")

links = []
for a in a_tags:
    href = a["href"]
    if not href.startswith("http"):
        href = BASE_URL + href
    links.append(href)

for link in links:
    news_resp = requests.get(link)
    news_soup = BeautifulSoup(news_resp.text, "html.parser")

    content_div = news_soup.find("div", class_="news-inner__content-page")
    if content_div:
        paragraphs = content_div.find_all("p")
        text = " ".join([p.get_text(strip=True) for p in paragraphs])


        # with open('data_for_tokenization.txt', 'w', encoding='utf-8') as f:
        #     f.write(text)

with open("data_for_tokenization.txt", 'r', encoding='utf-8') as f:
  text = f.read()

import re
import string

punc = string.punctuation + "s"

def tokenizer(text):

  pattern = r"([{}])".format(punc)
  tokens = re.split(pattern, text)
  tokens = [token for token in tokens if token != " "]
  return tokens

def token_to_index(tokens):
  token_index = {}
  for i, token in enumerate(tokens):
    token_index[token] = i
  return token_index

def index_to_token(tokens):
  index_token = {}
  for i, token in enumerate(tokens):
    index_token[i] = token
  return index_token


indexs = token_to_index(tokenizer(text))
tokens = index_to_token(tokenizer(text))

indexs = list(indexs.values())
token_list = [tokens[idx] for idx in indexs]

class CustomTokenizer:

  def __init__(self, text):
    self.text = text

  def tokenizer(self):
    pattern = r"([{}])".format(punc)
    tokens = re.split(pattern, self.text)
    tokens = [token for token in tokens if token != " "]
    return tokens

  def token_to_index(self, tokens):
    token_index = {}
    for i, token in enumerate(tokens):
      token_index[token] = i
    return token_index

  def index_to_token(self, tokens):
    index_token = {}
    for i, token in enumerate(tokens):
      index_token[i] = token
    return index_token

tokenizer = CustomTokenizer("O'zbekiston Jannat makon diyor")

tokens = tokenizer.tokenizer()

indexs = tokenizer.token_to_index(tokens)
tokens = tokenizer.index_to_token(tokens)

indexs = list(indexs.values())
token_list = [tokens[idx] for idx in indexs]

print(token_list)

vocabs = tokens

import tiktoken

enc = tiktoken.get_encoding("gpt2")

indexs = enc.encode(text)

enc.decode(indexs)


for i in range(0, len(indexs[:30])):
  input_data = indexs[:i]
  target_data = indexs[i]
  print(enc.decode(input_data), "--->", enc.decode([target_data]))

for i in range(0, len(indexs[:30]), 5):
  input_data = indexs[:i]
  target_data = indexs[i]
  print(input_data, "--->", target_data)