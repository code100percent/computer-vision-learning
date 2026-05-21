import requests
from  bs4 import BeautifulSoup
from newspaper import Article

url = "https://indianexpress.com/"

response = requests.request('get',url)
html_text = response.text
soup = BeautifulSoup(html_text,'lxml')
job_div = soup.find('div',class_='top-news')

latest_news_links = job_div.find_all('a')

i=0
for link in latest_news_links:
    print(link['href'])

    news_link = link['href']

    article = Article(news_link)
    article.download()
    article.parse()

    # print("Title:", article.title)
    # print("Top Image:", article.top_image)
    # print("Text:", article.text)
    img_response = requests.request('get',article.top_image)
    print(img_response.status_code)
    if img_response.status_code == 200:
        with open(f'news_image_{i}.jpg','wb') as f:
            f.write(img_response.content)
            i+=1
    else:
        print("image response failed")



    
    

    
    




