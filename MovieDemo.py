from MovieManager import MovieManager
from BookingManager import BookingManager

class MovieDemo():
    def run(self):
        ddnManager = MovieManager()

        ddnManager.addMovie("Movie1", "2hrs", 3)
        ddnManager.addMovie("Movie2", "3hrs", 4)


        ddnManager.addTheater("SilverCity", "Vikas Nagar")
        ddnManager.addTheater("PVR", "Rajpur Road")


        ddnManager.addShow("small", 15)

        # print(ddnManager.movieList)
        # print(ddnManager.theaterList)
        # print(ddnManager.showList)


        # ddnManager.listMovies()
        # ddnManager.listTheater()
        ddnManager.listShow()

        bkingManager = BookingManager()
        print(ddnManager.showList[0])
        BookingManager.bookTicket(ddnManager.showList[0])
        ddnManager.listShow()


demo = MovieDemo()
demo.run()