#------distance covered by vehicle-----

def calculate_distance(speed, time):
    return speed * time

speed = float(input("Enter vehicle speed: "))
time = float(input("Enter  vehicle time: "))

print("Distance traveled:", calculate_distance(speed, time))





