from CuddlyToy import Engineer, Clown, BankManager

# Blue Teddy (Engineer)
e = Engineer("BearRobot", "Large", "Blue")
e.show_info()
e.make_sound()
e.hug()
e.build_robot()
e.write_code()

print("-" * 50)

# White Bunny -> Clown
c = Clown("Nincompoop", "Small", "White")
c.show_info()
c.jump_around()
c.blink_ears()
c.entertain()

print("-" * 50)

# Black Bunny -> Bank Manager
b = BankManager("CashBunny", "Medium", "Black")
b.show_info()
b.jump_around()
b.blink_ears()
b.manage_account()
