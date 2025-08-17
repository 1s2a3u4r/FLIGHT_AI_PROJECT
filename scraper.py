from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import re

def get_flight_price_google(departure, arrival, date):
    try:
        # Setup headless browser
        options = Options()
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--window-size=1920,1080")
        # Comment this line if you want to see browser
        # options.add_argument("--headless=new")

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

        print("🔍 Opening Google Flights...")

        # Convert DD-MM-YYYY to YYYY-MM-DD
        formatted_date = "-".join(date.split("-")[::-1])
        url = f"https://www.google.com/travel/flights?q=flights+from+{departure}+to+{arrival}+on+{formatted_date}"
        driver.get(url)

        time.sleep(10)  # Let page load fully

        # JavaScript to extract all innerText and filter price
        prices_text = driver.execute_script("return document.body.innerText;")

        # Extract ₹-formatted prices
        prices = re.findall(r'₹[\d,]+', prices_text)

        if prices:
            print(f"✅ Found price: {prices[0]}")
            return prices[0]
        else:
            print("⚠️ Could not find any ₹ prices.")
            return None

    except Exception as e:
        print(f"❌ Error while scraping: {e}")
        return None

    finally:
        driver.quit()


# Example usage
if __name__ == "__main__":
    get_flight_price_google("DEL", "BLR", "25-07-2025")
