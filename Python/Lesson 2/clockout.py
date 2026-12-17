worker = input("Worker name: ")
hours = float(input("Hours worked: "))
rate = float(input("Hourtly rate: "))
pay = hours * rate
print(f"{worker} worked {hours} hours at a rate of ${rate:.2f} per hour.")
print(f"Pay for today: ${pay:.2f}")
