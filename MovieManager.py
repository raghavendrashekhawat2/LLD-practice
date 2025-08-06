from Movies import Movies
from Seats import Seats
from Shows import Shows
from Theaters import Theaters

from ShowStoreFile import ShowStore


class MovieManager():
    movieList = list()
    theaterList = list()
    showList = list()

    def addMovie(self, name, duration, rating):
        newMovie = Movies(name, duration, rating)
        self.movieList.append(newMovie)

    
    def addTheater(self, name, location):
        newTheater = Theaters(name, location)
        self.theaterList.append(newTheater)

    
    def addShow(self, type, premiumSeats):
        city1ShowStore = ShowStore()
        newShow = city1ShowStore.initializeShow(len(self.showList), type, premiumSeats)
        # newShow.initializeSeats(premiumSeats)
        self.showList.append(newShow)


    def listMovies(self):
        for movie in self.movieList:
            print(movie.name, movie.duration, movie.rating)

    
    def listTheater(self):
        for theater in self.theaterList:
            print(theater.name, theater.location)

    
    def listShow(self):
        for show in self.showList:
            print(show.showName)
            # print(len(show.seatMap))
            for i in range(len(show.seatMap)):
                for c in range(len(show.seatMap[i])):
                    if show.seatMap[i][c].seatOccupied:
                        print("O", end = " ")
                    elif show.seatMap[i][c].seatType == "classic":
                        print("C", end = " ")
                    else:
                        print("P", end = " ")
                print()
