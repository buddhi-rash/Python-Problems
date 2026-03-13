radius = float(input())

radius /= 100

weight = 3*4*3.142*radius**2*9.81

upthrust = (4*3.142*(radius**3)*1000*9.81)/3

tension = upthrust - weight

print("Tension of the cable is",int(tension),"N")
