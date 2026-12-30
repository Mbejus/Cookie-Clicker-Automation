def abbreviated_number(price):
    multipliers = {
        "thousand": 1_000,
        "million": 1_000_000,
        "billion": 1_000_000_000,
        "trillion": 1_000_000_000_000,
        "quadrillion": 1_000_000_000_000_000,
        "quintillion": 1_000_000_000_000_000_000,
        "sextillion": 1_000_000_000_000_000_000_000,
        "septillion": 1_000_000_000_000_000_000_000_000,
        "octillion": 1_000_000_000_000_000_000_000_000_000,
        "nonillion": 1_000_000_000_000_000_000_000_000_000_000,
        "decillion": 1_000_000_000_000_000_000_000_000_000_000_000,
    }

    price = str(price)
    if " " in price:
        number, multiplier = price.split(" ")
        number = float(number.replace(",", ""))
        numeric_price = int(number * multipliers[multiplier.lower()])
        return numeric_price
        
    return int(price.replace(",", "").replace(".", ""))