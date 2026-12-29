def get_object_payload_create():
    return {
        "name": "Test Laptop",
        "data": {
            "year": 2024,
            "price": 1500,
            "color": "Black",
        },
    }


def get_object_payload_for_update():
    return {
        "name": "Updated Laptop",
        "data": {
            "year": 2025,
            "price": 2000,
            "color": "silver",
        },
    }
