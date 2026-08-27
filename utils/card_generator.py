import random
def generate_unique_card():
    # Generate a Visa-style card number + random month/year.
    number = "4" + "".join(str(random.randint(0, 9)) for _ in range(15))
    month = random.randint(1, 12)
    year = random.randint(2080, 2099)
    return {
        "card_name": "Automation User",
        "card_number": number,
        "month": month,
        "year": year
    }