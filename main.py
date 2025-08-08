from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import smtplib
from email.message import EmailMessage

EMAIL_RECEIVER = "sender"
EMAIL_SENDER = "reciver"
EMAIL_PASSWORD = "password"

# Configure Chrome options
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run in background (remove to see browser)
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")

# Initialize WebDriver (make sure chromedriver is in your PATH)
driver = webdriver.Chrome(options=chrome_options)

url = "https://www.amazon.com/HP-Pavilion-Touchscreen-Anti-Glare-Processor/dp/B0F9VW9M7B"

try:
    # Open the page
    driver.get(url)

    # Wait for price elements to load (up to 10 seconds)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "span.a-price-whole, span.a-price-fraction"))
    )

    # Get price components
    price_whole = driver.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
    price_fraction = driver.find_element(By.CSS_SELECTOR, "span.a-price-fraction").text

    # Format and print price
    price = f"${price_whole}.{price_fraction}"
    print(f"Price: {price}")
    """Send price alert email"""
    msg = EmailMessage()
    msg['Subject'] = f"Price Alert: Laptop now ${price}!"
    msg['From'] = EMAIL_SENDER
    msg['To'] = EMAIL_RECEIVER
    msg.set_content(f"Price dropped below $400!\n\n{url}")

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(EMAIL_SENDER, EMAIL_PASSWORD)
        smtp.send_message(msg)
    print("Email sent!")

except Exception as e:
    print(f"Error: {e}")
    print("Price element not found. Amazon may have changed the HTML structure.")

finally:
    # Close the browser
    driver.quit()