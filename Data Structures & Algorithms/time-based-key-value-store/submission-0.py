class TimeMap:

    def __init__(self):
        self.hmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hmap[key] = self.hmap.get(key, [])
        self.hmap[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hmap:
            return ""
        hmap = self.hmap
        l, r = 0, len(hmap[key])-1
        res = None
        while l <= r:
            m = (l+r)//2
            ts = hmap[key][m][1]
            if ts > timestamp:
                r = m - 1
            else:
                if ts == timestamp:
                    return hmap[key][m][0]
                else:
                    res = hmap[key][m][0]
                    l = m + 1
        if res is None:
            return ""
        return res

# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)