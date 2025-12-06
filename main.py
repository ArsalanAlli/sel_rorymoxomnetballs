from lxml import html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import random
import time
from get_player_stats import player_stats as ps
from get_player_stats import total_stats as ts


chrome_options = Options()
chrome_options.add_argument("--headless")
driver = webdriver.Chrome(options=chrome_options)

url = "https://www.netballsl.com/event/21743/"


driver.get(url)
# curr_page = 1
# random_wait = random.randint(0, 15)


for i in range(2): # Run the program 2 times, one for each team.
    time.sleep(5)
    page_source = driver.page_source
    tree = html.fromstring(page_source)

    team_name = tree.xpath("//div[contains(@id, 'live-player-stats')]/div/span/text()")[i]
    print("team name:", team_name)

    player_stats_class = tree.xpath("//div[contains(@class, 'players-stats-table')]//tbody")[0]

    ps(player_stats_class, team_name) # Get the stats and save to excel

    total_class = tree.xpath('//tr[@class = "total"]')[0]
    ts(total_class,team_name)

    # Click on 2nd Team
    try:
        cookie = driver.find_element(By.XPATH, "//button[@id = 'onetrust-accept-btn-handler']")
        cookie.click()
        print("Cookie")
    except Exception as e:
        # print("No Cookie")
        pass
    next_team = driver.find_elements(By.XPATH, "//div[contains(@class, 'tab-navigation--buttons')]/span[@class='tab']")[0]
    next_team.click()
    if i == 1:
        break


# player_stats = get_player_stats(driver,tree,player_stats_table)


# print("Total Player per team:", len(player_stats_table))





# articles = tree.xpath("//div[contains(@class, 'SoaBEf')]")
# print(f"Total articles found on page {curr_page}: ", len(articles))

# total_article = len(articles)
# current_article_count = 1

    #
    # for article in articles:
    #     print(f"Getting article ", current_article_count, "of ", total_article)
    #     heading = article.xpath(".//div[contains(@role, 'heading')]/text()")[0]
    #     article_url = article.xpath(".//div/a/@href")[0]
    #     article_info = {
    #         "article" : article_url,
    #         "heading" : heading
    #     }
    #     info.append(article_info)
    #     if current_article_count < total_article:
    #         current_article_count += 1
    #     else:
    #         print("All articles on this page scrapped")
    #     # time.sleep(1)
    #
    # try:
    #     next_button = tree.xpath("//a[contains(@id, 'pnnext')]/@href")[0]
    #     next_page_url = "https://www.google.com" + next_button
    #     # print(next_page_url)
    #     driver.get(next_page_url)
    # except Exception as e:
    #     print(f"Got exception while going through pages: {e}")
    #     break
    # curr_page += 1
# to_excel.save_to_excel(info)