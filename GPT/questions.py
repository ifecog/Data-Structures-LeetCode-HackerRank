# OpenAI-Style
"""
1️⃣ Problem: Implement cd() Path Resolution with Soft Links

You are building a simplified Unix-like cd command resolver.

Implement:

def cd(current_dir: str, new_dir: str, soft_links: dict[str, str] | None = None) -> str | None:

Rules
1. Path Types

current_dir is always an absolute path (e.g. "/usr/bin")

new_dir may be:

absolute path: "/etc/logs"

relative path: "../lib", "foo/bar", "./scripts"

nested and messy paths: "foo//bar/../baz"

2. Soft Links

soft_links is an optional dictionary:

{
    "/a/b": "/x/y",
    "/a/b/c": "/z"
}


When resolving a path, if a prefix matches a soft link, replace it with the linked path.

If multiple match, pick the longest (most specific) prefix.

Follow links transitively: A → B → C.

If link resolution would create a cycle, return None.

3. Normalization Rules

Resolve ".", ".." correctly

Prevent going above root (e.g. "/../.." → "/")

Collapse multiple slashes

4. Return Value

Return the final absolute normalized path

Return None if:

a soft-link cycle occurs

the path resolution cannot be completed safely"""


"""
2️⃣ Problem: Build an In-Memory Database with Query Engine

You are designing a simplified in-memory relational database.
Implement a class with the following API:

class InMemoryDB:
    def create_table(self, table_name: str, columns: list[str]) -> None
    def insert(self, table_name: str, row: dict[str, any]) -> None
    def select(
        self,
        table_name: str,
        where: dict[str, tuple[str, any]] | None = None,
        order_by: list[tuple[str, bool]] | None = None
    ) -> list[dict]

Requirements
1. create_table

Creates a new table with the given column names.

Must raise an error if table already exists.

2. insert

Insert a row (dictionary) into the table.

Row must contain ONLY the table’s defined columns.

Missing or extra fields → raise an error.

3. select

Return all rows, optionally filtered and sorted.

WHERE Conditions

where is a dict:

{
    "age": (">", 30),
    "country": ("==", "US")
}


Supported operators:

"==", "!="

">", "<", ">=", "<="

All conditions are combined with AND.

ORDER BY

Example:

order_by=[
    ("age", True),    # True = ascending
    ("last_name", False)
]


Supports multi-column sorting.

Behavior Requirements

Return deep copies of rows (not references).

Stable sort.

Clean error handling.

Should scale reasonably for thousands of rows.
"""


"""
3️⃣ Problem: Implement a Versioned Time-Based Key–Value Store (TimeKVStore)

You are building a time-traveling key–value database, similar to what large-scale systems (like event-sourced databases or log-structured stores) use.

Your task is to implement a class:

class TimeKVStore:
    def set(self, key: str, value: any, timestamp: int) -> None
    def get(self, key: str, timestamp: int) -> any | None
    def serialize(self) -> str
    @classmethod
    def deserialize(cls, data: str) -> "TimeKVStore"

📌 Requirements
1. set(key, value, timestamp)

Store a value for a key at a specific timestamp.

Example:

set("a", 10, timestamp=5)
set("a", 20, timestamp=10)


This means:

at time 5, a = 10

at time 10, a = 20

You are guaranteed that timestamps are inserted in any order, not sorted.

2. get(key, timestamp)

Return the value for the given key as of that timestamp, meaning:

"Get the value with the largest timestamp ≤ given timestamp."

Examples:

get("a", 7) → 10

get("a", 10) → 20

get("a", 3) → None

Must run in O(log n) per query for a key.

3. Internal Data Structure

Use a per-key sorted list of (timestamp, value) pairs.

Example:

store = {
    "a": [(5,10), (10,20)],
    "b": [(2,"x"), (100,"y")]
}

4. Persistence

Implement:

serialize() → string

Convert the entire store into a string safe for saving to disk (JSON is fine).

deserialize(string) → TimeKVStore

Rebuild the database instance from persisted string.

5. Behavior Rules

Values must not mutate original store when modified externally.

Missing key → return None.

If no timestamp ≤ query → return None.

set() MUST keep timestamps sorted (use bisect).

Clean handling of edge cases.
"""


"""
4️⃣ Problem: Build a Resumable Iterator Over Multiple JSON Files

You are designing an iterator that processes large JSON files containing lists of items.
You must build an iterator that:

Iterates across multiple files in order

Yields items one-by-one (like a streaming data pipeline)

Supports saving state (get_state()) at any point

Supports restoring state (set_state(state)) to continue from exactly where it left off

Works even if files are huge — you cannot load everything into memory

📌 Requirements
Iterator Behavior

Given JSON files like:

file1.json: [1, 2, 3]
file2.json: ["a", "b"]
file3.json: []
file4.json: [true, false]


The iterator should produce:

1, 2, 3, "a", "b", true, false


Empty files must be skipped.

State Format

get_state() should return a JSON-serializable dictionary:

{
    "file_index": int,   # which file you are on
    "item_index": int    # which item in the file you are on
}


Example:

If you've consumed:

file1: all items

file2: first item (“a”)

Then:

{"file_index": 1, "item_index": 1}


This means:

Currently inside file index 1 (file2.json)

Next item to yield is index 1 (the second item, "b")

Edge Cases

Calling next() after the last file → raise StopIteration

Restoring state with invalid indexes → raise an error

Empty files must not break iteration

Must handle very large files (load-on-demand)
"""


"""
5️⃣ Implement a Token Bucket Rate Limiter (Thread-Safe)

You must implement a token bucket rate limiter with these properties:

Requirements

Initialized with:

capacity: maximum number of tokens the bucket can hold

fill_rate: tokens added per second

Supports:

allow(n_tokens) → returns True if allowed and consumes the tokens

Returns False if not enough tokens

Tokens should refill gradually over time, not in fixed intervals

Must be thread-safe because many threads will call allow() concurrently

Must use high-precision monotonic time (time.monotonic())

Example Behavior

If:

capacity = 10
fill_rate = 5 tokens/second


Timeline:

At t=0: bucket = 10

At t=0.5: new tokens = 2.5 → bucket = 10 (capped)

Call allow(3) → True → bucket = 7

At t=2 seconds later: refill = 10 tokens → bucket = 10 (full)
"""