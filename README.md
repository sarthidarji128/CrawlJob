
## 🎯 Core Purpose & Target
The script performs domain-wide discovery and data extraction on https://0xdf.gitlab.io/, which is the popular cybersecurity blog authored by 0xdf [0x1.1]. The blog focuses on Writeups and Walkthroughs for HackTheBox (HTB), Capture The Flag (CTB) solutions, malware analysis, and home lab development [0x1.1].
## 🛠️ Technology Stack

* 
* Core Scraping Engine: [Firecrawl API](https://www.firecrawl.dev/) (specifically using the firecrawl-py Python SDK).
* Environment Management: python-dotenv for securely managing secrets.
* Data Format: Extracts and parses data exclusively into Clean Markdown, isolating the main content block by removing website headers, sidebars, and footers. [1, 2, 3, 4] 
* 

## 🏗️ Code Architecture & Execution Flow

   1. Environment Initialization (load_dotenv()): Loads hidden environment variables from a local .env file to keep credentials out of the main source code.
   2. API Key Validation: Explicitly pulls the token FIRECRAWL_API_KEY and enforces a strict safety check, terminating the application if the key is missing. [2] 
   3. Client Instantiation: Initializes the Firecrawl app client. [2] 
   4. Target Crawling (app.crawl()): Targets the root blog site. It specifies limit=10 to keep the testing loop small and fast, sets the extraction filter to markdown, and toggles only_main_content: True to optimize the output for Large Language Models (LLMs). [4, 5, 6] 
   5. Output Iteration: Gracefully iterates through the generated payload object array, extracting the source URL from document metadata and printing it to the console.


