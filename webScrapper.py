import json
import re
import time
import requests
from bs4 import BeautifulSoup


# Retry mechanism and data scraping function
def scrape_data_with_retries(url, retries=3, delay=2):
    """
    Fetch data from a URL with retries in case of failure.
    """
    for attempt in range(retries):
        try:
            time.sleep(delay)  # Wait before each retry
            response = requests.get(url)
            response.raise_for_status()  # Raise an error for HTTP errors
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < retries - 1:
                time.sleep(delay * (attempt + 1))  # Exponential backoff
            else:
                raise


# Function to extract the data using beautifulsoup4 and regular expressions
def extract_data_from_html(html_content):
    """
    Extracting the relevant data (links containing 'python') from the html content.
    """
    if not html_content:
        raise ValueError("HTML content is invalid or empty!!!")

    soup = BeautifulSoup(html_content, "html.parser")
    titles = []

    # Regular expression to find all links with specific text containing 'python'
    for link in soup.find_all("a", href=True):
        title = link.get_text(strip=True)
        if re.search(r"python", title, re.IGNORECASE):
            titles.append(title)

    return titles


# Function to save data to a json file
def save_data_to_json(data, filename="scraped_data.json"):
    """
    Save the extracted data to a JSON file.
    """
    try:
        with open(filename, "w", encoding="utf-8") as json_file:
            json.dump(data, json_file, indent=4)
        print(f"Data has been successfully saved to {filename}")
    except Exception as e:
        print(f"An error occurred while saving data to JSON: {e}")


if __name__ == "__main__":
    # URL to scrape data from
    url = "https://www.python.org/"

    # Fetch, extract, and save the data
    html_content = scrape_data_with_retries(url)
    extracted_data = extract_data_from_html(html_content)
    if extracted_data:
        save_data_to_json(extracted_data)