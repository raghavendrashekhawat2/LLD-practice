from Seats import Seats


class ClassicSeats(Seats):
    def __init__(self):
        self.seatCost = 200
        self.seatType = "classic"
        self.seatOccupied = None