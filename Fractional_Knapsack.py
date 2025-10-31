from tabulate import tabulate

def fractional_knapsack(items, capacity):
    # Sort items by value/weight ratio in descending order
    items.sort(key=lambda x: x['profit'] / x['weight'], reverse=True)
    total_value = 0.0
    knapsack_items = []
    remaining_capacity = capacity
    for item in items:
        if remaining_capacity == 0:
            break
        if item['weight'] <= remaining_capacity:
            # Take full item
            total_value += item['profit']
            knapsack_items.append({
                'id': item['id'],
                'total_profit': item['profit'],
                'total_weight': item['weight'],
                'fraction': 1.0,
                'weight_taken': item['weight'],
                'profit_gained': item['profit']
            })
            remaining_capacity -= item['weight']
        else:
            # Take fractional part
            fraction = remaining_capacity / item['weight']
            profit_gained = item['profit'] * fraction
            weight_taken = remaining_capacity
            total_value += profit_gained
            knapsack_items.append({
                'id': item['id'],
                'total_profit': item['profit'],
                'total_weight': item['weight'],
                'fraction': fraction,
                'weight_taken': weight_taken,
                'profit_gained': profit_gained
            })
            remaining_capacity = 0
    return total_value, knapsack_items
# --------- USER INPUT SECTION ---------
items = []
n = int(input("Enter the number of items: "))
for i in range(n):
    item_id = input(f"\nEnter ID for item {i+1}: ")
    profit = float(input("Enter profit: "))
    weight = float(input("Enter weight: "))
    items.append({
        'id': item_id,
        'profit': profit,
        'weight': weight
    })
capacity = float(input("\nEnter knapsack capacity: "))
# --------- DISPLAY INPUT TABLE ---------
print("\nInput Items Table:")
input_table = [[item['id'], item['profit'], item['weight'], round(item['profit'] / item['weight'], 2)] for item in items]
print(tabulate(input_table, headers=["Item ID", "Profit", "Weight", "Profit/Weight"], tablefmt="fancy_grid"))
# --------- SOLVE THE PROBLEM ---------
max_value, taken_items = fractional_knapsack(items, capacity)
# --------- DISPLAY OUTPUT TABLE WITH CALCULATIONS ---------
print("\nItems Taken in the Knapsack (with calculations):")
output_table = [
    [
        item['id'],
        item['total_profit'],
        item['total_weight'],
        f"{item['fraction']:.2f}",
        f"{item['weight_taken']:.2f}",
        f"{item['profit_gained']:.2f}"
    ]
    for item in taken_items
]

print(tabulate(output_table, headers=[
    "Item ID", "Total Profit", "Total Weight", "Fraction Taken",
    "Weight Taken", "Profit Gained"
], tablefmt="fancy_grid"))

print(f"\n Maximum Profit: {max_value:.2f}")

# Output
# Enter the number of items:  5

# Enter ID for item 1:  A
# Enter profit:  30
# Enter weight:  5

# Enter ID for item 2:  B
# Enter profit:  40
# Enter weight:  10

# Enter ID for item 3:  C
# Enter profit:  45
# Enter weight:  15

# Enter ID for item 4:  D
# Enter profit:  77
# Enter weight:  22

# Enter ID for item 5:  E
# Enter profit:  90
# Enter weight:  25

# Enter knapsack capacity:  60

# Input Items Table:
# ╒═══════════╤══════════╤══════════╤═════════════════╕
# │ Item ID   │   Profit │   Weight │   Profit/Weight │
# ╞═══════════╪══════════╪══════════╪═════════════════╡
# │ A         │       30 │        5 │             6   │
# ├───────────┼──────────┼──────────┼─────────────────┤
# │ B         │       40 │       10 │             4   │
# ├───────────┼──────────┼──────────┼─────────────────┤
# │ C         │       45 │       15 │             3   │
# ├───────────┼──────────┼──────────┼─────────────────┤
# │ D         │       77 │       22 │             3.5 │
# ├───────────┼──────────┼──────────┼─────────────────┤
# │ E         │       90 │       25 │             3.6 │
# ╘═══════════╧══════════╧══════════╧═════════════════╛

# Items Taken in the Knapsack (with calculations):
# ╒═══════════╤════════════════╤════════════════╤══════════════════╤════════════════╤═════════════════╕
# │ Item ID   │   Total Profit │   Total Weight │   Fraction Taken │   Weight Taken │   Profit Gained │
# ╞═══════════╪════════════════╪════════════════╪══════════════════╪════════════════╪═════════════════╡
# │ A         │             30 │              5 │             1    │              5 │              30 │
# ├───────────┼────────────────┼────────────────┼──────────────────┼────────────────┼─────────────────┤
# │ B         │             40 │             10 │             1    │             10 │              40 │
# ├───────────┼────────────────┼────────────────┼──────────────────┼────────────────┼─────────────────┤
# │ E         │             90 │             25 │             1    │             25 │              90 │
# ├───────────┼────────────────┼────────────────┼──────────────────┼────────────────┼─────────────────┤
# │ D         │             77 │             22 │             0.91 │             20 │              70 │
# ╘═══════════╧════════════════╧════════════════╧══════════════════╧════════════════╧═════════════════╛

#  Maximum Profit: 230.00