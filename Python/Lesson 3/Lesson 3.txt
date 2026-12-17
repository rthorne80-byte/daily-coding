hours = float(input("Hours worked this week: "))

if hours  > 40:
    overtime = hours - 40
    print(f"Overtime! You worked {overtime} extra hours. ")
elif hours == 40:
    print("Exactly 40 - a full week.")
else:
    print(f"Regular week: {hours} hours.")
print('Timesheet checked.')