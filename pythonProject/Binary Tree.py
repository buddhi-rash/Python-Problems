class Node:

    def __init__(self, data):
        self.left = None
        self.right = None
        self.data = data

    def get_output(self):

        # Print the output depending on the evaluated value.
        # If the 0 <= value <= 999 the value is returned.
        # If the value < 0, UNDERFLOW is returned.
        # If the value > 999, OVERFLOW is returned.
        # :return: None

        value = self.evaluate()
        if value > 999:
            return 'OVERFLOW'
        elif value < 0:
            return 'UNDERFLOW'
        else:
            return str(value)

    #####################################################################
    ######### Your task is to implement the following methods. ##########
    #####################################################################

    def insert(self, data, bracketed):

        # Insert operators and operands into the binary tree.
        # :param data: Operator or operand as a tuple. E.g.: ('OPERAND', 34),
        #  ('OPERATOR', ‘+’)

        # :param bracketed: denote whether an operator is inside brackets or
        # not. If the operator is inside brackets, we set bracketed as
        # True.
        # :return: self
        if bracketed:
            if self.right is None:
                self.right = Node(data)

            else:
                self.right.insert(data,bracketed)

        else:
            if self.data is None:
                self.data = data

            elif data[0] == 'OPERAND':
                if self.right is None:
                    self.right = Node(data)
                else:
                    self.right.insert(data, bracketed)
            else:
                if self.left is None:
                    self.left = Node(data)
                else:
                    self.left.insert(data, bracketed)


        return self

    def evaluate(self):


        # Process the expression stored in the binary tree and compute the final

        # result.

        # To do that, the function should be able to traverse the binary tree.
        # Note that the evaluate function does not check for overflow or

        # underflow.

        # :return: the evaluated value

        pass


    def printinorder(root):
        if root is None:
            return
        else:
            print(root.data[1])
            root.printinorder(root.right)
            root.printinorder(root.left)

            return


root = Node(('OPERAND', 1))
root = root.insert(('OPERATOR', '+'), False)
root = root.insert(('OPERAND', 2), False)
root = root.insert(('OPERATOR', '*'), True)
root = root.insert(('OPERAND', 3), False)
root = root.insert(('OPERATOR', '+'), False)
root = root.insert(('OPERAND', 3), False)
root = root.insert(('OPERATOR', '^'), False)
root = root.insert(('OPERAND', 2), False)
root.printinorder()



