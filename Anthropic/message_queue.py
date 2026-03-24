from queue import Queue, Empty

class SimpleMessageQueue:
    def __init__(self, num_nodes: int):
        self.queues = {f"node_{i}_queue": Queue() for i in range(num_nodes)}
    
    def send(self, queue_name: str, message: str):
        if queue_name in self.queues:
            self.queues[queue_name].put(message)
    
    def receive(self, queue_name: str, timeout: int = 1) -> str:
        try:
            return self.queues[queue_name].get(timeout=timeout)
        except Empty:
            return None