class BaseChai:
    def __init__(self, type__):
        self.type = type__
    
    
    def prepare(self):
        print(f"preparing {self.type} chai....")


# -----------Base Class End--------------#


class MasalaChai(BaseChai):
    def add_spices(self):
        print(f"adding cardamom, ginger, cloves.")


class ChaiShop:
    chai_cls = BaseChai

    def __init__(self):
        self.chai = self.chai_cls("Regular")


    def serve(self):
        print(f"Serving {self.chai.type} Chai in the shop")
        self.chai.prepare()


class FancyChaiShop(ChaiShop):
    chai_cls = MasalaChai


shop = ChaiShop()
fancy = FancyChaiShop()
shop.serve()
fancy.serve()

fancy.chai.add_spices()
