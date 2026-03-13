
# Please do not edit anything above this line.
################################################################################


# Your code should be included here.
# You should define and use the analyseSeriesCircuit(), analyseParallelCircuit() functions in your solution.
import math

"""define an inductive_impedance function to calcualate the magnitude of the impedance of an inductor"""


def inductive_impedance(L, f):
    # calculate angular frequency then the impedance
    ang_freq = 2 * math.pi * f
    Z = ang_freq * L * pow(10, -3)

    # return impedance
    return Z


"""define an capacitive_impedance function to calcualate the magnitude of the impedance of an capacitor"""


def capacitive_impedance(C, f):
    # calculate the angular frequency then the impedance
    ang_freq = 2 * math.pi * f
    Z = 1 / (ang_freq * C * pow(10, -6))

    # return impedance
    return Z


"""define a current function to calculate the current through a load"""


def current(V, Z):
    # calculate I using V = IZ
    I = V / Z

    return I


"""define the analyseSeriesCircuit function to calculate required details for a series circuit"""


def analyseSeriesCircuit(R, L, C, V, f):
    # calculate the impedances of inductor and the capacitor
    ZL = inductive_impedance(L, f)
    ZC = capacitive_impedance(C, f)

    # calculate the total impedance for a series circuit
    Total_impedance = math.sqrt(R ** 2 + (ZL - ZC) ** 2)

    # get the current through the system
    IS = current(V, Total_impedance)

    # calculate the phase angle in radians for series circuit
    phase_ang_rad = math.atan((ZL - ZC) / R)

    # convert radians to degrees
    phase = math.degrees(phase_ang_rad)

    # return the required informations as a list
    return [ZL, ZC, Total_impedance, IS, phase]


"""define the analyseParallelCircuit function to calculate required details for a parallel circuit"""


def analyseParallelCircuit(R, L, C, V, f):
    # calculate the impedances of inductor and the capacitor
    ZL = inductive_impedance(L, f)
    ZC = capacitive_impedance(C, f)

    # calculate the reciprocal of total impedance for a series circuit
    impedance_reciprocal = math.sqrt(1 / (R ** 2) + ((1 / ZL) - (1 / ZC)) ** 2)

    # get the total_impedance
    Total_impedance = 1 / impedance_reciprocal

    # get the current through the system
    IS = current(V, Total_impedance)

    # calculate the phase angle in radians for series circuit
    phase_ang_rad = math.atan(R / ZL - R / ZC)

    # convert radians to degrees
    phase = math.degrees(phase_ang_rad)

    # return the required informations as a list
    return [ZL, ZC, Total_impedance, IS, phase]


################################################################################

################################################################################

# get the file name from user input and get the source file
file_name_input = input()
source_file = open(file_name_input, "r")

# create the output file to write the required details
output_file = open("result.txt", "a")

# iterate through the source file
for details in source_file:

    # determine circuit type
    Type = list(details.split())[0]

    # get the RLCVf values for the testcase
    R, L, C, V, f = map(int, list(details.split()[1:]))

    # check if the system is series or parallel and call the corresponding function
    if Type == "series":
        infos = analyseSeriesCircuit(R, L, C, V, f)

    else:
        infos = analyseParallelCircuit(R, L, C, V, f)

    # create an empty output string to reprsent the reqired output
    output_string = ""

    # iterate through the calculated details and format to 1 decimal points
    for elements in infos:
        output_string += "{:.1f}".format(elements) + " "

    # format the string as required and write the required details to the output file
    output_string.strip(" ")

    output_string += "\n"

    output_file.write(output_string)

# close both opened files
source_file.close()
output_file.close()

################################################################################
# Please do not edit anything below this line.

##################### End of the programme #####################################
