import requests
from bs4 import BeautifulSoup


class Parser:

    def __init__(self, category: str):
        self.base_url = "https://www.nytimes.com"
        self.category = category

    # def __get_soup(self):
    #
    #     url = self.base_url + "/international/section/" + self.category
    #     response = requests.get(url=url)
    #
    #     soup = BeautifulSoup(response.text, "html.parser")
    #
    #     return soup

    def parse(self):

        data = []

        soup = self.__get_soup()

        ol_posts = soup.select_one("#stream-panel > div.kyt-Ukh5z > ol")

        li_posts = ol_posts.find_all("li")

        for li_post in li_posts:

            title = li_post.find("h3").get_text(strip=True)
            link = self.base_url + str(li_post.find("a").get("href"))

            data.append({"title": title, "link": link})

        return data



if __name__ == "__main__":
    parser = Parser(category="business")
    parser.parse()









