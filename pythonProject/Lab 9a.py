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
            if self.left is None:
                self.left = Node(data)
                return self.left
            else:
                return self.left.insert(data, bracketed)
        else:
            if self.right is None:
                self.right = Node(data)
                return self.right
            else:
                return self.right.insert(data, bracketed)

        return self

    def evaluate(self):

        # Process the expression stored in the binary tree and compute the final

        # result.

        # To do that, the function should be able to traverse the binary tree.
        # Note that the evaluate function does not check for overflow or

        # underflow.

        # :return: the evaluated value
        if self.data[0] == 'OPERAND':
            return self.data[1]

            # Otherwise, evaluate the left and right subtrees
        left_value = self.left.evaluate() if self.left else 0
        right_value = self.right.evaluate() if self.right else 0

        # Perform the operation based on the operator
        if self.data[1] == '+':
            return left_value + right_value
        elif self.data[1] == '*':
            return left_value * right_value
        elif self.data[1] == '^':
            return left_value ** right_value

root = Node(('OPERAND', 1))
root = root.insert(('OPERATOR', '+'), False)
root = root.insert(('OPERAND', 2), False)
root = root.insert(('OPERATOR', '*'), True)
root = root.insert(('OPERAND', 3), False)
root = root.insert(('OPERATOR', '+'), False)
root = root.insert(('OPERAND', 3), False)
root = root.insert(('OPERATOR', '^'), False)
root = root.insert(('OPERAND', 2), False)
information = root.get_output()
print(information)