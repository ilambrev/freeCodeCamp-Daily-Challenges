# 2026.07.01 Challenge - Lucky Number

My solution -> *[2026_07_01_lucky_number](2026_07_01_lucky_number.py)*

## **_Task condition:_**

Given a string of a person's first and last name, calculate their lucky number using the following rules:

- First and last names are separated by a space
- Find the vowel and consonant count for each name
- Multiply the smaller vowel and consonant counts by each other and then by the length of the smaller name
- Do the same for the two larger counts and the larger name
- Subtract the smaller value from the larger one to get their lucky number

If the final value is zero (`0`), return `13`.

### **_Examples_**

```
Input: get_lucky_number("John Doe") => Output: 21

Input: get_lucky_number("Olivia Lewis") => Output: 52

Input: get_lucky_number("James Wilson") => Output: 18

Input: get_lucky_number("Elizabeth Hernandez") => Output: 81

Input: get_lucky_number("Mike Walker") => Output: 32

Input: get_lucky_number("Chloe Perez") => Output: 13
```
#

<br />

# 2026.07.02 Challenge - Max Profit

My solution -> *[2026_07_02_max_profit](2026_07_02_max_profit.py)*

## **_Task condition:_**

Given an array of daily stock prices and a budget (in dollars), calculate the maximum profit you could make by buying and selling the stock over the given period.

- You may only sell after you buy.
- You can only buy whole shares.
- Return the maximum possible profit as a string, rounded down to the nearest cent and formatted to two decimal places.

### **_Examples_**

```
Input: get_max_profit([5, 6], 50) => Output: "10.00"

Input: get_max_profit([8, 2, 5, 10], 20) => Output: "80.00"

Input: get_max_profit([4, 5, 3, 6], 20) => Output: "18.00"

Input: get_max_profit([54.40, 51.22, 53.99, 50.28, 53.01, 52.84], 200) => Output: "8.31"

Input: get_max_profit([15.38, 15.01, 14.99, 14.62, 14.28], 80) => Output: "0.00"

Input: get_max_profit([121.45, 126.82, 122.91, 124.65, 128.83, 128.83, 127.33], 1230.25) => Output: "73.80"
```
#

<br />

# 2026.07.03 Challenge - Database Migration

My solution -> *[2026_07_03_database_migration](2026_07_03_database_migration.py)*

## **_Task condition:_**

Given two database objects, return the second object with any missing properties from the first filled in.

- Fields that already exist in the record should not be overwritten.

### **_Examples_**

```
Input: migrate_record({ "username": "", "posts": 0 }, { "verified": True }) => Output: { "username": "", "posts": 0, "verified": True }

Input: migrate_record({ "username": "", "posts": 0 }, { "username": "camper", "posts": 5 }) => Output: { "username": "camper", "posts": 5 }

Input: migrate_record({ "username": "", "posts": 0, "verified": False }, { "username": "camper" }) => Output: { "username": "camper", "posts": 0, "verified": False }

Input: migrate_record({ "username": "", "posts": 0 }, { "username": "camper", "role": "admin" }) => Output: { "username": "camper", "role": "admin", "posts": 0 }

Input: migrate_record({ "username": "", "email": "", "posts": 0, "verified": False, "role": "user", "banned": False }, { "username": "camper", "email": "camper@freecodecamp.org", "role": "admin" }) => Output: { "username": "camper", "email": "camper@freecodecamp.org", "role": "admin", "posts": 0, "verified": False, "banned": False }
```
#

<br />

# 2026.07.04 Challenge - Kaprekar's Routine

My solution -> *[2026_07_04_kaprekars_routine](2026_07_04_kaprekars_routine.py)*

## **_Task condition:_**

Given a `4-digit` number, return the number of times you need to apply Kaprekar's routine until reaching `6174`.

Kaprekar's routine works as follows:

- Arrange the digits in descending order to form the largest number
- Arrange the digits in ascending order to form the smallest number (pad with leading zeros if necessary)
- Subtract the smaller from the larger
- Repeat with the new number

### **_Examples_**

