class CuddlyToy:
    def __init__(self, name="Unknown", size="Medium", color="White"):
        self.name = name
        self.size = size
        self.color = color

    def set_name(self, n):
        self.name = n

    def set_size(self, s):
        self.size = s

    def set_color(self, c):
        self.color = c

    def get_name(self):
        return self.name

    def get_size(self):
        return self.size

    def get_color(self):
        return self.color

    def show_info(self):
        print(f"[CuddlyToy Info] Name: {self.name}, Size: {self.size}, Color: {self.color}")


# Intermediate Class - Teddy
class Teddy(CuddlyToy):
    def __init__(self, name="Unknown", size="Medium", color="White"):
        super().__init__(name, size, color)

    def make_sound(self):
        print("Teddy action: Growls (Grrr!)")

    def hug(self):
        print("Teddy action: Gives a warm hug.")


# Engineer (Blue Teddy)
class Engineer(Teddy):
    def __init__(self, name="Unknown", size="Medium", color="White"):
        super().__init__(name, size, color)

    def build_robot(self):
        print("Engineer Teddy action: Builds an intellectual robot.")

    def write_code(self):
        print("Engineer Teddy action: Writes complicated Java code.")


# Gardener (Red Teddy)
class Gardener(Teddy):
    def __init__(self, name="Unknown", size="Medium", color="White"):
        super().__init__(name, size, color)

    def plant_flowers(self):
        print("Gardener Teddy action: Plants colorful and adorable flowers.")

    def water_plants(self):
        print("Gardener Teddy action: Waters the plants in a calm manner.")


# Intermediate Class - Bunny
class Bunny(CuddlyToy):
    def __init__(self, name="Unknown", size="Medium", color="White"):
        super().__init__(name, size, color)

    def jump_around(self):
        print("Bunny action: Jumps around delightfully.")

    def blink_ears(self):
        print("Bunny action: Blinks its ears playfully.")


# Clown (White Bunny)
class Clown(Bunny):
    def __init__(self, name="Unknown", size="Medium", color="White"):
        super().__init__(name, size, color)

    def entertain(self):
        print("Clown Bunny action: Tells a joke and performs magic tricks.")


# Bank Manager (Black Bunny)
class BankManager(Bunny):
    def __init__(self, name="Unknown", size="Medium", color="White"):
        super().__init__(name, size, color)

    def manage_account(self):
        print("BankManager Bunny action: Opens a savings account and prints the balance slip humorously.")
