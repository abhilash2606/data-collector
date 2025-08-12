import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_products():
    """
    Scrapes product information (title, price, availability) from books.toscrape.com
    and saves it to a CSV file.
    """
    # The URL of the e-commerce website's page to scrape
    URL = 'http://books.toscrape.com/catalogue/category/books/travel_2/index.html'
    
    print(f"Scraping data from: {URL}")
    
    try:
        # Send an HTTP GET request to the URL
        response = requests.get(URL, timeout=10)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()

        # Parse the HTML content of the page using BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')

        # Find all product containers. On this site, each book is in an <article> tag with the class 'product_pod'
        products = soup.find_all('article', class_='product_pod')
        
        # A list to store the scraped data
        scraped_data = []

        # Loop through each product found
        for product in products:
            # Extract product name (title) from the <h3><a> tag
            # The .strip() method removes leading/trailing whitespace
            name = product.find('h3').find('a')['title'].strip()
            
            # Extract product price from the <p> tag with class 'price_color'
            price = product.find('p', class_='price_color').text.strip()
            
            # Extract availability from the <p> tag with class 'instock availability'
            availability = product.find('p', class_='instock availability').text.strip()

            # Append the extracted data as a dictionary to our list
            scraped_data.append({
                'Product Name': name,
                'Price': price,
                'Description (Availability)': availability
            })
        
        # Check if any data was scraped
        if not scraped_data:
            print("No products found on the page. The website structure might have changed.")
            return

        # Create a pandas DataFrame from the list of dictionaries
        df = pd.DataFrame(scraped_data)
        
        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f'products_{timestamp}.csv'
        
        # Save the DataFrame to a CSV file
        df.to_csv(filename, index=False)
        
        print("\n✅ Scraping complete!")
        print(f"Data for {len(scraped_data)} products has been saved to '{filename}'.")
        print("\n--- Sample Data ---")
        print(df.head())
        print("-------------------")

    except requests.exceptions.RequestException as e:
        print(f"Error: An issue occurred with the network request: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == '__main__':
    scrape_products()