# one:

# create a time calculation program for different films etc and also assign grades to them.


# Dictionary containing the titles and their runtimes in minutes
watchlist = {
    
    "Attack on Titan (Season 4)": (10 * 24) + 150, # 28 episodes at 24 mins + two specials (~150 mins)
    "Hitler's Circle of Evil": 10 * 52,            # 10 episodes at 52 mins each
    "Pompeii: Out of Time": 3 * 45,                # 3 episodes at 45 mins each
    "Saving Private Ryan": 169,                    # 2 hours 49 minutes
    "Wuthering Heights": 136,                      # 2 hours 16 minutes
    "Michael": 127,                                # 2 hours 7 minutes
    "The Bride!": 126,                             # 2 hours 6 minutes
    "Atonement": 123                               # 2 hours 3 minutes
}

# 1. Calculate total minutes
total_minutes = sum(watchlist.values())

# 2. Convert to hours and days
total_hours = total_minutes / 60
total_days = total_hours / 24

# 3. Format into structured breakdown
hours_part = int(total_hours)
minutes_part = int((total_hours - hours_part) * 60)

# Display the results
print("--- WATCHLIST RUNTIME BREAKDOWN ---")
for title, mins in watchlist.items():
    print(f"• {title}: {mins // 60}h {mins % 60}m ({mins} mins)")

print("\n--- TOTAL RESULTS ---")
print(f"Total Watch Time: {total_minutes} minutes")
print(f"Total Watch Time: {hours_part} hours and {minutes_part} minutes")
print(f"Total Watch Time in Continuous Days: {total_days:.2f} days")

# two:

prices = {"apple": 0.99, "banana": 0.59, "orange": 0.79, "grape": 2.99, "kiwi": 1.49}

for fruit,price in prices.items():
    print(f"The price of {fruit} is ${price*2:.2f}" )


def add_text():
   a=  {"shirt": 20, "pants": 30, "hat": 15, "shoes": 50}
   for items in a:
       print(f"The price of {items} is ${a[items]+5:.2f}" )
       print(a)
add_text()




# 1. Pass 'item_prices' into the function parentheses
def add_tax(item_prices):
    
    # 2. Loop through each item in the dictionary
    for item in item_prices:
        # Update the value permanently in memory
        item_prices[item] = item_prices[item] + 5
        
    # 3. Send the updated dictionary back
    return item_prices


# ==========================================
# Testing the function:
# ==========================================

clothing_store = {"shirt": 20, "pants": 30, "hat": 15, "shoes": 50}

# Call the function and save the returned dictionary
updated_store = add_tax(clothing_store)

print(updated_store)


def apply_discount(item_prices, discount_percentage):
    
    # Loop through each item in the dictionary
    
    for item in item_prices:
        # Calculate the discount amount
        discount_amount = item_prices[item] * (discount_percentage / 100)
        # Update the value permanently in memory
        item_prices[item] = item_prices[item] - discount_amount
    return item_prices
item_prices = {"shirt": 20, "pants": 30, "hat": 15, "shoes": 50}  # Create a copy to avoid modifying the original dictionary
discount_percentage = 10  # Example discount percentage
print(apply_discount(item_prices, discount_percentage))  # Call the function and print the result

    
