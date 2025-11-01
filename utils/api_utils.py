
# Here in this script i have defined all the utile functions related to the api's


def get_value_from_response(response, key):
    if key == "orderID":
        if len(response["orders"]) > 1:
            list_of_orders_id = []
            for order in response["orders"]:
                list_of_orders_id.append(order)
            print(f"Appended List of orders IDs is: {list_of_orders_id}")
            return list_of_orders_id
        order_id = response["orders"][0]
        print(f'Number of items ordered: {len(response["orders"])}')
        return order_id

    else:
        value = response[key]
        return value