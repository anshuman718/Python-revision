# QUESTION ONE:You are building the checkout processor for an e-commerce platform. You receive a customer's shopping cart containing items, unit prices, quantities, and optional category tags. You must calculate the subtotal, apply conditional coupon discounts, add tax, and return an itemized receipt.


# QUESTION TWO:Servers generate continuous text logs containing timestamps, error severity levels, and message texts. You need to write a parser that processes raw log strings, groups errors by severity level, and extracts critical issues.

#QUESTION THREE:You are building an analytics dashboard for a gaming platform. You receive raw match data and need to aggregate individual player stats to determine total scores, total kills, and average accuracy across multiple matches.


# solution for question one:


"""bhuvesh birth day on dram dav website 15 sep check it photo this was written on 12 sep night and today i checked it on 13 sep morning his sister name dakshika singh both have same parents name and  one in 9 a another in 10 c not current records """





"""cart = [
    {"name": "Laptop", "price": 1000.0, "qty": 1, "category": "tech"},
    {"name": "Mouse", "price": 25.0, "qty": 2, "category": "tech"},
    {"name": "Book", "price": 15.0, "qty": 3, "category": "books"}
]

{
    "subtotal": 1095.0,
    "discount_applied": 105.0,
    "tax": 79.2,
    "final_total": 1069.2
}"""
def process_checkout(cart, coupon_code=None, tax_rate=0.0):
    raw_subtotal = 0.0
    discount = 0.0

    # 1. Calculate raw subtotal and category-specific discounts
    for item in cart:
        item_total = item["price"] * item["qty"]
        raw_subtotal += item_total
        
        # Category-specific discount check
        if coupon_code == "TECH10" and item.get("category") == "tech":
            discount += item_total * 0.10

    # 2. Check for flat discount coupon
    if coupon_code == "FLAT20":
        if raw_subtotal >= 100:
            discount = 20.0
        else:
            print("Warning: 'FLAT20' requires a subtotal of at least $100.")

    # 3. Compute taxable amount and final total
    discounted_subtotal = max(0.0, raw_subtotal - discount)
    tax_amount = discounted_subtotal * tax_rate
    final_total = discounted_subtotal + tax_amount

    return {
        "subtotal": round(raw_subtotal, 2),
        "discount_applied": round(discount, 2),
        "tax": round(tax_amount, 2),
        "final_total": round(final_total, 2)
    }

# Test execution
sample_cart = [
    {"name": "Laptop", "price": 1000.0, "qty": 1, "category": "tech"},
    {"name": "Mouse", "price": 25.0, "qty": 2, "category": "tech"},
    {"name": "Book", "price": 15.0, "qty": 3, "category": "books"}
]

print(process_checkout(sample_cart, coupon_code="TECH10", tax_rate=0.08))





# DEFINE THE FUNCTION
# A function is a named block of reusable code.
# 'process_checkout' takes three inputs (called parameters):
# 1. cart: A list containing dictionaries of items
# 2. coupon_code: A text string like "TECH10", defaults to None if not provided
# 3. tax_rate: A decimal number representing tax percentage, defaults to 0.0 (0%)
def process_checkout(cart, coupon_code=None, tax_rate=0.0):
    
    # STEP 1: INITIALIZE TRACKING VARIABLES
    # We create two variables starting at 0.0 to keep track of running totals.
    raw_subtotal = 0.0  # Stores total cost of all items before discounts/tax
    discount = 0.0      # Stores the total amount money saved from coupons

    # STEP 2: LOOP THROUGH EACH ITEM IN THE CART
    # 'cart' is a list of dictionaries. 'for item in cart:' means "look at each item one by one".
    for item in cart:
        
        # Calculate item total = item price * item quantity
        # 'item["price"]' looks up the price value in the item dictionary.
        # 'item["qty"]' looks up how many of that item the customer is buying.
        item_total = item["price"] * item["qty"]
        
        # Add the cost of this item to our overall subtotal running total.
        raw_subtotal = raw_subtotal + item_total

        # STEP 3: CHECK FOR CATEGORY-SPECIFIC COUPONS
        # 'item.get("category")' safely checks what type of item this is (e.g., "tech").
        # If the coupon code typed in is "TECH10" AND the item category is "tech":
        if coupon_code == "TECH10" and item.get("category") == "tech":
            # Give a 10% discount on THIS specific tech item (item_total * 0.10)
            # Add that amount to our total discount tracker.
            discount = discount + (item_total * 0.10)

    # STEP 4: CHECK FOR FLAT COUPON CODES
    # If the user typed the "FLAT20" coupon code:
    if coupon_code == "FLAT20":
        # Check if the total price before tax is at least $100
        if raw_subtotal >= 100:
            discount = 20.0  # Set the discount directly to $20.00
        else:
            # If subtotal is less than $100, print a warning message to the console
            print("Warning: Subtotal must be at least $100 to use coupon FLAT20.")

    # STEP 5: CALCULATE TAX AND FINAL TOTAL
    # Subtract discounts from subtotal.
    # max(0.0, ...) ensures that if discounts exceed subtotal, price stops at $0.00 instead of negative.
    discounted_subtotal = max(0.0, raw_subtotal - discount)
    
    # Calculate tax amount by multiplying discounted subtotal by tax percentage (e.g., 0.08 for 8%)
    tax_amount = discounted_subtotal * tax_rate
    
    # Add calculated tax to the discounted subtotal to get final customer charge
    final_total = discounted_subtotal + tax_amount

    # STEP 6: RETURN RESULTS IN A DICTIONARY
    # 'round(val, 2)' rounds decimal numbers to 2 decimal places (like $10.50).
    # 'return' sends this output dictionary back to whoever called the function.
    return {
        "subtotal": round(raw_subtotal, 2),
        "discount_applied": round(discount, 2),
        "tax": round(tax_amount, 2),
        "final_total": round(final_total, 2)
    }


# ==========================================
# EXAMPLE USAGE (Running the code)
# ==========================================

# Create sample customer shopping cart data
my_cart = [
    {"name": "Laptop", "price": 1000.0, "qty": 1, "category": "tech"},
    {"name": "Mouse", "price": 25.0, "qty": 2, "category": "tech"},
    {"name": "Book", "price": 15.0, "qty": 3, "category": "books"}
]

# Call our function with the sample cart, coupon "TECH10", and an 8% tax rate (0.08)
receipt = process_checkout(my_cart, coupon_code="TECH10", tax_rate=0.08)

# Print the receipt output dictionary
print(receipt)




# solution for question two:



