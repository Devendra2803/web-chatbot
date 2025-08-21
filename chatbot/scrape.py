from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time

# Setup headless browser
options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)

# Open home page
driver.get("https://visionqtechnology.com")
time.sleep(4)  # Wait for JS to load

# List of menu hrefs
menu_hrefs = ["/", "/about", "/service", "/contact", "/career"]
base_url = "https://visionqtechnology.com"
full_content = ""

# Visit each menu item
for href in menu_hrefs:
    try:
        print(f"⏳ Navigating to {href}...")
        link = driver.find_element(By.XPATH, f'//a[@href="{href}"]')
        driver.execute_script("arguments[0].click();", link)
        time.sleep(3)  # Wait for content to load

        soup = BeautifulSoup(driver.page_source, "html.parser")
        text = soup.get_text(separator="\n", strip=True)
        full_content += f"\n\n--- PAGE: {base_url + href} ---\n{text}"

        driver.get(base_url)
        time.sleep(2)
    except Exception as e:
        print(f"❌ Failed to scrape {href}: {e}")

driver.quit()

# Save scraped content
with open("visionq_scraped.txt", "w", encoding="utf-8") as f:
    f.write(full_content)

print("✅ Finished scraping all menu pages.")