```
Input: kaprekar(1234) => Output: 3

Input: kaprekar(2025) => Output: 6

Input: kaprekar(7173) => Output: 4

Input: kaprekar(3164) => Output: 7

Input: kaprekar(8082) => Output: 2
```
#

<br />

# 2026.07.06 Challenge - lowercase words

My solution -> *[2026_07_06_lowercase_words](2026_07_06_lowercase_words.py)*

## **_Task condition:_**

Given a string, return only the words that are entirely lowercase, in their original order and with a space between each word.

### **_Examples_**

```
Input: get_lowercase_words("hello GOOD world") => Output: "hello world"

Input: get_lowercase_words("these are all lowercase") => Output: "these are all lowercase"

Input: get_lowercase_words("less is NoT more") => Output: "less is more"

Input: get_lowercase_words("DonT eat pizza every OTHER day") => Output: "eat pizza every day"

Input: get_lowercase_words("the Super quick AND snEaky brown fox Leapt anD jumped over aNd AROUND the lazy SloW dog") => Output: "the quick brown fox jumped over the lazy dog"
```
#

<br />

# 2026.07.07 Challenge - Nearest Multiple

My solution -> *[2026_07_07_nearest_multiple](2026_07_07_nearest_multiple.py)*

## **_Task condition:_**

Given two integers, round the first to the nearest multiple of the second.

### **_Examples_**

```
Input: round_to_nearest_multiple(5, 3) => Output: 6

Input: round_to_nearest_multiple(17, 4) => Output: 16

Input: round_to_nearest_multiple(43, 5) => Output: 45

Input: round_to_nearest_multiple(38, 11) => Output: 33

Input: round_to_nearest_multiple(93, 12) => Output: 96
```
#

<br />

# 2026.07.08 Challenge - Issue Triage

My solution -> *[2026_07_08_issue_triage](2026_07_08_issue_triage.py)*

## **_Task condition:_**

Given a number of milliseconds since the last post on an issue, and the last message posted on the issue, determine what you should do with the issue according to these rules:

- If the last message is `less than 7 days` ago, return `"leave it"`
- If the last message is `7 or more days` ago and its content contains `"bump"` (case-insensitive), return `"close it"`
- Otherwise, return `"bump it"`

### **_Examples_**

```
Input: triage_issue(86400000, "Lets fix it") => Output: "leave it"

Input: triage_issue(1209600000, "still waiting") => Output: "bump it"

Input: triage_issue(864000000, "bump") => Output: "close it"

Input: triage_issue(604800000, "Do we still want this?") => Output: "bump it"

Input: triage_issue(604800000, "Bumping this") => Output: "close it"

Input: triage_issue(345600000, "I'll make a PR") => Output: "leave it"
```
#

<br />

# 2026.07.09 Challenge - Issue Triage 2

My solution -> *[2026_07_09_issue_triage_2](2026_07_09_issue_triage_2.py)*

## **_Task condition:_**

Given an issue title and an array of current labels, return an updated array of labels based on the following rules:

If the issue doesn't have any labels, add:

- `"bug"` and `"needs triage"` if the title contains `"error"` or `"bug"`
- `"enhancement"` and `"discussing"` if the title contains `"feature"` or `"add"`

Otherwise, if the given labels contain:

- `"needs triage"` and the title contains `"simple"` or `"easy"`, remove `"needs triage"` and add `"good first issue"`
- `"discussing"` and the title contains `"planned"` or `"next"`, remove `"discussing"` and add `"on the roadmap"`
- Otherwise, if `"needs triage"` or `"discussing"` is present, remove it and add `"help wanted"`

If the title contains:

- `"security"`, add a `"critical"` label

### **_Examples_**

