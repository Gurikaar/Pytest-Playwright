def test_product_name(product_data):
    assert product_data["name"] == "Laptop"


def test_product_price(product_data):
    assert product_data["price"] == 50000

def test_product_stock(product_data):
    assert product_data["stock"] == 9