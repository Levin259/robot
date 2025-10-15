class robots:
    name="Foggi"
    module="20"

    def introduction(self):
        print("Hello. I am a robot!")
    def details(self):
        print("My name is", self.name)
        print("I am module", self.module)

ob=robots()
ob.introduction()
ob.details()