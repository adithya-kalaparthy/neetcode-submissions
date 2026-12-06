class TimeMap:

    def __init__(self):
        self.time_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_map:
            self.time_map[key] = []
        
        self.time_map[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        entries = self.time_map.get(key)

        if not entries:
            return ""

        left = 0
        right = len(entries) - 1
        result = ""

        while left <= right:
            mid = (left + right) // 2
            entry_ts, entry_val = entries[mid]

            if entry_ts <= timestamp:
                result = entry_val
                left = mid + 1
            else:
                right = mid - 1
        
        return result
