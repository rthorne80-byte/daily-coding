current_price = float(input("Enter the current price of the item: "))
target_price = float(input("Enter the target price of the item: "))
if current_price >= target_price:
    print("Target hit! consdier selling.")
elif current_price < target_price * 0.9:
    print("More than 10% below target.")
else:
    print('Not there yet.')
print(f"Price check for ${current_price}.")

