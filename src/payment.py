def validate_payment(amount):
    if amount <= 0:
        raise ValueError("Payment amount must be positive")
    if amount > 50000:
        raise ValueError("DEV payment limit exceeded")
    return True
