# 2026.08.01 Challenge - Magic Square Solver

My solution -> *[2026_08_01_magic_square_solver](2026_08_01_magic_square_solver.py)*

## **_Task condition:_**

Given a `3x3` grid with one missing number (represented as `0`), return the missing number that completes the magic square, or `"impossible"` if no valid number exists.

A magic square is a grid where every row, column, and diagonal adds up to the same number.

### **_Examples_**

```
Input: solve_magic_square([[2, 7, 6], [9, 0, 1], [4, 3, 8]]) => Output: 5

Input: solve_magic_square([[0, 14, 12], [18, 10, 2], [8, 6, 16]]) => Output: 4

Input: solve_magic_square([[12, 17, 16], [19, 0, 10], [14, 13, 18]]) => Output: "impossible"

Input: solve_magic_square([[15, 35, 31], [43, 27, 11], [23, 19, 0]]) => Output: 39

Input: solve_magic_square([[26, 41, 14], [47, 35, 0], [32, 29, 44]]) => Output: "impossible"
```
#

<br />

# 2026.08.02 Challenge - Food Chain

My solution -> *[2026_08_02_food_chain](2026_08_02_food_chain.py)*

## **_Task condition:_**

Given an array of `[predator, prey]` pairs, return the food chain from the apex predator down to the bottom.

- The apex predator is the animal that is never prey to another animal.
- Return the chain as an array of strings.

### **_Examples_**

```
Input: get_food_chain([["cat", "mouse"]]) => Output: ["cat", "mouse"]

Input: get_food_chain([["wolf", "deer"], ["deer", "grass"]]) => Output: ["wolf", "deer", "grass"]

Input: get_food_chain([["hawk", "snake"], ["snake", "frog"], ["frog", "fly"]]) => Output: ["hawk", "snake", "frog", "fly"]

Input: get_food_chain([["rabbit", "grass"], ["fox", "rabbit"], ["eagle", "fox"]]) => Output: ["eagle", "fox", "rabbit", "grass"]

Input: get_food_chain([["seal", "salmon"], ["herring", "shrimp"], ["orca", "seal"], ["shrimp", "plankton"], ["salmon", "herring"]]) => Output: ["orca", "seal", "salmon", "herring", "shrimp", "plankton"]
```
#

<br />

# 2026.08.03 Challenge - Emoji Translator

My solution -> *[2026_08_03_emoji_translator](2026_08_03_emoji_translator.py)*

## **_Task condition:_**

Given a string of emojis, return the phrase using the following table:

|Emoji | Word      |
| :--: | :-------: |
| 👶   | `"baby"`  |
| 🐱   | `"cat"`   |
| 🐕   | `"dog"`   |
| 🐟   | `"fish"`  |
| 🥵   | `"hot"`   |
| 🧊   | `"ice"`   |
| 🪨   | `"rock"`  |
| 🦈   | `"shark"` |
| 🍲   | `"soup"`  |
| ⭐   | `"star"`  |

Return the words separated by spaces.

### **_Examples_**

```
Input: get_emoji_phrase("🪨⭐") => Output: "rock star"

Input: get_emoji_phrase("🥵🐕") => Output: "hot dog"

Input: get_emoji_phrase("👶🦈") => Output: "baby shark"

Input: get_emoji_phrase("⭐🐟") => Output: "star fish"

Input: get_emoji_phrase("🧊🧊👶") => Output: "ice ice baby"

Input: get_emoji_phrase("🐱🐟🍲") => Output: "cat fish soup"
```
#

<br />

# 2026.08.04 Challenge - Golf Handicap Calculator

My solution -> *[2026_08_04_golf_handicap_calculator](2026_08_04_golf_handicap_calculator.py)*

## **_Task condition:_**

Given an array of golf scores and a corresponding array of course par values, return the golfer's handicap index using the following method:

- Calculate the differential for each round by subtracting the par from the score, then return the average of all differentials rounded to one decimal place.

### **_Examples_**

```
Input: calculate_handicap([72, 72, 72], [72, 72, 72]) => Output: 0

Input: calculate_handicap([80, 76, 78, 78], [72, 72, 72, 72]) => Output: 6

Input: calculate_handicap([42, 45, 46, 44], [36, 36, 36, 36]) => Output: 8.3

Input: calculate_handicap([85, 80, 76, 79, 82], [72, 72, 72, 71, 71]) => Output: 8.8

Input: calculate_handicap([41, 50, 48, 52, 46, 49], [35, 37, 35, 37, 35, 37]) => Output: 11.7
```
#

<br />

# 2026.08.05 Challenge - Spoken Duration

My solution -> *[2026_08_05_spoken_duration](2026_08_05_spoken_duration.py)*

## **_Task condition:_**

Given a number of seconds, return the duration in spoken English.

- Break the duration into hours, minutes, and seconds.
- Skip any zero values.
- Use singular or plural as appropriate (`"1 hour"`, `"2 hours"`).
- If present, join the last two units with `"and"`, and the second and third to last units with a comma (`"1 hour, 2 minutes and 3 seconds"`).

### **_Examples_**

```
Input: get_spoken_duration(3723) => Output: "1 hour, 2 minutes and 3 seconds"

Input: get_spoken_duration(7295) => Output: "2 hours, 1 minute and 35 seconds"

Input: get_spoken_duration(8521) => Output: "2 hours, 22 minutes and 1 second"

Input: get_spoken_duration(435) => Output: "7 minutes and 15 seconds"

Input: get_spoken_duration(14455) => Output: "4 hours and 55 seconds"

Input: get_spoken_duration(72000) => Output: "20 hours"

Input: get_spoken_duration(1) => Output: "1 second"
```
#

