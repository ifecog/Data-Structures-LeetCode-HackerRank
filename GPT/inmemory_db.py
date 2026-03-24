from typing import Any

class InMemoryDB:
    def __init__(self):
        self.tables = {}

    @staticmethod
    def _matches_where(row: dict, where: dict[str, tuple[str, Any]] | None):
        """
        where simulates the WHERE clause in SQL
        where = {
            'age': ('>', 30)... column: (op, value)
        }
        """
        if not where:
            return True
        
        ops = {
            '==': lambda a, b: a == b,
            '!=': lambda a, b: a != b,
            '>': lambda a, b: a > b,
            '<': lambda a, b: a < b,
            '>=': lambda a, b: a >= b,
            '<=': lambda a, b: a <= b,
        }
        
        for col, (op, val) in where.items():
            if col not in row:
                return False
            if op not in ops:
                raise ValueError(f'Invalid operator: {op}')
            if not ops[op](row[col], val):
                return False
            
        return True
        
    def create_table(self, table_name: str, columns: list[str]):
        if table_name in self.tables:
            raise ValueError(f'Table {table_name} alreaady exist in DB')
        self.tables[table_name] = {
            'columns': set(columns),
            'rows': []
        }
        
    def insert(self, table_name: str, row: dict):
        if table_name not in self.tables:
            raise ValueError(f'Table {table_name} does not exist')
        
        schema = self.tables[table_name]['columns']
        
        # Check for missing or extra fields
        if set(row.keys()) != schema:
            raise ValueError('Row does not match taable scheema.')
        
        # Insert a deep copy to avoid mutation
        self.tables[table_name]['rows'].append(row.copy())
            
    def select(self, table_name: str, where=None, order_by=None):
        if table_name not in self.tables:
            raise ValueError(f'Table {table_name} doees not exist.')
        
        rows = self.tables[table_name]['rows']
        
        # Filter rows with where
        filtered = [r.copy() for r in rows if self._matches_where(r, where)]
        
        # Apply order by
        if order_by:
            for col, ascending in reversed(order_by):
                filtered.sort(key=lambda r: r[col], reverse=not ascending)
                
        return filtered 
    
db = InMemoryDB()
db.create_table("users", ["id", "name", "age", "country"])

db.insert("users", {"id": 1, "name": "Alice", "age": 30, "country": "US"})
db.insert("users", {"id": 2, "name": "Bob",   "age": 25, "country": "UK"})
db.insert("users", {"id": 3, "name": "Eve",   "age": 40, "country": "US"})
db.insert("users", {"id": 4, "name": "Eva",   "age": 40, "country": "US"})

result = db.select(
    "users",
    where={
        "country": ("==", "US"),
        "age": (">", 30)
    },
    order_by=[
        ("age", True),
        ("name", False)
    ]
)

print(result)
