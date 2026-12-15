
meters = {"m":1, 'km': 0.001, 'mi': 0.000621371, 'ft': 3.28084 }
kiliometers = {"km": 1, "m": 1000, "mi": 0.621371,"ft": 3280.84}
miles = {"mi": 1,"km": 1.60934, "m": 1609.34, "ft": 5280}
feet = { "ft": 1, "m": 0.3048, "km": 0.0003048, "mi": 0.000189394}


dirct = {"m":meters,}


st = ["length", "mass"]
overall = input(f"unit for convertion: {st}")


units = ["m","km","mi","ft"]
if overall == "length":
   print(units)
else:
   print("Err")
# how many blank to blank
unit_greater = input("select base in port: ")
unit_less = input("select base out port: ")
num1 = float(input())




if meters[unit_greater] > meters[unit_less]:
index = meters[unit_greater] * meters[unit_less]
total = num1 * index
print(total)
elif meters[unit_greater] < meters[unit_less]:
index2 = meters[unit_greater] / meters[unit_less]
total2 = num1 / index2
print(total2)


else:
  print("Er")




if kiliometers[unit_greater] > kiliometers[unit_less]:
index = kiliometers[unit_greater] * kiliometers[unit_less]
total = num1 * index
print(total)
elif kiliometers[unit_greater] < kiliometers[unit_less]:
index2 = kiliometers[unit_greater] / kiliometers[unit_less]
total2 = num1 / index2
print(total2)


else:
  print("Er")




if miles[unit_greater] > miles[unit_less]:
index = miles[unit_greater] * miles[unit_less]
total = num1 * index
print(total)
elif miles[unit_greater] < miles[unit_less]:
index2 = miles[unit_greater] / miles[unit_less]
total2 = num1 / index2
print(total2)


else:
  print("Er")


if feet[unit_greater] > feet[unit_less]:
index = feet[unit_greater] * feet[unit_less]
total = num1 * index
print(total)
elif feet[unit_greater] < feet[unit_less]:
index2 = feet[unit_greater] / feet[unit_less]
total2 = num1 / index2
print(total2)


else:
  print("Er")
