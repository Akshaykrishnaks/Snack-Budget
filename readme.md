# Snack Hunter

Snack Hunter is a Python program that finds a pair of snacks whose combined price equals a target amount. It uses the two-pointer technique on a sorted list of snack prices.

## Content Breakdown

- `snacks`: A list of tuples containing each snack name and price.
- `left`: The index of the first, or lowest-priced, snack.
- `right`: The index of the last, or highest-priced, snack.
- `target`: The target combined price, set to `200`.
- `total`: The sum of the prices at the `left` and `right` indexes.

The `while left < right` loop checks each pair:

1. If `total` equals `target`, the program prints both snack names and stops with `break`.
2. If `total` is less than `target`, `left` moves one position to the right to increase the sum.
3. If `total` is greater than `target`, `right` moves one position to the left to decrease the sum.

## Code

```python
snacks = [("samosa", 20),
          ("chips ", 35),
          ("puffs ", 50),
          ("shake ",70),
          ("sandwich ",90),
          ("pizza",120)
]

left = 0
right = len(snacks) - 1
target = 200

while left < right:
    total = snacks[left][1] + snacks[right][1]

    if total == target:
        print(snacks[left][0], "+", snacks[right][0], "=", total)
        break
    elif total < target:
        left += 1
    else:
        right -= 1
```

## Running the Program

Run it from the project folder:

```powershell
python "snack hunter.py"
```