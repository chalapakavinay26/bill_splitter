def calculate_split(total_bill, num_people, tip_percent=0.0):
    tip_amount = (total_bill * tip_percent) / 100
    grand_total = total_bill + tip_amount
    per_person = grand_total / num_people
    return tip_amount, grand_total, per_person


def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Amount must be greater than 0. Please try again.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Value cannot be negative. Please try again.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Number of people must be at least 1.")
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


def bill_splitter():
    print("\n=== Bill & Expense Splitter ===")

    while True:
        bill_amount = get_positive_float("Enter total bill amount: ")
        tip_percent = get_non_negative_float("Enter tip/extra percentage (0 if none): ")
        people = get_positive_int("Enter number of people: ")

        tip_amount, grand_total, per_person = calculate_split(bill_amount, people, tip_percent)

        print("\n--- Split Summary ---")
        print(f"Original Bill : {bill_amount:.2f}")
        print(f"Tip / Extra   : {tip_amount:.2f} ({tip_percent:.1f}%)")
        print(f"Grand Total   : {grand_total:.2f}")
        print(f"Per Person    : {per_person:.2f}")

        again = input("\nSplit another bill? (y/n): ").strip().lower()
        if again != "y":
            print("Exiting Bill Splitter.")
            break


if __name__ == "__main__":
    bill_splitter()
