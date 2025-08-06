from abc import ABC, abstractmethod

from PremiumSeats import PremiumSeats
from ClassicSeats import ClassicSeats
# from ShowStoreFile import ShowStore


class ShowFactory(ABC):
    def initializeShow(self, id, type, premiumSeatCount):
        
        newShow = self.createShow(id, "small")

        for i in range(newShow.rows):
            seatRow = list()
            for j in range(newShow.cols):
                if premiumSeatCount:
                    seatRow.append(PremiumSeats())
                    premiumSeatCount -= 1
                else:
                    seatRow.append(ClassicSeats())
            newShow.seatMap.append(seatRow)

        return newShow
    
    
    @abstractmethod
    def createShow():
        pass
