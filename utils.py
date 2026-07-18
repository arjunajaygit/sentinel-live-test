def calculate_discount(price, customer_tier):
    if customer_tier == "gold":
        return price * 0.8
    return price * 0.9
