import pytest

@pytest.fixture
def user_data():

    yield{
        "name" : "Gagana",
        "email":  "example@gmail.com",
        "age": 29

    }

@pytest.fixture
def product_data():
    yield {
        "name" : "Laptop",
        "price":  50000,
        "stock": 9

    }