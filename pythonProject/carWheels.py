#the survice station solve

def cat(wheels):
    var = 1
    if (wheels - 5) % 4 == 0:
        return 1, 2
    else:
        while True:
            var += 1
            for i in range(1, var):
                car_wheels = wheels - (var-i)*3 - i*2
                if car_wheels % 4 == 0:
                    return i, var
            

wheels = int(input())
if wheels < 9:
    print("Error")
else:
    i, var = cat(wheels)

    bikes = i
    three_wheels = (var-i)

    car_wheels = wheels - (var-i)*3 - i*2
    cars = int(car_wheels / 4)

    print("cars : {}, three_wheels : {}, bikes : {}".format(cars,three_wheels,bikes))



