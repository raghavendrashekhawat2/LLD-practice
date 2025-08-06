from Shows import Shows

class SmallShow(Shows):
    def createShow(id):
        # Take input for show name, timing etc etc
        newShow = Shows(id, "Movie1", 15, 15, "10:00Am", "12:00Pm", "Silvercity")
        return newShow