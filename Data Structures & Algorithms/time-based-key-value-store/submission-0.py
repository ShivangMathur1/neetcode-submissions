class TimeMap:

    def __init__(self):
        self.map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        values = self.map.get(key, [])
        ans = ""

        l = 0
        r = len(values) - 1

        while l <= r:
            mid = int(l + (r - l) / 2)

            if values[mid][1] <= timestamp:
                ans = values[mid][0]
                l = mid + 1
            else:
                r = mid - 1
        
        return ans