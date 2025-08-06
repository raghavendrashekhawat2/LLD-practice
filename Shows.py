from Seats import Seats
from abc import ABC

class Shows(ABC):
    def __init__(self, showId, showName, rows, cols, startTime, endTime, theater):
        self.showId = showId
        self.showName = showName
        self.seatMap = list()
        self.rows = rows
        self.cols = cols
        self.startTime = startTime
        self.endTime = endTime
        self.theater = theater