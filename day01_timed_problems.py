"""Day 1 close-out: 3 timed problems (15 minutes each, timer visible).

Run after each problem:  python day01_timed_problems.py
It checks all three; failures just mean "not done yet".
Write the time/space complexity in the comment under each function.
Stuck at 15 minutes? Note where, move on. That is data, not failure.
"""


def two_sum(nums, target):
    """Return indices [i, j] (i < j) of the two numbers that add to target.
    Exactly one solution exists. Hint: one pass, dict of value -> index.
    Example: two_sum([2, 7, 11, 15], 9) == [0, 1]
    """
    dict1 = {}
    for i , value in enumerate(nums):
        compliment = target - value
        if compliment in dict1:
            return [dict1[compliment],i]
        dict1[value]=i
    return []

    # Time: O(n)   Space: O(n)   -- fill in, and say out loud why.


def is_anagram(s, t):
    """Return True if t is an anagram of s (same letters, same counts).
    Hint: count letters in a dict, then compare.
    Example: is_anagram("anagram", "nagaram") == True
             is_anagram("rat", "car") == False
    """
    dict1 = {}
    dict2 = {}
    for w in s:
        dict1[w] = dict1.get(w,0) + 1
    for w in t:
        dict2[w] = dict2.get(w,0) + 1
    if dict1 == dict2:
        return True
    return False

    # Time: O(n)   Space: O(1)   -- fill in.


def max_profit(prices):
    """Best profit from one buy then one later sell; 0 if no profit possible.
    Hint: one pass, track the lowest price so far.
    Example: max_profit([7, 1, 5, 3, 6, 4]) == 5
             max_profit([7, 6, 4, 3, 1]) == 0
    """

    bestprofit = 0
    lowest = float('inf')
    for item in prices:
        if item < lowest:
            lowest = item
        profit = item - lowest 
        if profit > bestprofit:
            bestprofit = profit
    return bestprofit


    # Time: O(n)   Space: O(1)   -- fill in.


if __name__ == "__main__":
    checks = [
        ("two_sum", lambda: two_sum([2, 7, 11, 15], 9) == [0, 1]),
        ("two_sum", lambda: two_sum([3, 2, 4], 6) == [1, 2]),
        ("is_anagram", lambda: is_anagram("anagram", "nagaram") is True),
        ("is_anagram", lambda: is_anagram("rat", "car") is False),
        ("is_anagram", lambda: is_anagram("a", "ab") is False),
        ("max_profit", lambda: max_profit([7, 1, 5, 3, 6, 4]) == 5),
        ("max_profit", lambda: max_profit([7, 6, 4, 3, 1]) == 0),
        ("max_profit", lambda: max_profit([1]) == 0),
    ]
    passed = 0
    for name, check in checks:
        try:
            ok = check()
        except NotImplementedError:
            ok = False
        print(f"{name}: {'PASS' if ok else 'not yet'}")
        passed += ok
    print(f"\n{passed}/{len(checks)} checks passing")
    if passed == len(checks):
        print("All 3 problems done. Commit this file, then notes-day01.md.")
