Laptop_price = 55999.50
Mobile_price = 18499.75
Headphones_price = 2499.25
Quantity_of_laptops = 2
Quantity_of_mobiles = 3
Quantity_of_headphones = 4
#Calculate the total price of each product.
total_Laptop_price=Laptop_price*Quantity_of_laptops
total_Mobile_price =Mobile_price*Quantity_of_mobiles
total_headphones_price=Headphones_price*Quantity_of_headphones
#Calculate the grand total. 
grand_total=total_Laptop_price+total_Mobile_price+total_headphones_price

#Calculate a 12% discount
discount=grand_total*12/100
#Calculate the final bill after discount.
final_bill= grand_total-discount
#Calculate the average price per item.
average_price=grand_total/9
#Display all results.
print ("total Laptop price:", total_Laptop_price) 
print("total Mobile price:", total_Mobile_price) 
print ("total headphones price:",total_headphones_price)
print ("grand total:",grand_total)
print ("discount:",discount)

print("final bill:",final_bill) 
print ("average price:",average_price) 
