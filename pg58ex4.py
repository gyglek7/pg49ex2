def weeklyWage(rate, weekHours):
    wage = 0.0
    for i in range(5):
        wage += rate * weekHours[i]
    wage += rate * 1.5* weekHours[5]
    wage += rate * 2 * weekHours[6]
    return wage
#main prog
hours = [0]*7
totalHours = 0
employee = input("Enter emplyee's name: ")
week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
hourlyRate = float(input("Enter hourly rate of employee: "))
for i in range(7):
    hours[i] = int(input("Enter hours worked on "+week[i]+":"))
    totalHours += hours[i]
TotalPay = weeklyWage(hourlyRate, hours)
print("Employee Name : ", employee)
print("Total hours worked : ", totalHours)
print("Total pay : ", TotalPay)
        

    
