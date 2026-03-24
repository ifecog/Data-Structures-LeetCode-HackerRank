from collections import defaultdict
import bisect
import json
from typing import List



class ResumableJSONIterator:
    def __init__(self, files: List[str]):
        self.files = files
        self.file_index = 0
        self.item_index = 0
        self.current_data = None
        
        self._load_current_file()
        
    def _load_current_file(self):
        while self.file_index < len(self.files):
            with open(self.files[self.file_index], 'r') as f:
                data = json.load(f)
            
            if isinstance(data, list) and len(data) > 0:
                self.current_data = data
                return
            else:
                self.file_index += 1
                self.item_index = 0
        
        self.current_data = None
        
    def __iter__(self):
      return self
  
    def __next__(self):
        