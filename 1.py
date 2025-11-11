while True:
    print("======= Welcome to Travel Ride Booking =======")

    print("Book your service ride:")
    print("1. Car")
    print("2. Bus")
    print("3. Train")
    print("4. Flight")
    print("5. Exit")

    ride_choice = int(input("Passenger, enter your ride choice: "))

    if ride_choice == 5:
        print("Thank you for visiting Travel Ride Booking! Have a great day!")
        break

    if ride_choice == 1:
        print("***** Car Rides ******")
        print("---We have provided you special options and discount in Car Ride----")
        print("1. City Ride = ₹300 per seat")
        print("2. Outstation Ride = ₹500 per seat")
        print("3. Tour Ride = ₹800 per seat")
        car_choice = int(input("Enter your ride option: "))

        if car_choice == 1:
            seat = int(input("Enter number of seats: "))
            if seat <1 or seat > 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 300
            ride_name = "City Ride"
        elif car_choice == 2:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 500
            ride_name = "Outstation Ride"
        elif car_choice == 3:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 800
            ride_name = "Tour Ride"
        else:
            print("! Invalid option ! Please enter an available option")
            continue

    elif ride_choice == 2:
        print("--- Bus Rides ---")
        print("1. Local Bus - ₹100 per seat")
        print("2. Intercity Bus - ₹200 per seat")
        print("3. Tour Bus - ₹250 per seat")
        bus_choice = int(input("Enter your ride option: "))

        if bus_choice == 1:
            seat = int(input("Enter number of seats: "))
            if seat < 1 or seat > 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 100
            ride_name = "Local Bus"
        elif bus_choice == 2:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 200
            ride_name = "Intercity Bus"
        elif bus_choice == 3:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 250
            ride_name = "Tour Bus"
        else:
            print("!! Invalid option !!! Please enter an available option")
            continue

    elif ride_choice == 3:
        print("\n--- Train Rides ---")
        print("1. Sleeper - ₹150 per seat")
        print("2. AC 3 Tier - ₹300 per seat")
        print("3. AC 2 Tier - ₹500 per seat")
        train_choice = int(input("Enter your ride option: "))

        if train_choice == 1:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 150
            ride_name = "Sleeper Train"
        elif train_choice == 2:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 300
            ride_name = "AC 3 Tier Train"
        elif train_choice == 3:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 500
            ride_name = "AC 2 Tier Train"
        else:
            print("!! Invalid option !!! Please enter an available option")
            continue

    elif ride_choice == 4:
        print("\n--- Flight Rides ---")
        print("1. Domestic Flight - ₹2000 per seat")
        print("2. International Flight - ₹5000 per seat")
        flight_choice = int(input("Enter your ride option: "))

        if flight_choice == 1:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 2000
            ride_name = "Domestic Flight"
        elif flight_choice == 2:
            seat = int(input("Enter number of seats: "))
            if seat <= 1 or seat >= 50:
                print("Invalid seat count! Seats must be between 2 and 49.")
                continue
            total_bill = seat * 5000
            ride_name = "International Flight"
        else:
            print("Invalid option! Please enter an available option")
            continue

    else:
        print("Invalid option! Please enter an available option (1 - 5)")
        continue

    print("\n===== Pay Your Bill =======")
    print(f"Ride Type: {ride_name}")
    print(f"Seats Booked: {seat}")
    print(f"Total Bill: ₹{total_bill}")

    print("\n*** Select Payment Method ***")
    print("1. Cash")
    print("2. Card")
    print("3. UPI")

    payment = int(input("Enter your payment choice: "))

    if payment == 1:
        print("Payment done by Cash.")
    elif payment == 2:
        print("Payment done by Card.")
    elif payment == 3:
        print("Payment done by UPI.")
    else:
        print(" Invalid payment option! Please select a valid payment method.")
        continue  
    print(" Bill Paid Successfully!")
    print("=== Booking Confirmed ===")
    print("!! Thank you for choosing Travel Ride Services! Visit Again **")
