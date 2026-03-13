#time complexity 184ms (85.84%)
#space complexity 22.28mb (12.96%)
#OOP using a queue

class RecentCounter:

    def __init__(self):
        self.counter = []
        self.left = 0
        self.total_len = 0

    def ping(self, t: int) -> int:
        self.counter.append(t)
        self.total_len += 1
        while self.counter[self.left] < t - 3000:
            self.left += 1
        return self.total_len - self.left

# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)


#time complexity 196ms (45.50%)
#space complexity 22.06mb (57.70%)
#OOP using a queue



class RecentCounter:

    def __init__(self):
        self.counter = []

    def ping(self, t: int) -> int:
        self.counter.append(t)
        # Remove pings that are more than 3000 milliseconds old
        while self.counter[0] < t - 3000:
            self.counter.pop(0)
        return len(self.counter)