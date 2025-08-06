from ShowFactory import ShowFactory
from SmallShow import SmallShow
from MediumShow import MediumShow


class ShowStore(ShowFactory):
    def __init__(self):
        super().__init__()

    def createShow(self, id, showType):
        if showType == "small":
            return SmallShow.createShow(id)
        elif showType == "medium":
            return MediumShow.createShow(id)