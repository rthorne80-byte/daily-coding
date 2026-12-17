clock_in = int(input("What hour did you clock in?"))

if clock_in < 7:
    print("Early clock in!")
elif clock_in == 7:
    print("On time!")
else:
    print("Late clock in!")