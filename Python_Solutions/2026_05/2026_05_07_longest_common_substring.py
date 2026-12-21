def get_longest_substring(s):
    substrings = {}

    for i in range(1, len(s) + 1):
        for j in range(len(s) + 1 - i):
            substring = s[j:j+i]

            substrings[substring] = substrings.get(substring, 0) + 1

    return next(substr for substr, count in sorted(substrings.items(), key=lambda substr: -len(substr[0])) if count > 1)

# print(get_longest_substring("abracadabra"))
# print(get_longest_substring("hello world hello"))
# print(get_longest_substring("mississippi"))
# print(get_longest_substring("ha ha ha ha ha ha ha"))
# print(get_longest_substring("the quick brown fox jumped over the lazy dog that the quick brown fox jumped over"))