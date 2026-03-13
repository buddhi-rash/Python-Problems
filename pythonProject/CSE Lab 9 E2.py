
INPUT_FILE_NAME = input()
################################################################################
# Do not change anything above this line
################################################################################

# Enter your code here
# Use INPUT_FILE_NAME variable to read the file instead of 'contamination_analysis.txt'
import re

'''define a function to split the string and return the components as a list'''


def compo(formula):
    return list(formula.split("-"))


'''define a function to break down the components'''


def chemical_combination(components):
    # create an empty dictionary for Chemical molecule : molecule count
    ele_hash = dict()

    for elements in components:

        # check and find any matches of the necessary chemicals in the given components
        ele = re.findall(r"S|O|Cl|Na|Mg", elements)

        if ele:
            # get the corresponding chemical if there is a match
            chemical = ele[0]

            # check and find if there is any digits in the components
            quantity = re.findall("\\d", elements)

            # check if the chemical molecule already in the dictionary
            if chemical not in ele_hash:

                # if not in the dictionary create a new entry and set the count to 1
                ele_hash[chemical] = 1
                if quantity:
                    # if the chemical molecule count is greater than 2 update the dictionary value to the new value
                    atoms = quantity[0]

                    ele_hash[chemical] = int(atoms)

            # update the molecule count if the chemical molecule already in the dictionary
            else:
                if quantity:
                    atoms = quantity[0]
                    ele_hash[chemical] += int(atoms)

    # return the molecules dictionary as molecule:count
    return ele_hash


'''define a function to return true if its level 1 else false'''


def is_level_1(ele_hash):
    if ("S" in ele_hash and ele_hash["S"] > 0 and
            "O" in ele_hash and ele_hash["O"] > 3 and
            "Na" in ele_hash and ele_hash["Na"] > 0):
        # update the molecules dictionary if it belongs to level 1
        ele_hash["S"] -= 1
        ele_hash["O"] -= 4
        ele_hash["Na"] -= 1
        return True

    return False


'''define a function to return true if its level 2 else false'''


def is_level_2(ele_hash):
    if ("S" in ele_hash and ele_hash["S"] > 0 and
            "O" in ele_hash and ele_hash["O"] > 2 and
            "Mg" in ele_hash and ele_hash["Mg"] > 0):
        ele_hash["S"] -= 1
        ele_hash["O"] -= 3
        ele_hash["Mg"] -= 1
        return True
    return False


'''define a function to return true if its level 3 else false'''


def is_level_3(ele_hash):
    if ("O" in ele_hash and ele_hash["O"] > 1 and
            "Cl" in ele_hash and ele_hash["Cl"] > 2):
        ele_hash["O"] -= 2
        ele_hash["Cl"] -= 3
        return True
    return False


'''create a categorize function to categorize the chemical formulas as the priority'''


def Categorize(formula, Out_files, name):
    # create the molecules dictionary and assign it to ele hash
    ele_hash = chemical_combination(compo(formula))

    # check for level 1 and belong to any level 2 or level 3
    if is_level_1(ele_hash):
        if is_level_2(ele_hash):
            Out_files[4].write(name)
        elif is_level_3(ele_hash):
            Out_files[4].write(name)
        else:
            Out_files[1].write(name)

    # check for level 2 and if its belong to level 3
    elif is_level_2(ele_hash):
        if is_level_3(ele_hash):
            Out_files[4].write(name)
        else:
            Out_files[2].write(name)

    # check if formula belong to level 3
    elif is_level_3(ele_hash):
        Out_files[3].write(name)

    # if formula doesnt belong to any of the above levels,categorize it to level 0
    else:
        Out_files[0].write(name)


##################################################################################            


##################################################################################    


# get the source file from the user input given above
source_file = open(INPUT_FILE_NAME, "r")

# create 5 output files for each levels from 0-4
level_0 = open("Level_0.txt", "a")
level_1 = open("Level_1.txt", "a")
level_2 = open("Level_2.txt", "a")
level_3 = open("Level_3.txt", "a")
level_4 = open("Level_4.txt", "a")

# create a list from all the output files for convenience
Out_list = [level_0, level_1, level_2, level_3, level_4]

# iterate through the source file lines and categorize the chemical
for formulas in source_file:
    chemical_name, chemical_formula = formulas.split()
    Categorize(chemical_formula, Out_list, chemical_name + "\n")

# close the all opened output file and the source file
source_file.close()
level_0.close()
level_1.close()
level_2.close()
level_3.close()
level_4.close()

################################################################################
# Do not change anything below this line.
