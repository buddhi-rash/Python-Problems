#time complexity 625ms (8.22%)
#space complexity 16.77mb (69.90%)
#Direct approach

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate = list(senate)
        n = len(senate)
        while "R" in senate and "D" in senate:
            left = 1
            while senate[0] == senate[left]:
                left += 1
            senate.pop(left)
            senate.append(senate.pop(0))
            n -= 1

        return "Radiant" if senate[0] == "R" else "Dire"


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)


#time complexity 34ms (98.76%)
#space complexity 16.99mb (36.58%)
#using a queue


from collections import deque


class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        radiant = deque()
        dire = deque()

        # Separate senators into their respective queues
        for i, char in enumerate(senate):
            if char == 'R':
                radiant.append(i)
            else:
                dire.append(i)

        while radiant and dire:
            r_index = radiant.popleft()
            d_index = dire.popleft()

            # The senator who survives bans the next senator from the opposite party
            if r_index < d_index:
                radiant.append(r_index + n)
            else:
                dire.append(d_index + n)

        return "Radiant" if len(radiant) > len(dire) else "Dire"


"""Using Deques: We use two deques (radiant and dire) to keep track of the indices of 'R' and 'D' senators respectively. Deques allow efficient O(1) operations for adding and removing elements from both ends.

Simulation Process:

We iterate through the senate string initially to populate the deques based on the party affiliation of each senator.

The simulation continues until either the radiant or dire deque becomes empty, indicating the victory of one party.

Each iteration of the loop represents a senator banning the next senator of the opposite party who is furthest forward in the line (popleft()).

Decision Logic:

After the simulation ends, we determine the winner based on the length of the radiant and dire deques. The party with the larger deque is declared the winner.
Key Benefits:
Efficiency: The use of deques ensures that operations are efficient (O(1)) for adding and removing senators from both ends.

Correctness: This approach accurately simulates the process of banning senators strategically until only one party remains, ensuring a correct prediction of the winning party.

Clarity: The logic is clear and directly simulates the problem statement without unnecessary complications or inefficiencies."""