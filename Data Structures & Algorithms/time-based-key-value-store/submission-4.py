class TimeMap:

    def __init__(self):
        self.hm = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hm[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hm or timestamp < self.hm[key][0][0]:
            return ""

        low = 0 
        high = len(self.hm[key]) - 1
        while low <= high:
            mid = (low + high) // 2
            if self.hm[key][mid][0] == timestamp:
                return self.hm[key][mid][1]

            if self.hm[key][mid][0] < timestamp:
                low = mid + 1
            else:
                high = mid - 1

        return self.hm[key][high][1] if high != -1 else ""

        
