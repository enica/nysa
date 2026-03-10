class Solar:
    
    def __init__(self, year: int = 0, month: int = 0, day: int = 0):
        self.year = year
        self.month = month
        self.day = day
    
    def get_year(self) -> int:
        return self.year
    
    def set_year(self, year: int):
        self.year = year
    
    def get_month(self) -> int:
        return self.month
    
    def set_month(self, month: int):
        self.month = month
    
    def get_day(self) -> int:
        return self.day
    
    def set_day(self, day: int):
        self.day = day
    
    def __str__(self) -> str:
        return f"{self.year}-{self.month}-{self.day}"
    
    def __hash__(self) -> int:
        prime = 31
        result = 1
        result = prime * result + self.day
        result = prime * result + self.month
        result = prime * result + self.year
        return result
    
    def __eq__(self, other: object) -> bool:
        if self is other:
            return True
        if not isinstance(other, Solar):
            return False
        return (
            self.day == other.day and
            self.month == other.month and
            self.year == other.year
        )
