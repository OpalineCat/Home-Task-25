class Dog_Breed:
    def __init__(self, breed, Hair):

        self.breed = breed
        self.hair = Hair
   

    
Poodle = Dog_Breed("Poodle", "Curly")

print("Dog 1 breed:" , Poodle.breed)
print("Dog 1 hair:" , Poodle.hair)

Pomeranian = Dog_Breed("Pomeranian", "White, Short")

print("Dog 2 breed:" , Pomeranian.breed)
print("Dog 2 hair:" , Pomeranian.hair)

Chihuhaha = Dog_Breed("Chihuhaha", "Smooth Coat - short, Long Coat - long")

print("Dog 3 breed:" , Chihuhaha.breed)
print("Dog 3 hair:" , Chihuhaha.hair)

