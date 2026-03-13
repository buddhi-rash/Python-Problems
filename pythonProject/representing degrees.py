# Enter your code here. Read input from STDIN. Print output to STDOUT
import math

ab = int(input())
bc = int(input())


theta = math.atan(ab / bc)
ang = round(math.degrees(theta))


print(f"{ang}\N{DEGREE SIGN}")