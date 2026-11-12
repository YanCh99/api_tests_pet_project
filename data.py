def get_object_payload_create():
    payload = {
        "name": "Test Laptop",
        "data": {
            "year": 2024,
            "price": 1500,
            "color": "Black"
        }
    }
    return payload

def get_object_payload_for_update():
    payload = {
        "name": "Updated Laptop",
        "data": {
            "year": 2025,
            "price": 2000,
            "color": "silver"
            }
    }
    return payload