```
Input: triage_issue("app crashes with error", []) => Output: ["bug", "needs triage"]

Input: triage_issue("app crashes with error", ["bug", "needs triage"]) => Output: ["bug", "help wanted"]

Input: triage_issue("add dark mode", []) => Output: ["enhancement", "discussing"]

Input: triage_issue("add dark mode", ["enhancement", "discussing"]) => Output: ["enhancement", "help wanted"]

Input: triage_issue("xss security bug", []) => Output: ["bug", "needs triage", "critical"]

Input: triage_issue("security vulnerability in auth", []) => Output: ["critical"]

Input: triage_issue("easy a11y fix", ["bug", "needs triage"]) => Output: ["bug", "good first issue"]

Input: triage_issue("planned api migration", ["enhancement", "discussing"]) => Output: ["enhancement", "on the roadmap"]

Input: triage_issue("improve security", ["enhancement", "discussing"]) => Output: ["enhancement", "help wanted", "critical"]
```
#

<br />

# 2026.07.11 Challenge - Five Dice

My solution -> *[2026_07_11_five_dice](2026_07_11_five_dice.py)*

## **_Task condition:_**

Given an array of five dice with values `1-6`, return the best possible hand.

Here are the hands ranked lowest to highest:

| Hand              | Description                       |
| :---------------: | :-------------------------------: |
| "no pair"         | No pair or better                 |
| "pair"            | Two dice with the same value      |
| "two pair"        | Two different pairs               |
| "three of a kind" | Three dice with the same value    |
| "small straight"  | Four consecutive values           |
| "large straight"  | Five consecutive values           |
| "full house"      | Three of a kind and a pair        |
| "four of a kind"  | Four dice with the same value     |
| "five of a kind"  | All five dice with the same value |

### **_Examples_**

```
Input: five_dice([1, 1, 1, 1, 1]) => Output: "five of a kind"

Input: five_dice([5, 5, 5, 6, 5]) => Output: "four of a kind"

Input: five_dice([2, 5, 6, 4, 3]) => Output: "large straight"

Input: five_dice([4, 3, 3, 3, 1]) => Output: "three of a kind"

Input: five_dice([4, 6, 2, 6, 5]) => Output: "pair"

Input: five_dice([1, 4, 5, 6, 2]) => Output: "no pair"

Input: five_dice([1, 3, 4, 6, 2]) => Output: "small straight"

Input: five_dice([2, 2, 5, 2, 5]) => Output: "full house"

Input: five_dice([6, 4, 5, 6, 4]) => Output: "two pair"
```
#

<br />

# 2026.07.12 Challenge - Horoscope Match

My solution -> *[2026_07_12_horoscope_match](2026_07_12_horoscope_match.py)*

## **_Task condition:_**

Given two star sign strings, return their compatibility percentage.

The signs are arranged in a wheel of `12` positions in this order: `"Aries"`, `"Taurus"`, `"Gemini"`, `"Cancer"`, `"Leo"`, `"Virgo"`, `"Libra"`, `"Scorpio"`, `"Sagittarius"`, `"Capricorn"`, `"Aquarius"`, `"Pisces"`, wrapping back to `"Aries"` after `"Pisces"`. Find the shortest distance between the two signs and return the compatibility:

| Distance | Compatibility |
| :------: | :-----------: |
| 0        | `"100%"`      |
| 1        | `"40%"`       |
| 2        | `"80%"`       |
| 3        | `"30%"`       |
| 4        | `"90%"`       |
| 5        | `"20%"`       |
| 6        | `"50%"`       |

### **_Examples_**

```
Input: horoscope_match("Libra", "Sagittarius") => Output: "80%"

Input: horoscope_match("Gemini", "Scorpio") => Output: "20%"

Input: horoscope_match("Pisces", "Aries") => Output: "40%"

Input: horoscope_match("Capricorn", "Cancer") => Output: "50%"

Input: horoscope_match("Aquarius", "Aquarius") => Output: "100%"

Input: horoscope_match("Virgo", "Taurus") => Output: "90%"

Input: horoscope_match("Leo", "Scorpio") => Output: "30%"
```
#

<br />

# 2026.07.13 Challenge - Tally Counter

My solution -> *[2026_07_13_tally_counter](2026_07_13_tally_counter.py)*

## **_Task condition:_**

Given a string of tally marks, return the total count represented.

