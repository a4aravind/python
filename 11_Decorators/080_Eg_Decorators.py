def pre_requisites(func):
    def wrapper():
        print("Ensure sufficient charge")
        print("Wear helmet")
        func()
        print("Remove helmet")
        print("Charge for next ride")
    return wrapper


@pre_requisites
def drive_eScooter():
    print("Ride the electric scooter")


drive_eScooter()
