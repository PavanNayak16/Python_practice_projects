
c_name=input("Enter a customer name :")
hotel_name=input("Enter a hotel name :")
r_number=int(input("Enter a  number of rooms :"))
r_price=float(input("Enter room price per day :"))
booking_day=int(input("Enter number of booking days :"))
total_cost=r_number*r_price*booking_day
compare=booking_day>3
member="a" in c_name
logic=r_number>2 and booking_day>3

print(f"Hotel Booking System 🏨")
print(f"Customer name : {c_name}")
print(f"Hotel name : {hotel_name}")
print(f"Number of rooms : {r_number}")
print(f"Room price per day : {r_price}")
print(f"Number of booking days : {booking_day}")
print(f"Total booking  cost : {total_cost}")
print(f"Booking days greater than 3: {compare}")
print(f"Letter 'a' in customer name: {member}")
print(f"Room and day condition: {logic}")