- Each pipe `"|"` represents one count.
- Every fifth mark is represented as a forward slash `"/"`, completing a group of five (`"||||/"`).
- Groups are separated by a space.

### **_Examples_**

```
Input: get_tally_count("||||") => Output: 4

Input: get_tally_count("||||/") => Output: 5

Input: get_tally_count("||||/ |||") => Output: 8

Input: get_tally_count("||||/ ||||/ ||||/ ||") => Output: 17

Input: get_tally_count("||||/ ||||/ ||||/ ||||/ ||||/ ||||/ ||||/ ||||/ |") => Output: 41
```
#

<br />

# 2026.07.14 Challenge - Pet Age Calculator

My solution -> *[2026_07_14_pet_age_calculator](2026_07_14_pet_age_calculator.py)*

## **_Task condition:_**

Given a pet type and age in human years, return the equivalent age in pet years using the following conversion table:

| Pet           | Multiplier |
| :-----------: | :--------: |
| `"dog"`       | 7          |
|`"cat"`        | 6          |
|`"rabbit"`     | 8          |
|`"hamster"`    | 30         |
|`"guinea pig"` | 12         |
|`"goldfish"`   | 6          |
|`"bird"`       | 5          |

### **_Examples_**

```
Input: pet_years("dog", 5) => Output: 35

Input: pet_years("cat", 9) => Output: 54

Input: pet_years("rabbit", 3) => Output: 24

Input: pet_years("hamster", 4) => Output: 120

Input: pet_years("guinea pig", 5) => Output: 60

Input: pet_years("goldfish", 2) => Output: 12

Input: pet_years("bird", 1) => Output: 5
```
#

<br />

# 2026.07.15 Challenge - Array Chunks

My solution -> *[2026_07_15_array_chunks](2026_07_15_array_chunks.py)*

## **_Task condition:_**

Given an array and a chunk size, return the array split into sub-arrays of that size.

- The last chunk may be smaller if the array doesn't divide evenly.

### **_Examples_**

```
Input: chunk_array([1, 2, 3, 4, 5, 6], 3) => Output: [[1, 2, 3], [4, 5, 6]]

Input: chunk_array([1, "two", 3, "four", 5, "six", 7, "eight"], 2) => Output: [[1, "two"], [3, "four"], [5, "six"], [7, "eight"]]

Input: chunk_array([1, 2, 3, 4, 5], 3) => Output: [[1, 2, 3], [4, 5]]

Input: chunk_array(["a", "b", "c", "d", "e"], 1) => Output: [["a"], ["b"], ["c"], ["d"], ["e"]]

Input: chunk_array([1, 2, 3], 5) => Output: [[1, 2, 3]]
```
#

<br />

# 2026.07.16 Challenge - Pig Latin Converter

My solution -> *[2026_07_16_pig_latin_converter](2026_07_16_pig_latin_converter.py)*

## **_Task condition:_**

Given a string, convert it to Pig Latin using the following rules:

- If a word begins with a vowel (`"a"`, `"e"`, `"i"`, `"o"`, or `"u"`), add `"way"` to the end. For example, `"universe"` converts to `"universeway"`.
- If a word begins with one or more consonants, move them to the end and add `"ay"`. For example, `"hello"` converts to `"ellohay"`.
- Preserve the case of the first letter. For example, `"Hello"` converts to `"Ellohay"`.

### **_Examples_**

```
Input: pig_latin("universe") => Output: "universeway"

Input: pig_latin("hello") => Output: "ellohay"

Input: pig_latin("hello universe") => Output: "ellohay universeway"

Input: pig_latin("Hello universe") => Output: "Ellohay universeway"

Input: pig_latin("Pig Latin is fun") => Output: "Igpay Atinlay isway unfay"

Input: pig_latin("The quick brown fox jumped over the lazy dog") => Output: "Ethay uickqay ownbray oxfay umpedjay overway ethay azylay ogday"
```
#

<br />

# 2026.07.18 Challenge - Dice Odds

My solution -> *[2026_07_18_dice_odds](2026_07_18_dice_odds.py)*

