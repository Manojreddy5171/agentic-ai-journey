class Chai:
    def __init__(self, type__, strength):
        self.type = type__
        self.strength = strength


#------------Code duplication 👇-------------------#
class GingerChai(Chai):
    def __init__(self, type__, strength, spice_level):
        self.type = type__
        self.strength = strength
        self.spice_level = spice_level

#------------Code duplication end ☝️-------------------#



#-------------- Explicit call 👇-------------------#
class GingerChai(Chai):
    def __init__ (self, type__, strength, spice_level):
        Chai.__init(self, type__, strength, spice_level)
        self.spice_level - spice_level

#------------Explicit call end ☝️-------------------#

#-------------- Super() 👇-------------------#
class GingerChai(Chai):
    def __init__ (self, type__, strength, spice_level):
        super().__init__(type__,strength)
        self.spice_level = spice_level

#------------ super() end ☝️-------------------#
