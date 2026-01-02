# Amazon Product Scraper

A powerful and easy-to-use web scraper that captures search results data from Amazon.com. This tool allows you to extract product information including titles, ratings, reviews, prices, and URLs for any search term.

## Features

- Search for any product on Amazon
- Scrape multiple pages of search results
- Extract comprehensive product information
- Save data to CSV format with timestamps
- Built-in rate limiting to be respectful to the server
- Error handling and retry logic
- Display summary of scraped results

## Installation

1. Clone this repository or download the files
2. Install required packages:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the scraper from the command line:

```bash
python amazon_scraper.py
```

You'll be prompted to enter:
- A search term (e.g., "dell laptop", "wireless mouse", "running shoes")
- Number of pages to scrape (1-5 recommended)

### Example Session

```
Amazon Product Scraper
==================================================

Enter search term (e.g., 'dell laptop'): dell laptop
Enter number of pages to scrape (1-5 recommended): 2

Starting scrape for 'dell laptop' (2 page(s))...

Scraping page 1 for 'dell laptop'...
Found 48 products on page 1
Waiting 2.34 seconds before next request...
Scraping page 2 for 'dell laptop'...
Found 48 products on page 2

================================================================================
SCRAPING RESULTS - Total products: 96
================================================================================

Successfully saved 96 products to dell_laptop_20201220205541.csv
```

## Output

The scraper generates a CSV file with the following columns:

- **title**: Product name/title
- **rating**: Average customer rating
- **reviews**: Number of customer reviews
- **price**: Product price
- **url**: Direct link to the product page

### CSV Filename Format

Files are saved with the format: `{search_term}_{timestamp}.csv`

Example: `dell_laptop_20201220205541.csv`

## Project Structure

```
Amazon-Scraper/
├── amazon_scraper.py      # Main scraper script
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── *.csv                 # Generated output files
```

## How It Works

The scraper follows these steps:

1. **User Input**: Accepts a search term and number of pages from the user
2. **Request Formation**: Constructs proper Amazon search URLs with pagination
3. **Page Fetching**: Retrieves HTML content using appropriate headers to mimic a browser
4. **Data Extraction**: Parses the HTML using BeautifulSoup to extract product information
5. **Rate Limiting**: Implements delays between requests to avoid overwhelming the server
6. **Data Storage**: Saves extracted data to a timestamped CSV file

## Important Notes

### Rate Limiting

The scraper includes built-in delays (2-4 seconds) between page requests to be respectful to Amazon's servers. Scraping too aggressively may result in your IP being temporarily blocked.

### Recommendation

- Start with 1-2 pages to test
- Avoid scraping more than 5-10 pages at once
- Add longer delays if you encounter issues

### Legal Considerations

Web scraping should be done responsibly:
- Review Amazon's Terms of Service
- Use scraped data for personal/educational purposes
- Don't use scraped data for commercial purposes without permission
- Be respectful of server resources

## Troubleshooting

### No Products Found

If the scraper returns no products, try:
- Using a different search term
- Checking your internet connection
- Waiting a few minutes before trying again (you may have been rate-limited)

### Missing Data

Some products may have incomplete information (missing ratings, reviews, or prices). This is normal and reflects how Amazon displays products differently based on various factors.

## Requirements

- Python 3.6 or higher
- Internet connection
- Required packages (see requirements.txt)

## Sample Dataset

A sample CSV file (`dell_laptop_20201220205541.csv`) is included showing example output from searching "dell laptop". This demonstrates the data structure and format you can expect.

## Extending the Scraper

You can modify the scraper to:
- Extract additional product details (brand, availability, shipping info)
- Filter products by price range or rating
- Export to different formats (JSON, Excel)
- Add a GUI interface
- Implement proxy rotation for larger scraping operations
