import datetime
import calendar

x = datetime.datetime.now()
print(x)

mydate = datetime.date.today()
print(mydate)

this_yr = datetime.date.today()
print(this_yr.year)
print(this_yr.month)

yy = 2025
mm = 9
print(calendar.month(yy,mm))


cal = calendar.Calendar()
week_days = cal.iterweekdays()

for day in week_days:
    print(day)
