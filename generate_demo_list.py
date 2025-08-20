# generate_demo_list.py
# This script creates a demo data sample by scraping the NCES (National Center for Education Statistics) website.
# It performs a two-stage scrape:
# 1. It gathers links to school district detail pages from a search results page.
# 2. It visits each detail page to extract specific information, such as the official website and LEAID.

import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException

def generate_demo_list():
    """
    Generates a sample CSV file of 10 school districts for a client demo.
    """
    print("Initializing the demo script...")

    # --- Setup Selenium WebDriver ---
    options = webdriver.ChromeOptions()
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36")
    
    # Set Chrome options for stealth to appear more like a human user
    options.add_experimental_option('excludeSwitches', ['enable-logging']) # Suppresses informational console messages
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    # This script helps to hide the navigator.webdriver flag from bot detectors
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    url = "https://nces.ed.gov/ccd/districtsearch/"
    demo_data = []
    
    try:
        # --- Stage 1: Navigate, Search, and Gather Detail Links ---
        print(f"Navigating to NCES District Search: {url}")
        driver.get(url)

        wait = WebDriverWait(driver, 45)
        
        state_select_element = wait.until(EC.element_to_be_clickable((By.ID, "State")))
        select = Select(state_select_element)
        target_state = "California"
        select.select_by_visible_text(target_state)
        print(f"Selected state: {target_state}")
        
        driver.find_element(By.XPATH, "//input[@value='Search']").click()
        print("Search initiated. Gathering detail page links...")

        result_container = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "resultList")))
        
        result_rows = result_container.find_elements(By.CLASS_NAME, "resultRow")
        detail_links = []
        for row in result_rows[:10]:
            try:
                link_element = row.find_element(By.XPATH, ".//div/a")
                detail_links.append(link_element.get_attribute('href'))
            except NoSuchElementException:
                continue
        
        print(f"Found {len(detail_links)} detail pages to scrape.")

        # --- Stage 2: Visit Each Detail Page and Extract Final Data with Precision ---
        for link in detail_links:
            print(f"  > Processing detail page for district ID: {link.split('ID2=')[1]}")
            driver.get(link)
            
            try:
                # Wait for the main details container to be visible before proceeding.
                wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "detailsContainer")))
                
                # XPath for the District Name: Finds the span with the 'District Name:' label and gets its following sibling span.
                district_name = driver.find_element(By.XPATH, "//span[contains(text(), 'District Name:')]/following-sibling::span").text
                
                # XPath for the Website: Finds the link 'a' whose 'href' attribute contains the unique signature '/transfer.asp?location='.
                website = driver.find_element(By.XPATH, "//a[contains(@href, '/transfer.asp?location=')]").text
                
                # XPath for the LEAID: Finds the span with the 'NCES District ID:' label and gets its following sibling span.
                leaid = driver.find_element(By.XPATH, "//span[contains(text(), 'NCES District ID:')]/following-sibling::span").text

                demo_data.append({
                    "District Name": district_name,
                    "State": target_state,
                    "Website": website,
                    "LEAID": leaid,
                })
                print(f"    > Success: {district_name}")

            except (NoSuchElementException, TimeoutException) as e:
                print(f"    > FAILED to parse detail page {link}. Skipping. Error: {e}")

    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
    finally:
        driver.quit()

    # --- 3. Save the Demo File ---
    if demo_data:
        df = pd.DataFrame(demo_data)
        output_file = "demo_districts_sample.csv"
        df.to_csv(output_file, index=False)
        print("\n" + "="*50)
        print(f"✅ Final demo file '{output_file}' created successfully!")
        print("Data extraction complete.")
        print("="*50)
        print(df)
    else:
        print("\n❌ No data was extracted. Please review the log for errors.")

if __name__ == "__main__":
    generate_demo_list()