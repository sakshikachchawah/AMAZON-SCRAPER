"""
Amazon Product Scraper
A web scraper that captures search results data from www.amazon.com
"""

import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime
import time
import random

class AmazonScraper:
    def __init__(self):
        # Headers to mimic a real browser request
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        
    def get_page(self, url):
        """
        Fetches the HTML content of a given URL
        Returns the BeautifulSoup object if successful, None otherwise
        """
        try:
            response = requests.get(url, headers=self.headers)
            if response.status_code == 200:
                return BeautifulSoup(response.content, 'html.parser')
            else:
                print(f"Failed to retrieve page. Status code: {response.status_code}")
                return None
        except Exception as e:
            print(f"Error fetching page: {e}")
            return None
    
    def extract_product_info(self, product):
        """
        Extracts product information from a product element
        Returns a dictionary containing product details
        """
        product_data = {
            'title': '',
            'rating': '',
            'reviews': '',
            'price': '',
            'url': ''
        }
        
        try:
            # Extract product title
            title_element = product.find('h2', {'class': 'a-size-mini'})
            if not title_element:
                title_element = product.find('span', {'class': 'a-size-medium'})
            if not title_element:
                title_element = product.find('span', {'class': 'a-size-base-plus'})
            
            if title_element:
                product_data['title'] = title_element.get_text().strip()
            
            # Extract product URL
            link_element = product.find('a', {'class': 'a-link-normal'})
            if link_element and link_element.has_attr('href'):
                product_data['url'] = 'https://www.amazon.com' + link_element['href']
            
            # Extract rating
            rating_element = product.find('span', {'class': 'a-icon-alt'})
            if rating_element:
                product_data['rating'] = rating_element.get_text().strip()
            
            # Extract number of reviews
            reviews_element = product.find('span', {'class': 'a-size-base'})
            if reviews_element:
                reviews_text = reviews_element.get_text().strip()
                if reviews_text and reviews_text[0].isdigit():
                    product_data['reviews'] = reviews_text
            
            # Extract price - multiple possible formats
            price_element = product.find('span', {'class': 'a-price-whole'})
            if price_element:
                price_fraction = product.find('span', {'class': 'a-price-fraction'})
                if price_fraction:
                    product_data['price'] = price_element.get_text().strip() + price_fraction.get_text().strip()
                else:
                    product_data['price'] = price_element.get_text().strip()
            else:
                # Alternative price format
                price_element = product.find('span', {'class': 'a-offscreen'})
                if price_element:
                    product_data['price'] = price_element.get_text().strip()
            
        except Exception as e:
            print(f"Error extracting product info: {e}")
        
        return product_data
    
    def scrape_search_results(self, search_term, num_pages=1):
        """
        Scrapes Amazon search results for a given search term
        Returns a list of product dictionaries
        """
        products_list = []
        base_url = "https://www.amazon.com/s"
        
        for page in range(1, num_pages + 1):
            print(f"Scraping page {page} for '{search_term}'...")
            
            # Construct the search URL
            params = {
                'k': search_term,
                'page': page
            }
            
            # Build URL with parameters
            url = f"{base_url}?k={search_term.replace(' ', '+')}&page={page}"
            
            # Get the page content
            soup = self.get_page(url)
            
            if soup is None:
                print(f"Failed to retrieve page {page}")
                continue
            
            # Find all product containers
            # Amazon uses different container classes, so we try multiple
            products = soup.find_all('div', {'data-component-type': 's-search-result'})
            
            if not products:
                print(f"No products found on page {page}")
                continue
            
            print(f"Found {len(products)} products on page {page}")
            
            # Extract information from each product
            for product in products:
                product_data = self.extract_product_info(product)
                
                # Only add products with at least a title
                if product_data['title']:
                    products_list.append(product_data)
            
            # Add a delay to avoid overwhelming the server
            if page < num_pages:
                delay = random.uniform(2, 4)
                print(f"Waiting {delay:.2f} seconds before next request...")
                time.sleep(delay)
        
        return products_list
    
    def save_to_csv(self, products_list, search_term):
        """
        Saves the scraped product data to a CSV file
        The filename includes the search term and timestamp
        """
        if not products_list:
            print("No products to save")
            return
        
        # Create filename with timestamp
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        filename = f"{search_term.replace(' ', '_')}_{timestamp}.csv"
        
        # Define CSV headers
        headers = ['title', 'rating', 'reviews', 'price', 'url']
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers)
                writer.writeheader()
                writer.writerows(products_list)
            
            print(f"\nSuccessfully saved {len(products_list)} products to {filename}")
            return filename
        
        except Exception as e:
            print(f"Error saving to CSV: {e}")
            return None
    
    def display_results(self, products_list):
        """
        Displays a summary of the scraped products
        """
        if not products_list:
            print("No products to display")
            return
        
        print(f"\n{'='*80}")
        print(f"SCRAPING RESULTS - Total products: {len(products_list)}")
        print(f"{'='*80}\n")
        
        for i, product in enumerate(products_list[:5], 1):
            print(f"Product {i}:")
            print(f"  Title: {product['title'][:70]}...")
            print(f"  Rating: {product['rating']}")
            print(f"  Reviews: {product['reviews']}")
            print(f"  Price: {product['price']}")
            print(f"  URL: {product['url'][:60]}...")
            print()
        
        if len(products_list) > 5:
            print(f"... and {len(products_list) - 5} more products")
        
        print(f"{'='*80}\n")


def main():
    """
    Main function to run the Amazon scraper
    """
    print("Amazon Product Scraper")
    print("=" * 50)
    
    # Initialize the scraper
    scraper = AmazonScraper()
    
    # Get user input
    search_term = input("\nEnter search term (e.g., 'dell laptop'): ").strip()
    
    if not search_term:
        print("Error: Search term cannot be empty")
        return
    
    try:
        num_pages = int(input("Enter number of pages to scrape (1-5 recommended): "))
        if num_pages < 1:
            print("Using default: 1 page")
            num_pages = 1
        elif num_pages > 10:
            print("Warning: Scraping too many pages may take a long time")
    except ValueError:
        print("Invalid input. Using default: 1 page")
        num_pages = 1
    
    print(f"\nStarting scrape for '{search_term}' ({num_pages} page(s))...\n")
    
    # Scrape the products
    products = scraper.scrape_search_results(search_term, num_pages)
    
    # Display results
    scraper.display_results(products)
    
    # Save to CSV
    if products:
        filename = scraper.save_to_csv(products, search_term)
        if filename:
            print(f"Data saved to: {filename}")
    else:
        print("No products were scraped. Please try again with a different search term.")


if __name__ == "__main__":
    main()