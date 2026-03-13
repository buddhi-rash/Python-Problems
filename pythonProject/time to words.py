def timeInWords(h, m):
    # Write your code here
    minutes = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
               10: "ten", 11: "eleven", 12: "twelve"}
    teens = {10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen", 16: "sixteen",
             17: "seventeen", 18: "eighteen", 19: "nineteen"}
    ten_minutes = {2: "twenty", 3: "thirty", 4: "fourty", 5: "fifty"}

    if m == 00:
        return f"{minutes[h]} o' clock"
    elif m <= 30:
        if m == 1:
            return f"one minute past {minutes[h]}"
        if m == 15:
            return f"quarter past {minutes[h]}"
        if m == 30:
            return f"half past {minutes[h]}"
        a, b = m // 10, m % 10
        if a == 0:
            return f"{minutes[b]} minutes past {minutes[h]}"
        elif a == 1:
            return f"{teens[m]} minutes past {minutes[h]}"
        elif b == 0:
            return f"{ten_minutes[a]} minutes past {minutes[h]}"
        else:
            return f"{ten_minutes[a]} {minutes[b]} minutes past {minutes[h]}"
    else:
        m = 60 - m
        h += 1
        if m == 15:
            return f"quarter to {minutes[h]}"
        a, b = m // 10, m % 10
        if a == 0:
            return f"{minutes[b]} minutes to {minutes[h]}"
        elif a == 1:
            return f"{teens[m]} minutes to {minutes[h]}"
        elif b == 0:
            return f"{ten_minutes[a]} minutes to {minutes[h]}"
        else:
            return f"{ten_minutes[a]} {minutes[b]} minutes to {minutes[h]}"