def validate_customer(customer):
    if not customer.get("name"):
        raise ValueError("Customer name is required")
    if not customer.get("email"):
        raise ValueError("Customer email is required")
    if "@" not in customer["email"]:
        raise ValueError("Invalid email")
    return True
