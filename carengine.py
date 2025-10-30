print("===CAR ENGINE STATUS CHECKER===")
print("------------------------")
engine_temp = float(input("enter engine temperature(C)"))
oil_level = float(input("enter oil level(inliters)"))
battery_voltage = float(input("enter battery voltage(V)"))

print("checking engine status")

if engine_temp < 70:
    print("engine tem is low allow car to warm up")
elif 70 <=engine_temp <=100:
    print("engine temp is normal")
else:
    print("engine temp is high-stop the car and check cooling engine")

    if oil_level < 2:
        print("oil level is low - add more engine oil")
    elif 2 <= oil_level <=4:
        print("oil level is good")
    else:
        print("oil level is oo high-reduce to recommended level")

        print("Engine check complete.Drive safely!")