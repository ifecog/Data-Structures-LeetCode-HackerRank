from typing import Any
from collections import defaultdict
import json
import asyncio



class AsyncResumableJSONIterator:
    def __init__(self, files: list[str]):
        if not files:
            raise ValueError("Files list cannot be empty")
        self.files = list(files)
        self.file_idx = 0
        self.item_idx = 0
        self._curr_data = None
        self.file_states = {}
        
        self._lock = asyncio.Lock()
        
    @staticmethod
    def _load_json_from_file(path: str):
        with open(path, 'r', encoding="utf-8") as f:
            return json.load(f)
        
    async def _ensure_loaded(self):
        if self._curr_data is not None:
            if 0 <= self.file_idx < len(self.files):
                return
        
        while self.file_idx < len(self.files):
            path = self.files[self.file_idx]
            
            loop = asyncio.get_running_loop()
            try:
                content = await loop.run_in_executor(None, self._load_json_from_file, path)
            except FileNotFoundError:
                content = None
            except json.JSONDecodeError as e:
                raise ValueError(f"")

