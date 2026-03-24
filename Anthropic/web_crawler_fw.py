from concurrent.futures import  ThreadPoolExecutor
from queue import Queue
import threading
from urllib.parse import urlparse
import hashlib

from Anthropic.parser import HtmlParser


class DistributedCrawler:
    def __init__(self, node_id: int, num_nodes: int, message_queue):
        self.node_id = node_id
        self.num_nodes = num_nodes
        self.message_queue = message_queue
        
    def get_owner_node(self, url: str) -> int:
        url_hash = int(hashlib.sha256(url.encode()).hexdigest(), 16)
        return url_hash % self.num_nodes
    
    def crawl_distributed(self, startUrl: str, htmlparser: 'HtmlParser') -> list[str]:
        hostname = urlparse(startUrl).hostname
        visited = {startUrl}
        visited_lock = threading.Lock()
        
        q = Queue()
        if self.get_owner_node(startUrl) == self.node_id:
            q.put(startUrl)
            visited.add(startUrl)
        
        def receive_from_other_nodes():
            while True:
                incoming_url = self.message_queue.recieve(f"node_{self.node_id}_queue")
                if incoming_url:
                    with visited_lock:
                        if incoming_url not in visited:
                            visited.add(incoming_url)
                            q.put(incoming_url)
        
        threading.Thread(target=receive_from_other_nodes, daemon=True).start()
        
        def worker():
            while True:
                try:
                    url = q.get(timeout=1)
                except:
                    break
                
                for next_url in htmlparser.getUrls(url):
                    if urlparse(next_url).hostname == hostname:
                        owner_node = self.get_owner_node(next_url)
                        
                        if owner_node == self.node_id:
                            with visited_lock:
                                if next_url not in visited:
                                    visited.add(next_url)
                                    q.put(next_url)
                        else:
                            self.message_queue.send(
                                f"node_{owner_node}_queue",
                                next_url
                            )
                
                q.task_done()
        
        with ThreadPoolExecutor(max_workers=8) as executor:
            for _ in range(8):
                executor.submit(worker)
            q.join()
        
        return len(visited)