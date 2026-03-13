from collections import Counter

def suit_list(hand):
    return [block[1] for block in hand]

def values_list(hand):
    return [block[0] for block in hand]

def royal_flush(hand):

    check_set = {"10","j","Q","K","A"}
    return len(set(suit_list(hand))) == 1 and set(values_list(hand)) == check_set

def straight_flush(hand):
    if len(set(suit_list(hand))) == 1:
        values = values_list(hand)
        values.sort()

        return all(values[i] + 1 == values[i+1] for i in range(len(values)-1))

def flush(hand):
    return len(set(suit_list(hand))) == 1

def full_house(hand):
    value_counts = Counter(values_list(hand))
    return len(value_counts) == 2 and any(count == 3 for count in value_counts.values())

def three_of_akind(hand):
    value_counts = Counter(values_list(hand))
    return any(count == 3 for count in value_counts.values())

def rank(hand):
    if royal_flush(hand):
        return 6
    if straight_flush(hand):
        return 5
    if flush(hand):
        return 3
    if full_house(hand):
        return 4
    if three_of_akind(hand):
        return 2
    return 1

string = input("Enter card hand: ")

hand = list(string.split())

print(rank(hand))





