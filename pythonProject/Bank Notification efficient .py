def activityNotifications(expenditure, d):
    def find_median(counts, d):
        count = 0
        median1 = None
        median2 = None

        if d % 2 == 1:
            # Odd window size, find the middle element
            median_pos = d // 2
            for i in range(len(counts)):
                count += counts[i]
                if count > median_pos:
                    return i
        else:
            # Even window size, find the average of two middle elements
            median_pos1 = d // 2 - 1
            median_pos2 = d // 2
            for i in range(len(counts)):
                count += counts[i]
                if median1 is None and count > median_pos1:
                    median1 = i
                if count > median_pos2:
                    median2 = i
                    return (median1 + median2) / 2

    notifications = 0
    counts = [0] * 201  # Given constraint: 0 <= expenditure[i] <= 200

    for i in range(d):
        counts[expenditure[i]] += 1

    for i in range(d, len(expenditure)):
        median = find_median(counts, d)
        if expenditure[i] >= 2 * median:
            notifications += 1

        # Update counts for the sliding window
        counts[expenditure[i - d]] -= 1
        counts[expenditure[i]] += 1

    return notifications

