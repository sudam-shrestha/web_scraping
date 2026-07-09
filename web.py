import requests
from bs4 import BeautifulSoup
import csv

# import lxml

# html = """
#     <header id="header">
#         <nav id="nav">
#             <img id="img" src="/images/logo.png" alt="">
#             <div>
#                 <a class="a" href="https://codeit.com.np/">Home</a>
#                 <a class="a" href="https://codeit.com.np/about">About</a>
#                 <a class="a" href="https://codeit.com.np/services">Services</a>
#                 <a class="a" href="https://codeit.com.np/contact">Contact</a>
#             </div>
#             <div>
#                 <a href="https://codeit.com.np/" target="_blank">code it</a>
#             </div>
#         </nav>
#     </header>
# """

# soup = BeautifulSoup(html, "lxml")
# print(soup)
# print(soup.find("a"))
# print(len(soup.find_all("a")))

# a_tags = soup.find_all("a")

# for tag in a_tags:
#     # print(tag.text)
#     # print(tag.get("href"))
#     print(tag.get("class"))


# url = "https://codeit.com.np/popular-courses"
# response = requests.get(url)

# # print(response.text)

# soup = BeautifulSoup(response.text, "lxml")

# with open("code.html", "w", encoding="utf-8") as f:
#     f.write(str(soup))

courses = []
with open("code.html", "r", encoding="utf-8") as f:
    html = f.read()

    soup = BeautifulSoup(html, "lxml")

    # a_tags = soup.find_all("a", class_="group")
    # print(a_tags)
    cards = soup.select("a.group.block.h-full.rounded-2xl")
    # print(cards)

    for card in cards:
        title = card.find("h3").text.strip()
        # print(title)
        img = card.find("img").get("src")
        # print(img)
        price = card.select("span.text-2xl.font-bold.tracking-tight")[0].text.strip()
        # print(title,price)
        courses.append({"title": title, "image": img, "price": price})

# print(courses)


with open("courses.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Image", "Price"])

    for course in courses:
        writer.writerow([course["title"], course["image"], course["price"]])