<br />

# 2026.08.06 Challenge - Spoken Time

My solution -> *[2026_08_06_spoken_time](2026_08_06_spoken_time.py)*

## **_Task condition:_**

Given the angles for the hour and minute hands of an analog clock in degrees (`clockwise from 12`), return the time in spoken English.

Convert the minute hand angle to minutes (`360° = 60 minutes`), then use the following rules:

| Minutes              | Spoken                                     |
| :------------------: | :----------------------------------------: |
| 0                    | "Y o'clock"                                |
| 15                   | "quarter past Y"                           |
| 1–29 (excluding 15)  | "X minutes past Y"                         |
| 30                   | "half past Y"                              |
| 45                   | "quarter to Z"                             |
| 31–59 (excluding 45) | "X minutes to Z" (where X is 60 - minutes) |

Where `Y` is the current hour and `Z` is the next hour, both derived from the hour hand angle (`360° = 12 hours`).

### **_Examples_**

```
Input: get_spoken_time(90, 0) => Output: "3 o'clock"

Input: get_spoken_time(160, 120) => Output: "20 minutes past 5"

Input: get_spoken_time(255, 180) => Output: "half past 8"

Input: get_spoken_time(67.5, 92) => Output: "quarter past 2"

Input: get_spoken_time(200, 240) => Output: "20 minutes to 7"

Input: get_spoken_time(322.5, 273) => Output: "quarter to 11"

Input: get_spoken_time(117.5, 335) => Output: "5 minutes to 4"
```

**_NOTES:_**

- Hand angles may not land exactly on a number, consider rounding them somehow.

#

<br />

# 2026.08.07 Challenge - Nonogram Validator

My solution -> *[2026_08_07_nonogram_validator](2026_08_07_nonogram_validator.py)*

## **_Task condition:_**

Given an array of clue numbers and an array of cells, determine whether the cells satisfy the nonogram clue.

- The clue is an array of numbers representing the lengths of consecutive filled cells, in order. For example, a clue of `[3, 2]` means there should be `3` consecutive filled cells followed by `2` consecutive filled cells, separated by at least one empty cell.
- The row is an array of `1s` (`filled`) and `0s` (`empty`).

### **_Examples_**

```
Input: is_valid_nonogram([3, 2], [1, 1, 1, 0, 1, 1]) => Output: True

Input: is_valid_nonogram([3, 2], [0, 1, 1, 1, 1, 1]) => Output: False

Input: is_valid_nonogram([1, 1, 1, 1], [1, 0, 1, 0, 1, 0, 1, 0, 1]) => Output: False

Input: is_valid_nonogram([1, 1, 1, 1], [0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0]) => Output: True

Input: is_valid_nonogram([3, 2, 3], [0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0]) => Output: True

Input: is_valid_nonogram([3, 2, 3], [0, 0, 0, 1, 0, 0, 1, 0, 0, 0]) => Output: False
```

#

<br />

# 2026.08.08 Challenge - Bucket Fill 2

My solution -> *[2026_08_08_bucket_fill_2](2026_08_08_bucket_fill_2.py)*

## **_Task condition:_**

Given a `2D` grid of single-letter color strings and a target color, return the minimum number of flood fill `"clicks"` needed to make the entire grid the target color.

- Each click changes the clicked cell's color and the entire region of connected cells of the same color with the target color.
- Cells are connected horizontally and vertically (not diagonally).

### **_Examples_**

```
Input: bucket_fill([["R", "R"], ["R", "R"]], "G") => Output: 1

Input: bucket_fill([["B", "B", "B"], ["B", "B", "B"], ["B", "B", "B"]], "B") => Output: 0

Input: bucket_fill([["G", "Y", "Y"], ["G", "Y", "G"], ["Y", "Y", "G"]], "R") => Output: 3

Input: bucket_fill([["G", "G", "P", "Y"], ["O", "P", "P", "P"], ["O", "O", "P", "G"], ["G", "O", "O", "G"]], "P") => Output: 5

Input: bucket_fill([["G", "G", "C", "C", "O"], ["B", "Y", "B", "Y", "O"], ["B", "J", "O", "J", "B"], ["G", "Y", "Y", "Y", "B"], ["G", "P", "P", "G", "G"]], "Y") => Output: 12
```

#

<br />

# 2026.08.09 Challenge - Between Two Buckets

My solution -> *[2026_08_09_between_two_buckets](2026_08_09_between_two_buckets.py)*

## **_Task condition:_**

Given two buckets of paint, each with an RGB color and a fullness level, return the mixed RGB color as an array of three integers.

- Each bucket is a dictionary with a `color` property (an array of three integers `[r, g, b]`) and a `fullness` property (`0–100`).
- The mixed color is a weighted average of each channel in the two colors based on fullness level, with each channel rounded to the nearest integer.

### **_Examples_**

```
Input: mix_paint({"color": [250, 250, 250], "fullness": 50}, {"color": [0, 0, 0], "fullness": 50}) => Output: [125, 125, 125]

Input: mix_paint({"color": [250, 250, 250], "fullness": 80}, {"color": [0, 0, 0], "fullness": 20}) => Output: [200, 200, 200]

Input: mix_paint({"color": [100, 150, 200], "fullness": 30}, {"color": [100, 150, 200], "fullness": 70}) => Output: [100, 150, 200]

Input: mix_paint({"color": [143, 143, 101], "fullness": 45}, {"color": [100, 204, 204], "fullness": 90}) => Output: [114, 184, 170]

Input: mix_paint({"color": [15, 134, 249], "fullness": 29}, {"color": [97, 178, 55], "fullness": 54}) => Output: [68, 163, 123]
```

#

<br />