#! Link: https://leetcode.ca/all/759.html

from dataclasses import dataclass


@dataclass
class Interval:
    start: int
    end: int


def employee_free_time(schedule: list[list[Interval]]) -> list[Interval]:
    # Step 1: Flatten the schedule into a single list
    all_intervals = [interval for emp in schedule for interval in emp]

    # Step 2: Sort intervals based on start time
    all_intervals.sort(key=lambda a: a.start)

    prev = all_intervals[0]
    merged = [prev]

    # Step 3: Merge overlapping intervals
    for interval in all_intervals:
        if prev.end >= interval.start:
            prev.end = max(prev.end, interval.end)
        else:
            prev = interval
            merged.append(prev)

    # Step 4: Find gaps between merged intervals (free time)
    free_time = []
    for i in range(1, len(merged)):
        free_time.append(Interval(merged[i - 1].end, merged[i].start))

    return free_time


if __name__ == "__main__":
    # Example input
    schedule = [
        [Interval(1, 3), Interval(6, 7)],
        [Interval(2, 4)],
        [Interval(8, 9), Interval(12, 14)],
    ]

    free_time = employee_free_time(schedule)

    # Print output
    print("Employee Free Time:")
    for interval in free_time:
        print(f"[{interval.start}, {interval.end}]")
