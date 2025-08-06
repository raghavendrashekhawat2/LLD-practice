from Seats import Seats


class PremiumSeats(Seats):
    def __init__(self):
        self.seatCost = 500
        self.seatType = "premium"
        self.seatOccupied = None