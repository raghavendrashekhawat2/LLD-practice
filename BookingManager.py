from MovieManager import MovieManager
from Shows import Shows


class BookingManager():
    bookingId = 0

    def bookTicket(show):
        classicSeatCount = 3
        premiumSeatCount = 2
        BookingManager.bookingId += 1
        totalCost = 0
        seatsBooked = list()


        for row in range(show.rows):
            for col in range(show.cols):
                if show.seatMap[row][col].seatOccupied == None and show.seatMap[row][col].seatType == "premium" and premiumSeatCount:
                    show.seatMap[row][col].seatOccupied = True
                    premiumSeatCount -= 1
                    totalCost += show.seatMap[row][col].seatCost
                    seatsBooked.append([row, col])
                if show.seatMap[row][col].seatOccupied == None and show.seatMap[row][col].seatType == "classic" and classicSeatCount:
                    show.seatMap[row][col].seatOccupied = True
                    classicSeatCount -= 1
                    totalCost += show.seatMap[row][col].seatCost
                    seatsBooked.append([row, col])

                if not classicSeatCount and not premiumSeatCount:
                    print("Booking Id is: ", BookingManager.bookingId)
                    print("Total Cost is: ", totalCost)
                    print("Seats Booked are: ", end = "")
                    for seats in seatsBooked:
                        print(chr(seats[0]), seats[1])
                    return