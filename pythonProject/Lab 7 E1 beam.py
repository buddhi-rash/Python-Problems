# create a object class as beams for represent the beams

'''create beams class'''


class beams():
    '''define the charasterestic variables of the beam'''

    def __init__(self, details):
        data_list = list(map(float, details.split()))
        self.length = data_list[0]
        self.young_Mod = data_list[1] * 10 ** 9
        self.I = data_list[2]
        self.load = data_list[3] * 10 ** 3

    '''create a max_deflection class method to calculate and return the maximum deflection of the beam for given details'''

    def max_deflection(self):
        # calculate the maximum deflection
        p = self.load
        l = self.length
        E = self.young_Mod
        I = self.I

        md = (p * pow(l, 3)) / (48 * E * I)

        # format the maximum deflection for 6 decimal points and return the deflection
        return "{:.6f}".format(md)

    '''create a max_stress class method to calculate and return the maximum stress of the beam for given details'''

    def max_stress(self):
        # calculate the maximum stress at the middle of the beam
        p = self.load
        l = self.length
        I = self.I

        ms = (p * l) / (4 * I)

        # format the maximum stress for 2 decimal points and return the stress
        return "{:.2f}".format(ms)

    '''create a get_length class method to return the length of the beam'''

    def get_length(self):
        return (self.length)


'''define a get_output function to create and print the final statement'''


def get_output(MD, MS, L, index):
    return_statement = f"Beam {index}: Length: {L} m, Max Deflection: {MD} m, Max Bending Stress: {MS} Pa"

    print(return_statement)

    return None


# get the file name from user input
file_name = input()

# open the source file
beam_file = open(file_name, "r")

# create a beam_index variable to keep track of the beam number
beam_index = 1

# iterate through every line of the source file
for line in beam_file:
    # create a beam object for the perticular beam details
    test_beam = beams(line)

    # calculate the maximum deflection
    M_deflection = test_beam.max_deflection()

    # calculate the maximum stress
    M_stress = test_beam.max_stress()

    # get the beam length
    beam_length = test_beam.get_length()

    # print the neccessary details
    get_output(M_deflection, M_stress, beam_length, beam_index)

    # add 1 for the beam index to keep track of the beams
    beam_index += 1










