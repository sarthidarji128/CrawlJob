import os
import sys
from dotenv import load_dotenv
from firecrawl import Firecrawl

# 1. Load environment variables
load_dotenv()

def run_crawler():
    # 2. Get the key explicitly from the environment
    api_key = os.getenv("FIRECRAWL_API_KEY")
    
    if not api_key:
        print("Error: FIRECRAWL_API_KEY not found in .env file.")
        sys.exit(1)

    # 3. Initialize with explicit key
    app = Firecrawl(api_key=api_key)
    
    target_url = "https://0xdf.gitlab.io/"
    print(f"Starting crawl for: {target_url}")
    
    try:
        # 4. Initiate the crawl
        # Using crawl() for domain-wide discovery
        job = app.crawl(
            url=target_url,
            limit=10,  # Start small to test
            scrape_options={
                'formats': ['markdown'],
                'only_main_content': True
            }
        )
        
        print(f"Crawl finished. Processed {len(job)} pages.")
        
        # 5. Display the results
        for i, doc in enumerate(job):
            url = doc.get('metadata', {}).get('sourceURL', 'Unknown')
            print(f"\n[{i+1}] Found: {url}")
            
    except Exception as e:
        print(f"An error occurred during crawling: {e}")

if __name__ == "__main__":
    run_crawler()
