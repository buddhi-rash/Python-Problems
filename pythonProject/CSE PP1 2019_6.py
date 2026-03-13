dealer = list(input().split())
player = list(input().split())

def cal_sum(cards):
    total = 0
    for card in cards:
        if card[1] == "A":
            total += 11
        elif cards[1] in ["10","Q","J","K"]:
            total += 10
        else:
            total += int(card[1])
    return total

if cal_sum(player) >= 21:
    print("Won")

elif cal_sum(dealer) >= 21:
    print("Lost")

elif cal_sum(player) > cal_sum(dealer):
    print("Won")

elif cal_sum(player) == cal_sum(dealer):
    print("Hit")

else:
    print("Lost")