## **_Task condition:_**

Given a number of six-sided dice to roll and a target sum, return the odds of rolling that sum as a string in the format `"1 in X"`.

- The number of dice will be between `1` and `6`.
- The target sum is always achievable with the given number of dice.
- Round `"X"` to the nearest whole number.

### **_Examples_**

```
Input: get_odds(1, 5) => Output: "1 in 6"

Input: get_odds(2, 4) => Output: "1 in 12"

Input: get_odds(3, 10) => Output: "1 in 8"

Input: get_odds(4, 7) => Output: "1 in 65"

Input: get_odds(5, 26) => Output: "1 in 111"

Input: get_odds(6, 35) => Output: "1 in 7776"
```
#

<br />

# 2026.07.19 Challenge - Elevator Stops

My solution -> *[2026_07_19_elevator_stops](2026_07_19_elevator_stops.py)*

## **_Task condition:_**

Given a number for the current floor of an elevator and an array of requested floors, return an array of the order the elevator should visit them to minimize number of floors traveled.

- If tied, go up first
- Floors with a request must be visited when the elevator first passes them

### **_Examples_**

```
Input: elevator_stops(5, [2, 8, 3, 9]) => Output: [3, 2, 8, 9]

Input: elevator_stops(6, [2, 10, 8, 3, 1, 9]) => Output: [8, 9, 10, 3, 2, 1]

Input: elevator_stops(1, [4, 8, 3, 6, 9]) => Output: [3, 4, 6, 8, 9]

Input: elevator_stops(12, [6, 10, 7, 3, 1, 4]) => Output: [10, 7, 6, 4, 3, 1]

Input: elevator_stops(11, [2, 8, 23, 5, 12, 10, 6, 9, 19]) => Output: [10, 9, 8, 6, 5, 2, 12, 19, 23]
```
#

<br />

# 2026.07.20 Challenge - Golden Ratio

My solution -> *[2026_07_20_golden_ratio](2026_07_20_golden_ratio.py)*

## **_Task condition:_**

Given two numbers, determine if their ratio approximates the golden ratio.

- Use a golden ratio of `1.618`
- Allow a tolerance of `0.01`

### **_Examples_**

```
Input: is_golden_ratio(21, 34) => Output: True

Input: is_golden_ratio(15, 20) => Output: False

Input: is_golden_ratio(8, 13) => Output: True

Input: is_golden_ratio(10, 16) => Output: False

Input: is_golden_ratio(1618, 1000) => Output: True

Input: is_golden_ratio(88, 55) => Output: False
```
#

<br />

# 2026.07.21 Challenge - Word Blender

My solution -> *[2026_07_21_word_blender](2026_07_21_word_blender.py)*

## **_Task condition:_**

Given two words, return a new word by combining the first half of the first word with the second half of the second word.

- For odd-length words, the first half is the shorter half.

### **_Examples_**

```
Input: blend_words("turtle", "toucan") => Output: "turcan"

Input: blend_words("chipmunk", "flamingo") => Output: "chipingo"

Input: blend_words("falcon", "pelican") => Output: "falican"

Input: blend_words("hyena", "iguana") => Output: "hyana"

Input: blend_words("scorpion", "gorilla") => Output: "scorilla"

Input: blend_words("platypus", "wolverine") => Output: "platerine"
```
#

<br />

# 2026.07.22 Challenge - Piggy Bank

My solution -> *[2026_07_22_piggy_bank](2026_07_22_piggy_bank.py)*

## **_Task condition:_**

Given an object representing a piggy bank, return the total value as a string formatted as `"$D.CC"`.

The object may contain any of the following:

| Coin       | Value |
| :--------: | :---: | 
| `pennies`  | $0.01 |
| `nickels`  | $0.05 |
| `dimes`    | $0.10 |
| `quarters` | $0.25 |

### **_Examples_**

