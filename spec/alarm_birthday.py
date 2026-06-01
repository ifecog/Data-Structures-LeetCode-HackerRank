"""Design an algorithm to manage birthday reminders for your family tree. You are given a genealogical tree representing your direct ancestors, rooted at you. Each person in the tree has a name and birthday. Your task is to implement a function alarmNextBirthday() that sets an alarm for the next upcoming birthday in the family tree. After that birthday passes, alarmNextBirthday() should be called again to set an alarm for the subsequent upcoming birthday, and so on."""

from __future__ import annotations
import heapq
from datetime import datetime
from typing import Optional


class Person:
    def __init__(self, name: str, birthday: tuple[int, int], children: Optional[list["Person"]] = None):
        self.name = name
        self.birthday = birthday # (day, month)
        self.children = children or []
        

class BirthDayAlarm:
    def __init__(self, root: Person):
        self.min_heap = [] # (next_bday_datetime, person_name)
        self._build_heap(root)
    
    def _build_heap(self, root: Person) -> None:
        today = datetime.today()
        
        def dfs(node):
            if not node:
                return
            
            next_bday = self._get_next_birthday(node.birthday, today)
            heapq.heappush(self.heap, (next_bday, node.name))
            
            for child in node.children:
                dfs(child)
        
        dfs(root)
        
    def _get_next_birthday(self, birthday, today):
        month, day = birthday
        year = today.year
        
        try:
            this_year = datetime(year, month, day)
        except ValueError:
            this_year = datetime(year, 3, 1)
            
            
from __future__ import annotations
from typing import List, Tuple, Optional
import heapq
from datetime import datetime


class Person:
    def __init__(
        self,
        name: str,
        birthday: Tuple[int, int],  # (month, day)
        children: Optional[List["Person"]] = None
    ):
        self.name: str = name
        self.birthday: Tuple[int, int] = birthday
        self.children: List["Person"] = children or []


class BirthdayAlarm:
    def __init__(self, root: Person):
        # Min-heap storing (next_birthday_datetime, person_name)
        self.min_heap: List[Tuple[datetime, str]] = []
        
        # Build heap once from the family tree
        self._build_heap(root)

    def _build_heap(self, root: Person) -> None:
        today: datetime = datetime.today()

        def dfs(node: Optional[Person]) -> None:
            if not node:
                return

            # Compute next occurrence of this person's birthday
            next_birthday: datetime = self._get_next_birthday(
                node.birthday, today
            )

            # Push into heap → ensures smallest (earliest date) is always on top
            heapq.heappush(self.min_heap, (next_birthday, node.name))

            # Traverse children
            for child in node.children:
                dfs(child)

        dfs(root)

    def _get_next_birthday(
        self,
        birthday: Tuple[int, int],
        today: datetime
    ) -> datetime:
        month, day = birthday
        year: int = today.year

        # Try constructing birthday in current year
        try:
            candidate: datetime = datetime(year, month, day)
        except ValueError:
            # Handle Feb 29 → fallback (interviewers like this edge case)
            candidate = datetime(year, 3, 1)

        # If already passed → move to next year
        if candidate < today:
            try:
                candidate = datetime(year + 1, month, day)
            except ValueError:
                candidate = datetime(year + 1, 3, 1)

        return candidate

    def alarmNextBirthday(self) -> Optional[Tuple[str, datetime]]:
        if not self.min_heap:
            return None

        # Get earliest upcoming birthday
        next_birthday, name = heapq.heappop(self.min_heap)

        print(f"🔔 Alarm set for {name} on {next_birthday.date()}")

        # Reinsert same person with next year's birthday (cyclic behavior)
        try:
            next_year_birthday: datetime = datetime(
                next_birthday.year + 1,
                next_birthday.month,
                next_birthday.day
            )
        except ValueError:
            next_year_birthday = datetime(next_birthday.year + 1, 3, 1)

        heapq.heappush(self.min_heap, (next_year_birthday, name))

        return name, next_birthday
        
        