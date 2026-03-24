import json
import os
from typing import List

class ResumableJSONIterator:
    def __init__(self, files: List[str]):
        self.files = files
        self.file_index = 0
        self.item_index = 0
        self.current_data = None
        
        self._load_current_file()
        
    def _load_current_file(self):
        # Skip empty filees automatically
        while self.file_index < len(self.files):
            with open(self.files[self.file_index], 'r') as f:
                data = json.load(f)
            
            if isinstance(data, list) and len(data) > 0:
                self.current_data = data
                return
            else:
                # empty file -> skip
                self.file_index += 1
                self.item_index = 0
        # No more files
        self.current_data = None
        
    def __iter__(self):
      return self
  
    def __next__(self):
        if self.current_data is None:
            raise StopIteration
        
        if self.item_index >= len(self.current_data):
            # Move to the next file
            self.file_index += 1
            self.item_index = 0
            self._load_current_file()
            
            if self.current_data is None:
                raise StopIteration
        
        item = self.current_data[self.item_index]
        self.item_index += 1
        return item
    
    def get_state(self):
        return {
            'file_index': self.file_index,
            'item_index': self.item_index
        }
        
    def set_state(self, state):
        self.file_index = state['file_index']
        self.item_index = state['item_index']
        
        if not (0 <= self.file_index < len(self.files)):
            raise ValueError('Invalid file index')
        
        
        self._load_current_file()
        
        if self.current_data is None:
            raise ValueError('File does not exist or is empty')
        
        if not (0 <= self.item_index <= len(self.current_data)):
            raise ValueError('Invalid item index')


