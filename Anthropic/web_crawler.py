from concurrent.futures import ThreadPoolExecutor
from queue import Queue
from urllib.parse import urlparse
import threading

from Anthropic.parser import HtmlParser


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