```
Input: piggy_bank({"pennies": 3, "nickels": 5, "dimes": 2, "quarters": 6}) => Output: "$1.98"

Input: piggy_bank({"pennies": 1, "nickels": 1, "dimes": 1, "quarters": 1}) => Output: "$0.41"

Input: piggy_bank({"nickels": 8, "dimes": 6, "quarters": 5}) => Output: "$2.25"

Input: piggy_bank({}) => Output: "$0.00"

Input: piggy_bank({"pennies": 146, "nickels": 11, "dimes": 0, "quarters": 19}) => Output: "$6.76"
```
#

<br />

# 2026.07.23 Challenge - Game Theory

My solution -> *[2026_07_23_game_theory](2026_07_23_game_theory.py)*

## **_Task condition:_**

Given two equal length strings representing two players' strategies for a game, return the scores as an array `[player1, player2]`.

- The given strings will only contain one of two letters: `"C"` (cooperate) or `"D"` (defect).

- Each character represents one round, scored as follows:
    - If both players cooperate, each scores `3`.
    - If both players defect, each scores `1`.
    - If one player defects and the other cooperates, the defector scores `5` and the cooperator scores `0`.

### **_Examples_**

```
Input: play_game("CCCC", "CCCC") => Output: [12, 12]

Input: play_game("DDDD", "DDDD") => Output: [4, 4]

Input: play_game("CCDD", "CDDD") => Output: [5, 10]

Input: play_game("CCCDCDCCCDDC", "CCDDCDCDDCCD") => Output: [24, 34]

Input: play_game("DDCCDDDDCDDCDDDCDD", "CCDCCCDCCCDCCCCDCC") => Output: [66, 21]
```
#

<br />

# 2026.07.24 Challenge - Loan Calculator

My solution -> *[2026_07_24_loan_calculator](2026_07_24_loan_calculator.py)*

## **_Task condition:_**

Given a loan amount, annual interest rate percentage, and fixed monthly payment, return an array of remaining balances after each monthly payment until the loan is paid off.

- Each month, interest is calculated on the remaining balance using the monthly interest rate: `(annual rate / 100) / 12`, then the monthly payment is subtracted.
- Return each remaining balance rounded to the nearest dollar.
- Include the loan amount in the returned array. The first element in the array will always be the loan amount, and the last element of the array will always be `0`.

### **_Examples_**

```
Input: get_loan_schedule(1000, 0, 200) => Output: [1000, 800, 600, 400, 200, 0]

Input: get_loan_schedule(1000, 5, 200) => Output: [1000, 804, 608, 410, 212, 13, 0]

Input: get_loan_schedule(10, 50, 1) => Output: [10, 9, 9, 8, 8, 7, 6, 5, 5, 4, 3, 2, 1, 0, 0]

Input: get_loan_schedule(5500, 8, 400) => Output: [5500, 5137, 4771, 4403, 4032, 3659, 3283, 2905, 2525, 2141, 1756, 1367, 977, 583, 187, 0]

Input: get_loan_schedule(50000, 5.2, 1650) => Output: [50000, 48567, 47127, 45681, 44229, 42771, 41306, 39835, 38358, 36874, 35384, 33887, 32384, 30874, 29358, 27835, 26306, 24770, 23227, 21678, 20122, 18559, 16990, 15413, 13830, 12240, 10643, 9039, 7428, 5810, 4186, 2554, 915, 0]
```
#

<br />

# 2026.07.25 Challenge - Cell Signal

My solution -> *[2026_07_25_cell_signal](2026_07_25_cell_signal.py)*

## **_Task condition:_**

Given a grid containing three cell tower readings, determine the location of the phone.

- Each cell in the grid is either `0` (no tower) or a positive integer representing the number of cells to the phone, measured in a straight line: horizontal, vertical, or diagonal.
- Return the `[row, col]` of the cell that is the correct number of cells from all three towers.
- There is always exactly one solution.

### **_Examples_**

