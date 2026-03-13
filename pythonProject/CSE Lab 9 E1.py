import os

os.environ['MPLCONFIGDIR'] = os.getcwd() + "/configs/"

import matplotlib.pyplot as plt

# Your code should be included here. 
# Avoid using the print function in the code, as it may cause errors

'''define a funtion to break down the given input file'''


def get_info(source_file):
    # read input voltage,output voltage and tolerance
    Vi, Vo, t = map(float, source_file.readline().strip("\n").split(","))

    # get the resistors array to a list
    resistors = list(map(int, source_file.readline().split(",")))

    return Vi, Vo, t, resistors


'''define a function to get the ratio betweeen output voltage and input voltage'''


def V_ratio(R1, R2):
    return R2 / (R1 + R2)


'''define a function to calculate and return the power dissapation of a resistance pair'''


def power_diss(Vin, R1, R2):
    return pow(Vin, 2) / (R1 + R2)


'''define a permutations function to get all the possible arrangements of resistor pairs from the given resistors'''


def generate_permutations(resistors):
    # create an empty list for the resistors pairs
    pairs = []

    # iterate through the resistors list
    for R1 in resistors:
        for R2 in resistors:

            # continue if both resistors are same
            if R1 == R2:
                continue

            # add the created resistor pair as a tuple to the list
            pairs.append((R1, R2))

    # return the resistor pairs in a list which have resistor pairs as tuples
    return pairs


################################################################################
'''calculate the R1,R2 values'''
################################################################################

# get the input source files and create an output file
file_name = input()
source_file = open(file_name, "r")
out_file = open("output.txt", "a")

# get the required informations from the source file
Vi, Vo, t, resistors = get_info(source_file)

# call the permutations function and get the resistors pairs
res_pairs = generate_permutations(resistors)

# declare a empty dictionary to hold the power dissapearance of the resistors pair and the resistors pair accordingly
power_hash = dict()

# iterate through the pairs list to get each possible resistors pairs
for R1, R2 in res_pairs:

    # calculate the output voltage
    Vout = Vi * V_ratio(R1, R2)

    # check whether if the ouput voltage is in the desired tolerance range
    if abs(Vout - Vo) <= t:
        # if yes calculate the power dissapation of the resistance pair and round it to 3 decimal places
        power = round(power_diss(Vi, R1, R2), 3)

        # update the power hash dictionary as power dissapation as the key and the resistance pair tuple as the value
        power_hash[power] = (R1, R2)

# get the minimum power dissapation of the all possible resistance pairs
minimum_heat_loss = min(power_hash.keys())

# get the R1,R2 value corresponding to the minimum power dissapation
R1, R2 = power_hash[minimum_heat_loss]

# write R1,R2 values to the output file
out_string = f"{R1}, {R2}"

out_file.write(out_string)

out_file.close()

################################################################################
'''plotting the graph'''
################################################################################

'''define a function to calculate the equvivalent resistance of a parallel connected resitors pair'''


def parallel_resistance(R2, RL):
    R_eq = (R2 * RL) / (R2 + RL)

    return R_eq


# create a array from 10,1000 from 10 by 10 steps for the RL values
RL_array = [10 * i for i in range(1, 101)]

# create empty list to the new voltage
V_new_array = []

# iterate through each RL value in the RL array
for RL in RL_array:
    # get the resultant resistance of R2 and RL
    R_eq = parallel_resistance(R2, RL)

    # get the voltage output
    V_new = V_ratio(R1, R_eq) * Vi

    # append the voltage output to the list
    V_new_array.append(V_new)

# plot the graph RL vs V_new
plt.plot(RL_array, V_new_array, color="red")
plt.title("Voltage vs Resistance")
plt.xlabel("Resistance(Ohms)")
plt.ylabel("Voltage(V)")
plt.grid()
plt.show()

################################################################################
# Please do not edit anything below this line.


##################### End of the programme #####################################