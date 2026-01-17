def calculate_average_order_value(orders:list[dict])-> float:
    """
    Docstring for calculate_average_order_value
    
    :param orders: List of dictionaries, each containing:
        - 'status' (str): The status of the order (e.g., "cancelled", "completed")
        - 'amount' (float): The price of the order
    :type orders: list[dict]
    :return: Average amount of non-cancelled orders. Returns 0 if there are no valid orders.
    :rtype: float
    """
    total = 0
    valid_count = 0
    # Step 1 : Validation Input
    for order in orders:
        try:
            amount = order["amount"]
            status = order["status"]
        except KeyError as e:
            raise ValueError(f"Missing required key in order: {e}")
    
        if not isinstance(amount, (int, float)):
            raise ValueError(f"Invalid type for 'amount': {amount}")
        if not isinstance(status, str):
            raise ValueError(f"Invalid type for 'status': {status}")

    # Step 2: Amount average calculation
    valid_orders=[order for order in orders if order["status"].lower() != "cancelled" ]
    total = sum(order["amount"] for order in valid_orders)
    valid_count= len(valid_orders)
    if valid_count == 0:
            return 0

    return total / valid_count

