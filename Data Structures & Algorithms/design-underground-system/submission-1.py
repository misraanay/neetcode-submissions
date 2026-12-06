import collections
class UndergroundSystem:

    def __init__(self):
        self.persons = collections.defaultdict(tuple)
        self.stations = collections.defaultdict(list)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.persons[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        oldStation, oldTime = self.persons[id]
        self.stations[(oldStation, stationName)].append(t-oldTime)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        return sum(self.stations[(startStation, endStation)]) / len(self.stations[(startStation, endStation)])