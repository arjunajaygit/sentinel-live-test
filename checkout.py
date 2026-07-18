from utils import calculate_discount

def process_order(amount):
    # Relies on the original 1-argument signature
    final_price = calculate_discount(amount) 
    print(f"Total: {final_price}")
