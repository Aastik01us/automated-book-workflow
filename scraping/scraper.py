from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def scrape_chapter(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    content_div = soup.find("div", {"class": "mw-parser-output"})

    # Paragraphs only
    paragraphs = content_div.find_all("p")
    chapter_text = "\n\n".join([p.get_text() for p in paragraphs])
    return chapter_text


def take_screenshot(url, screenshot_path="scraping/screenshot.png"):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,3000")  # Large height

    driver = webdriver.Chrome(options=chrome_options)
    driver.get(url)

    # Scroll to bottom to ensure full page is loaded
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    driver.set_window_size(1920, scroll_height + 100)

    driver.save_screenshot(screenshot_path)
    driver.quit()


if __name__ == "__main__":
    url = "https://en.wikisource.org/wiki/The_Gates_of_Morning/Book_1/Chapter_1"

    # Scrape content
    chapter = scrape_chapter(url)

    # Save chapter as text file
    with open("scraping/chapter.txt", "w", encoding="utf-8") as f:
        f.write(chapter)

    # Save screenshot
    take_screenshot(url, screenshot_path="scraping/screenshot.png")

    print("✅ Chapter scraped and saved as 'scraping/chapter.txt'")
    print("✅ Screenshot saved as 'scraping/screenshot.png'")
