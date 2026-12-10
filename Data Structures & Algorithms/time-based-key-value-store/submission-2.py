class TimeMap:

    def __init__(self):
        self.data = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.data:
            self.data[key].append((timestamp, value))
        else:
            self.data[key] = [((timestamp, value))]
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ""
        key_list = self.data[key]
        right = len(key_list) - 1
        left = 0
        target = timestamp
        answer = ""
        max_timestamp = 0

        while left <= right:
            mid = left + (right - left)//2

            if key_list[mid][0] > target:
                right = mid -1
            else:
                left = mid + 1
                if key_list[mid][0] >= max_timestamp:
                    max_timestamp = key_list[mid][0]
                    answer = key_list[mid][1]
        return answer
        
