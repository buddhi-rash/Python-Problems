import statistics


def activityNotifications(expenditure, d):
    # Write your code here
    arr = expenditure

    tracking_list = arr[:d]
    l, r = 0, d
    notification_count = 0

    while r < len(arr):
        med = statistics.median(tracking_list)
        if arr[r] >= 2 * med:
            notification_count += 1
        tracking_list.remove(arr[l])
        tracking_list.append(arr[r])
        l += 1
        r += 1

    return notification_count




first_multiple_input = input().rstrip().split()

n = int(first_multiple_input[0])

d = int(first_multiple_input[1])

expenditure = list(map(int, input().rstrip().split()))

result = activityNotifications(expenditure, d)

