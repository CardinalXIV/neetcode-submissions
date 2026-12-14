class TimeMap:

    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = []
        
        self.data[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:

        values = self.data.get(key, [])
        # If key doesn't exist, values is [], so len(values) - 1 is -1, 
        # the while loop is skipped, and res ("") is returned automatically.

        left = 0
        # len of values is the timestamps
        right = len(values) - 1
        res = ""

        # binary search is for the timestamp
        while left <= right:
            mid = (right + left)//2

            if timestamp >= values[mid][1]:
                res = values[mid][0]
                left = mid + 1
                
            elif timestamp < values[mid][1]:
                right = mid - 1
            
            elif timestamp == values[mid][1]:
                res = values[mid][0]
                break
        
        return res