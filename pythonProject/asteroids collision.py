#time complexity 73ms (93.78%)
#space complexity 17.90mb (42.59%)


class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for astro in asteroids:
            while stack and astro < 0 and stack[-1] > 0:
                if stack[-1] < -astro:
                    stack.pop()
                    continue
                elif stack[-1] == -astro:
                    stack.pop()
                break
            else:
                stack.append(astro)

        return stack

"""Initialization: You start with an empty stack (stack) to keep track of asteroids that haven't collided yet.

Iterating through asteroids: You loop through each asteroid in the asteroids list.

Collision Logic:

Positive asteroid (astro > 0): Directly append it to the stack because it will not collide with any asteroids before it.

Negative asteroid (astro < 0): Check against the top asteroid in the stack to determine collisions:

While there are asteroids in the stack (stack is not empty) and the top asteroid in the stack is moving to the right (stack[-1] > 0), and the current asteroid (astro) is moving to the left (astro < 0):
If the asteroid on the stack (stack[-1]) is smaller in absolute value than the current asteroid (-astro), the asteroid on the stack gets destroyed (stack.pop()).
If they have equal absolute values (stack[-1] == -astro), both asteroids get destroyed (stack.pop()).
If none of these conditions match (i.e., the current asteroid survives the collision with all asteroids on the stack), append it to the stack.
Returning the Result: After processing all asteroids, stack contains the surviving asteroids (those that haven't collided).

Edge Cases Handled:

Single asteroid scenarios.
No collisions between asteroids.
Improvements:

The code effectively handles the problem using a stack-based approach, ensuring efficient collision detection and space management."""



