import uuid
import threading
import time

class Machine:
    def __init__(self, machine_id: str, children: list['Machine'] | None = None):
        self.machine_id = machine_id
        self.children = children if children is not None else []
        self.parent = None

        for child in self.children:
            child.parent = self

        # State management
        self.pending_counts = {}
        # {request_id: {'expected': int, 'received': int, 'total': int, 'responded_to': set}}

        # This is required because messages are coming in asynchronous
        self.lock = threading.Lock()

    def send_async_message(self, target: 'Machine', message: dict):
        # Simulated async message passing
        def delayed_send():
            time.sleep(0.001)
            target.receive_message(message)

        threading.Thread(target=delayed_send).start()

    # Entry point for all incoming messages
    def receive_message(self, message: dict):
        msg_type = message['type']
        request_id = message['request_id']
        sender = message.get('sender')

        with self.lock:
            if msg_type == 'count_request':
                self._handle_count_request(request_id, sender)
            elif msg_type == 'count_response':
                self._handle_count_response(request_id, message['count'])

    def _handle_count_request(self, request_id: str, sender: 'Machine'):
        # Idempotency: ensure request is processed only once.
        if request_id in self.pending_counts:
            return

        # Initialize state for this request
        self.pending_counts[request_id] = {
            'expected': len(self.children),
            'received': 0,
            'total': 1,
            'visited': set() # track who we've responded to
        }

        # Leaf node condition
        if not self.children:
            if self.parent:
                self.send_async_message(
                    self.parent,
                    {
                        'type': 'count_response',
                        'request_id': request_id,
                        'count': 1,
                        'sender': self
                    }
                )
            else:
                print(f"[{self.machine_id}] Total machines = 1")
            return

        # Interval node: propagate request downwards
        for child in self.children:
            self.send_async_message(
                child,
                {
                    'type': 'count_request',
                    'request_id': request_id,
                    'sender': self
                }
            )

    def _handle_count_response(self, request_id: str, count: int):
        # Skip if there is no pending request for this ID
        if request_id not in self.pending_counts:
            return

        state = self.pending_counts[request_id]
        state['received'] += 1
        state['total'] += count

        # Wait until all children respond
        if state['received'] < state['expected']:
            return

        if self.parent:
            # Send aggregated count to parent
            self.send_async_message(
                self.parent,
                {
                    'type': 'count_response',
                    'request_id': request_id,
                    'count': state['total'],
                    'sender': self
                }
            )
        else:
            print(f"[{self.machine_id}] Total Machines = {state['total']}")


    def count_nodes(self):
        request_id = str(uuid.uuid4())
        self.receive_message({
            'type': 'count_request',
            'request_id': request_id,
            'sender': None
        })


# Test the implementation
def build_test_tree():
    """Build the example tree: root with 2 children, each with 2 leaves."""
    # Leaves
    leaf1 = Machine("leaf1")
    leaf2 = Machine("leaf2")
    leaf3 = Machine("leaf3")
    leaf4 = Machine("leaf4")

    # Intermediate nodes
    child1 = Machine("child1", [leaf1, leaf2])
    child2 = Machine("child2", [leaf3, leaf4])

    # Root
    root = Machine("root", [child1, child2])
    return root


# Run test
if __name__ == "__main__":
    print("Building test tree (structure: root -> 2 children -> each has 2 leaves)")
    root = build_test_tree()

    print("\nStarting distributed count...")
    root.count_nodes()

    # Wait for async processing to complete
    time.sleep(1)
    print("\nTest completed!")