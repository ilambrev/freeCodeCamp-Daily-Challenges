from collections import Counter


def five_dice(dice):
    groups = Counter(dice)
    length = len(groups)
    sequence = "".join(str(num) for num in sorted(dice))
    sequences_of_five = ["12345", "23456"]
    sequences_of_four = ["1234", "2345", "3456"]

    if length == 1:
        return "five of a kind"
    elif length == 2 and sum(1 for v in groups.values() if v == 4) == 1:
        return "four of a kind"
    elif length == 2 and sum(1 for v in groups.values() if v == 3) == 1:
        return "full house"
    elif sum(1 for v in groups.values() if v == 3) == 1:
        return "three of a kind"
    elif sum(1 for v in groups.values() if v == 2) == 2:
        return "two pair"
    elif sum(1 for v in groups.values() if v == 2) == 1:
        return "pair"
    elif sum(1 for seq in sequences_of_five if seq in sequence) == 1:
        return "large straight"
    elif sum(1 for seq in sequences_of_four if seq in sequence) == 1:
        return "small straight"
    else:
        return "no pair"

# print(five_dice([1, 1, 1, 1, 1]))
# print(five_dice([5, 5, 5, 6, 5]))
# print(five_dice([2, 5, 6, 4, 3]))
# print(five_dice([4, 3, 3, 3, 1]))
# print(five_dice([4, 6, 2, 6, 5]))
# print(five_dice([1, 4, 5, 6, 2]))
# print(five_dice([1, 3, 4, 6, 2]))
# print(five_dice([2, 2, 5, 2, 5]))
# print(five_dice([6, 4, 5, 6, 4]))