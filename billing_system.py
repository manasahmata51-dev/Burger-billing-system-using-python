# Professional Receipt-Style Burger Billing System (INR Version)

# Conversion rate (if you ever want to adjust from USD)
USD_TO_INR = 83  # Optional, if you want to keep original USD prices for reference

# Menu with 15 items (Prices now in INR)
menu = {
    1: {"name": "Aloo Tikki", "price": 5 * USD_TO_INR},
    2: {"name": "Maharaja", "price": 10 * USD_TO_INR},
    3: {"name": "Mac Special", "price": 15 * USD_TO_INR},
    4: {"name": "Veggie Delight", "price": 7 * USD_TO_INR},
    5: {"name": "Cheese Burst", "price": 12 * USD_TO_INR},
    6: {"name": "Chicken Classic", "price": 14 * USD_TO_INR},
    7: {"name": "Paneer Fiesta", "price": 9 * USD_TO_INR},
    8: {"name": "Double Trouble", "price": 18 * USD_TO_INR},
    9: {"name": "Spicy Chicken", "price": 13 * USD_TO_INR},
    10: {"name": "Mushroom Melt", "price": 11 * USD_TO_INR},
    11: {"name": "BBQ Chicken", "price": 16 * USD_TO_INR},
    12: {"name": "Veggie Supreme", "price": 8 * USD_TO_INR},
    13: {"name": "Paneer Tandoori", "price": 10 * USD_TO_INR},
    14: {"name": "Cheese & Corn", "price": 6 * USD_TO_INR},
    15: {"name": "Mega Mac", "price": 20 * USD_TO_INR}
}

def display_menu():
    print("\n------ Burger Menu ------")
    print("Sr  Name                Price(₹)")
    for key, item in menu.items():
        print(f"{key:<3} {item['name']:<20} ₹{item['price']:<5.2f}")
    print("-------------------------\n")

def get_orders():
    orders = []
    print("You can order multiple items. Enter 0 when finished.\n")
    while True:
        display_menu()
        try:
            choice = int(input("Enter burger number to order (0 to finish): "))
            if choice == 0:
                break
            if choice not in menu:
                print("Invalid choice, try again.")
                continue
            quantity = int(input(f"Enter quantity of {menu[choice]['name']}: "))

            student = input("Are you a student for this item? (yes/no): ").strip().lower()
            is_student = True if student == "yes" else False

            delivery = input("Do you want delivery for this item? (yes/no): ").strip().lower()
            wants_delivery = True if delivery == "yes" else False

            tip = input("Do you want to give a tip for this item? (yes/no): ").strip().lower()
            tip_amount = 0
            if tip == "yes":
                while True:
                    try:
                        tip_amount = float(input("Enter tip amount (₹): "))
                        if tip_amount < 0:
                            print("Tip cannot be negative. Try again.")
                            continue
                        break
                    except ValueError:
                        print("Please enter a valid number for tip.")

            orders.append({
                "name": menu[choice]["name"],
                "price": menu[choice]["price"],
                "quantity": quantity,
                "is_student": is_student,
                "delivery": wants_delivery,
                "tip": tip_amount
            })
            print(f"{menu[choice]['name']} added to your order.\n")
        except ValueError:
            print("Please enter valid input.")
    return orders

def generate_receipt(orders):
    print("\n==================== FINAL BILL ====================")
    print(f"{'Sr':<3} {'Name':<20} {'Price(₹)':<10} {'Qty':<5} {'Item Total(₹)':<15} {'Discount(₹)':<12} {'Delivery(₹)':<12} {'Tip(₹)':<8} {'Total(₹)':<10}")
    print("="*110)

    grand_total = 0
    for idx, order in enumerate(orders, start=1):
        item_total = order['price'] * order['quantity']
        discount = item_total * 0.2 if order['is_student'] else 0
        delivery_charge = item_total * 0.05 if order['delivery'] else 0
        tip = order['tip']
        total = item_total - discount + delivery_charge + tip
        grand_total += total

        print(f"{idx:<3} {order['name']:<20} ₹{order['price']:<9.2f} {order['quantity']:<5} ₹{item_total:<14.2f} ₹{discount:<10.2f} ₹{delivery_charge:<10.2f} ₹{tip:<6.2f} ₹{total:<8.2f}")

    print("="*110)
    print(f"{'GRAND TOTAL':>100} : ₹{grand_total:.2f}")
    print("====================================================")
    print("\nThank you for visiting! Come again soon >>>>>>>>>>>\n")

# Main Program
def main():
    print("Welcome to the Professional Burger Billing System (INR)!\n")
    orders = get_orders()
    if orders:
        generate_receipt(orders)
    else:
        print("No orders placed. Thank you!")

if __name__ == "__main__":
    main()
