import time

timer = int(input("Enter the time in second: "))

for i in range(timer,0,-1):
    second = i % 60 #Get the value in range from 00 to 59
    minute = int(i/60)%60 #Convert the minute, and get the remainder if the minute is greater than 60
    hour = int(i/3600)
    print(f"{hour:02}:{minute:02}:{second:02}")
    time.sleep(1)


print("Time's up")