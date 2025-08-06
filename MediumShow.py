from Shows import Shows

class MediumShow(Shows):
    def createShow(id):
        # Take input for show name, timing etc etc
        newShow = Shows(id, "Movie2", 30, 30, "6:00Am", "9:00Am", "Silvercity")
        return newShow