```
Input: find_signal([[0, 0, 1], [0, 1, 0], [0, 0, 1]]) => Output: [1, 2]

Input: find_signal([[0, 2, 0], [1, 0, 0], [0, 0, 1]]) => Output: [2, 1]

Input: find_signal([[0, 0, 2, 0], [0, 0, 0, 0], [2, 0, 0, 0], [0, 0, 0, 1]]) => Output: [2, 2]

Input: find_signal([[0, 3, 0, 0, 0], [0, 0, 0, 0, 2], [0, 0, 0, 0, 0], [4, 0, 0, 0, 0], [0, 0, 0, 0, 0]]) => Output: [3, 4]

Input: find_signal([[3, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 2, 0, 0, 0, 2]]) => Output: [3, 3]
```
#

<br />

# 2026.07.26 Challenge - Letter Distance

My solution -> *[2026_07_26_letter_distance](2026_07_26_letter_distance.py)*

## **_Task condition:_**

Given two strings of equal length, return the sum of the shortest distances between each pair of characters.

- The input will only contain lowercase letters
- The alphabet is treated as a circle, so the distance between `a` and `z` is `1`.

### **_Examples_**

```
Input: letter_distance("abc", "bcd") => Output: 3

Input: letter_distance("abc", "xyz") => Output: 9

Input: letter_distance("encrypt", "decrypt") => Output: 10

Input: letter_distance("algorithm", "codeblock") => Output: 43

Input: letter_distance("lobster", "penguin") => Output: 47

Input: letter_distance("alligator", "crocodile") => Output: 55
```
#

<br />

# 2026.07.27 Challenge - Pronic Number

My solution -> *[2026_07_27_pronic_number](2026_07_27_pronic_number.py)*

## **_Task condition:_**

Given a number, determine whether it is a pronic number.

A pronic number is the product of two consecutive integers. For example, `6` is pronic because `2 * 3 = 6`.

### **_Examples_**

```
Input: is_pronic(6) => Output: True

Input: is_pronic(15) => Output: False

Input: is_pronic(12) => Output: True

Input: is_pronic(132) => Output: True

Input: is_pronic(80) => Output: False

Input: is_pronic(0) => Output: True
```
#

<br />

# 2026.07.28 Challenge - Contrast Rating 1

My solution -> *[2026_07_28_contrast_rating_1](2026_07_28_contrast_rating_1.py)*

## **_Task condition:_**

Given a contrast ratio and a boolean indicating whether the text is large, return the WCAG rating using the following table:

| Rating   | Normal Text | Large Text |
| :------: | :---------: | :--------: |
| `"AAA"`  | 7.0+        | 4.5+       |
| `"AA"`   | 4.5+        | 3.0+       |
| `"Fail"` | below 4.5   | below 3.0  |

### **_Examples_**

```
Input: get_contrast_rating("7.5", False) => Output: "AAA"

Input: get_contrast_rating("4.8", False) => Output: "AA"

Input: get_contrast_rating("4.2", False) => Output: "Fail"

Input: get_contrast_rating("4.5", True) => Output: "AAA"

Input: get_contrast_rating("3.0", True) => Output: "AA"

Input: get_contrast_rating("2.7", False) => Output: "Fail"
```
#

<br />

# 2026.07.29 Challenge - Contrast Rating 2

My solution -> *[2026_07_29_contrast_rating_2](2026_07_29_contrast_rating_2.py)*

## **_Task condition:_**

Given two relative luminance values and a boolean indicating whether the text is large, return the WCAG contrast rating using the following method:

Calculate the contrast ratio by adding 0.05 to each luminance value, then dividing the lighter one by the darker one. The lighter one will always be the first argument.

Return the rating based on the contrast ratio using the following table:

| Rating   | Normal Text | Large Text |
| :------: | :---------: | :--------: |
| `"AAA"`  | 7.0+        | 4.5+       |
| `"AA"`   | 4.5+        | 3.0+       |
| `"Fail"` | below 4.5   | below 3.0  |

### **_Examples_**

```
Input: get_contrast_rating(1.0, 0.0, False) => Output: "AAA"

Input: get_contrast_rating(0.9015, 0.1364, False) => Output: "AA"

Input: get_contrast_rating(0.8965, 0.1628, False) => Output: "Fail"

Input: get_contrast_rating(0.7469, 0.0957, True) => Output: "AAA"

Input: get_contrast_rating(0.7489, 0.2018, True) => Output: "AA"

Input: get_contrast_rating(0.6571, 0.1974, True) => Output: "Fail"
```
#

