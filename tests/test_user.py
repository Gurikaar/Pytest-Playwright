def test_user_name(user_data):
    assert user_data["name"] == "Gagana"


def test_user_email(user_data):
    assert user_data["email"] == "example@gmail.com"


def test_user_age(user_data):
    assert user_data["age"] == 29
