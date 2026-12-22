cyear=int(input("Enter current year:"))
lyear=int(input("Enter future year:"))

for year in range(cyear,lyear+1):
    if(year%4==0 and year%400==0) or (year%4==0 and year%100!=0):
        print(year)