<br />

# 2026.07.30 Challenge - Contrast Rating 3

My solution -> *[2026_07_30_contrast_rating_3](2026_07_30_contrast_rating_3.py)*

## **_Task condition:_**

Given two arrays representing RGB values and a boolean indicating whether the text is large, return the WCAG contrast rating using the following method:

First, convert each RGB value to relative luminance:

- Divide each channel `[R, G, B]` by `255` to get a value between `0` and `1`
- Apply the gamma correction formula to each channel:
    - If the channel value is less than or equal to `0.04045`: `channel / 12.92`
    - Otherwise: `((channel + 0.055) / 1.055) ^ 2.4`
- Calculate luminance: `0.2126 * R + 0.7152 * G + 0.0722 * B`

Then, calculate the contrast ratio by adding `0.05` to each luminance value, then dividing the lighter one by the darker one. The lighter one will always be the first argument.

Return the rating based on the contrast ratio using the following table:

| Rating   | Normal Text | Large Text |
| :------: | :---------: | :--------: |
| `"AAA"`  | 7.0+        | 4.5+       |
| `"AA"`   | 4.5+        | 3.0+       |
| `"Fail"` | below 4.5   | below 3.0  |

### **_Examples_**

```
Input: get_contrast_rating([255, 255, 255], [0, 0, 0], False) => Output: "AAA"

Input: get_contrast_rating([215, 188, 188], [55, 55, 55], False) => Output: "AA"

Input: get_contrast_rating([143, 144, 210], [46, 47, 61], False) => Output: "Fail"

Input: get_contrast_rating([167, 167, 210], [53, 10, 53], True) => Output: "AAA"

Input: get_contrast_rating([135, 147, 155], [60, 70, 90], True) => Output: "AA"

Input: get_contrast_rating([125, 210, 195], [105, 130, 90], True) => Output: "Fail"
```
#

<br />

# 2026.07.31 Challenge - Contrast Rating 3

My solution -> *[2026_07_31_morse_code](2026_07_31_morse_code.py)*

## **_Task condition:_**

Given a Morse code string, return the decoded message using the following table:

| Code   | Letter | Code   | Letter |
| :----: | :----: | :----: | :----: |
| `.-`   | `A`    | `-.`   | `N`    |
| `-...` | `B`    | `---`  | `O`    |
| `-.-.` | `C`    | `.--.` | `P`    |
| `-..`  | `D`    | `--.-` | `Q`    |
| `.`    | `E`    | `.-.`  | `R`    |
| `..-.` | `F`    | `...`  | `S`    |
| `--.`  | `G`    | `-`    | `T`    |
| `....` | `H`    | `..-`  | `U`    |
| `..`   | `I`    | `...-` | `V`    |
| `.---` | `J`    | `.--`  | `W`    |
| `-.-`  | `K`    | `-..-` | `X`    |
| `.-..` | `L`    | `-.--` | `Y`    |
| `--`   | `M`    | `--..` | `Z`    |

- Letters are separated by a single space
- Words are separated by three spaces

### **_Examples_**

```
Input: decode_morse("--..") => Output: "Z"

Input: decode_morse("... --- ...") => Output: "SOS"

Input: decode_morse("..-. .-. . . -.-. --- -.. . -.-. .- -- .--.") => Output: "FREECODECAMP"

Input: decode_morse(".... . .-.. .-.. ---   .-- --- .-. .-.. -..") => Output: "HELLO WORLD"

Input: decode_morse("- .... .   --.- ..- .. -.-. -.-   -... .-. --- .-- -.   ..-. --- -..-   .--- ..- -- .--. . -..   --- ...- . .-.   - .... .   .-.. .- --.. -.--   -.. --- --.") => Output: "THE QUICK BROWN FOX JUMPED OVER THE LAZY DOG"
```
#

<br />