"""Given a url startUrl and an interface HtmlParser, implement a web crawler to crawl all links that are under the same hostname as startUrl. 

Returns all urls obtained by your web crawler in any order.

Your crawler should:

Start from the page: startUrl
Call HtmlParser.getUrls(url) to get all urls from a webpage of given url.
Do not crawl the same link twice.
Only the links that are under the same hostname as startUrl should be explored by the crawler"""


import threading
from concurrent.futures import ThreadPoolExecutor
from queue import Queue
from urllib.parse import urlparse

# from Anthropic.parser import HtmlParser


def crawl(startUrl: str, htmlParser: 'HtmlParser') -> list[str]:
    hostname = urlparse(startUrl).hostname
    
    visited = {startUrl}
    visited_lock = threading.Lock()
    
    q = Queue()
    q.put(startUrl)
    
    def worker():
        while True:
            try:
                url = q.get(timeout=1)
            except:
                break
            
            # Get all urls from the current page
            for next_url in htmlParser.getUrls(url):
                if urlparse(next_url).hostname == hostname:
                    with visited_lock:
                        if next_url not in visited:
                            visited.add(next_url)
                            q.put(next_url)
                            
            q.task_done()
            
    # Use thread pool for parallel crawling
    with ThreadPoolExecutor(max_workers=8) as executor:
        for _ in range(8):
            executor.submit(worker)
        q.join()
    
    return list(visited)


from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


class HtmlParser(object):
    def getUrls(self, url: str) -> list[str]:
        try:
            # 1. Fetch the page content with a timeout to prevent hanging
            response = requests.get(url, timeout=5)

            # 2. Check if the request was successful (Status 200)
            if response.status_code != 200:
                return []

            # 3. Parse the HTML using the built-in 'html.parser'
            soup = BeautifulSoup(response.text, 'html.parser')

            links = []
            # 4. Find all <a> tags that have an 'href' attribute
            for a_tag in soup.find_all('a', href=True):
                href = a_tag['href']

                # 5. urljoin handles relative links automatically
                full_url = urljoin(url, href)
                links.append(full_url)

            return links

        except Exception as e:
            print(f"Error crawling {url}: {e}")
            return []


# --- LOCAL TEST ---
if __name__ == "__main__":
    parser = HtmlParser()
    # Test it on a simple site
    print(parser.getUrls("https://example.com"))



# --- Example 1: Crawl a simple website ---
if __name__ == "__main__":
    parser = HtmlParser()
    
    start_url = "https://example.com"
    result = crawl(start_url, parser)
    
    print(f"Crawled {len(result)} pages:")
    for url in result:
        print(f"  - {url}")