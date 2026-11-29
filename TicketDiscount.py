age=int(input("Enter age:"))
Amount=int(input("Enter amount:"))
if age>12:
    print("Ticket price 100")
else:
    print(f"Ticket price {Amount*(90/100)}")