from scrapling.fetchers import StealthyFetcher, DynamicFetcher
from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()

@dataclass
class RealtorScraper():
    base_url: str = "https://www.realtor.com"
    listings: list = None
    fetcher: DynamicFetcher = None

    def scrape(self, url: str):
        print(f"Scraping URL: {url}")
        response = self.fetcher.get(url)
        # Parse the response to extract listing data
        self.listings = self.parse_listings(response)

    def parse_listings(self, response):
        print("Parsing listings from response...")
        # Implement parsing logic here
        # This is a placeholder implementation
        return [{"url": response.url, "data": "Sample Listing Data"}]

    def get_listings(self):
        print("Getting listings...")
        return self.listings

if __name__ == "__main__":
    url = "https://www.realtor.com/realestateandhomes-detail/1765-Mary-George-Ave-NW_Atlanta_GA_30318_M52003-95394"
    fetcher = StealthyFetcher()
    page = fetcher.fetch(url, geoip=True, proxy=os.getenv("proxy"))
    print(page)

