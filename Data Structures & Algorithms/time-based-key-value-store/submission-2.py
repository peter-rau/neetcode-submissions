class TimeMap:

    def __init__(self):
        self.values = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.values[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        if not self.values[key]:
            return ""
        left = 0
        right = len(self.values[key]) - 1
        while left < right:
            mid = left + (right - left + 1) // 2
            if timestamp >= self.values[key][mid][0]:
                left = mid
            else:
                right = mid - 1
        print('val: {}, key: {}, left: {}'.format(self.values, key, left))
        return self.values[key][left][1] if self.values[key][left][0] <= timestamp else ""