import os

os.environ['MPLCONFIGDIR'] = os.getcwd() + "/configs/"
import matplotlib.pyplot as plt


MODEL_1_INPUT_FILE, MODEL_2_INPUT_FILE, MODEL_3_INPUT_FILE = input().split()


################################################################################
# Please do not edit anything above this line.


# Function to read a file and return speed list.
def get_speed(file_name):
    speed = []
    ################## YOUR CODE STARTS HERE. ######################################
    # Read the file and get the values into the list.
    speed_file = open(file_name, "r")

    # iterate through source file and get the details
    for instants in speed_file:
        # split the string and get the speed
        instantaneous_speed = list(instants.split())[1]

        # append speed
        speed.append(int(instantaneous_speed))

    ################## YOUR CODE ENDS HERE. ########################################
    return speed


# Function gets the filename and returns the speeds in metres per second format.
def convert_kmph_to_ms(filename):
    ################## YOUR CODE STARTS HERE. ######################################
    # Read the values using get_speed function and return the converted values as a list.

    # get the speeds in kmh list from get_speed function
    speeds_in_kmh = get_speed(file_name)

    # turn all the elements in the speeds list into ms by multiplying by 5/18
    final_speeds_in_ms = [round(5 / 18 * kmh, 4) for kmh in speeds_in_kmh]

    # return the speeds in ms
    return final_speeds_in_ms


################## YOUR CODE ENDS HERE. ########################################


# Function gets the speeds as a list of integers in metres per second format and returns the acceleration.
def get_acceleration(speeds):
    # Acceleration list is initialized to zero.
    # i.e. acceleration at time=0 is zero.
    acceleration = [0]
    ################## YOUR CODE STARTS HERE. ######################################
    # Write the code to calculate the acceleration.

    # iterate through the speeds list
    for i in range(1, len(speeds)):
        time = 0.1

        # calculate the velocity change of the last 0.1 seconds
        velocity_change = speeds[i] - speeds[i - 1]

        # calculate the acceleration
        acc = velocity_change / time

        # round and append the calculated acceleration to the acceleration list
        acceleration.append(round(acc, 2))

    ################## YOUR CODE ENDS HERE. ########################################
    return acceleration


######## WRITE THE CODE FOR TASK 1.4 and 1.5 BELOW #############################

# Use MODEL_1_INPUT_FILE, MODEL_2_INPUT_FILE, MODEL_3_INPUT_FILE variable
# names instead of 'model1.txt', 'model2.txt', 'model3.txt' to read files

# create a file_name_as_given to store the files names in a list
file_names_as_given = MODEL_1_INPUT_FILE, MODEL_2_INPUT_FILE, MODEL_3_INPUT_FILE

# implement two empty lists for acceleration informations and maximum acceleration
infos = []
max_acc = []

# iterate 3 times
for i in range(3):
    # get the coresponding file name
    file_name = file_names_as_given[i]

    # get the speeds in ms for concidering file
    speeds = convert_kmph_to_ms(file_name)

    # get the acceleration details
    accelerations = get_acceleration(speeds)

    # update infos list
    infos.append(accelerations)

    # add the maximum acceleration of the concidering file to the max_acc list
    max_acc.append(max(accelerations))

# create a times list to represent the time intervals that the speeds have measured
times = [i * 0.1 for i in range(11)]
# Plotting the lines with different styles
# plt.plot(time, model_acceleration[0] , label='model_1')


'''plot the graphs of the each case files'''
for j in range(3):
    plt.plot(times, infos[i], label='model_' + str(j + 1))

'''create a max_acceleration.txt file to output the resuls'''
maximum_accelerations_output = open('max_acceleration.txt', 'a')

# iterate through the max_acc list
for i in range(len(max_acc)):
    a = max_acc[i]

    # write the required details to the output max_acceleration file
    maximum_accelerations_output.write("model" + str(i + 1) + " " + str(a) + "\n")

# close the file
maximum_accelerations_output.close()

# Adding labels and title
plt.xlabel('Time(s)')
plt.ylabel('Acceleration(ms-2)')
plt.title('Acceleration Vs Time')
plt.show()

################################################################################
# Please do not edit anything below this line.


##################### End of the programme #####################################









