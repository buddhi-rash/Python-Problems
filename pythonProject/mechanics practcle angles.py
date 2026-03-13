import math
def get_angle(time,ang_freq):
    return math.degrees(ang_freq*time)
ang_freq = float(input())
while True:
    time = float(input())
    if time == -1:
        break
    print(get_angle(time,ang_freq))

