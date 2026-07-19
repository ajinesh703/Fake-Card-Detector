def luhn_valid(number: str) -> bool:
    digits = [int(d) for d in number if d.isdigit()]
    if len(digits) < 13:
        return False

    checksum = 0
    parity = len(digits) % 2
    for i, d in enumerate(digits):
        if i % 2 == parity:
            d *= 2
            if d > 9:
                d -= 9
        checksum += d

    return checksum % 10 == 0


# publicly documented starting digits, used only to label which network a
# card belongs to for display - the same lookup Stripe/PayPal run client side
def detect_network(number: str) -> str:
    if number.startswith("4"):
        return "Visa"
    if number[:2] in {str(n) for n in range(51, 56)} or number[:4] in {str(n) for n in range(2221, 2721)}:
        return "Mastercard"
    if number[:2] in {"34", "37"}:
        return "American Express"
    if number[:1] == "6" or number[:3] in {"508", "606", "607", "608", "652", "653"}:
        return "RuPay"
    return "Unknown"
