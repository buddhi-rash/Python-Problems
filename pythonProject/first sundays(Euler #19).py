import calendar

t = int(input())
for _ in range(t):

    starting_year = list(map(int, input().split()))
    ending_year = list(map(int, input().split()))

    year, month, date = starting_year[0], starting_year[1], starting_year[2]

    count = 0

    while True:
        if date != 1:
            if month == 12:
                month = 1
                year += 1

            else:
                month += 1

        if calendar.weekday(year, month, 1) == 6:
            count += 1

        if year == ending_year[0] and month == ending_year[1]:
            break

        month += 1

        if month == 13:
            month = 1
            year += 1

        date = 1

    print(count)