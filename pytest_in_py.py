# # # # # # # # # # # def add(a, b):
# # # # # # # # # # #     return a + b

# # # # # # # # # # # def test_add():
# # # # # # # # # # #     assert add(2, 3) == 5
# # # # # # # # # # from calculator import add

# # # # # # # # # # def test_add():
# # # # # # # # # #     assert add(2, 3) == 5
# # # # # # # # # def test_math():

# # # # # # # # #     assert 2 + 3 == 5

# # # # # # # # #     assert 5 * 2 == 10

# # # # # # # # #     assert 10 / 2 == 5
# # # # # # # # def reverse(text):
# # # # # # # #     return text[::-1]

# # # # # # # # def test_reverse():

# # # # # # # #     assert reverse("python") == "nohtyp"

# # # # # # # #     assert reverse("") == ""

# # # # # # # #     assert reverse("A") == "A"
# # # # # # # def test_list():

# # # # # # #     numbers = [5, 2, 1]

# # # # # # #     numbers.sort()

# # # # # # #     assert numbers == [1, 2, 5]
# # # # # # def test_dictionary():

# # # # # #     student = {

# # # # # #         "name": "yes",

# # # # # #         "age": 23

# # # # # #     }

# # # # # #     assert student["name"] == "yes"

# # # # # #     assert "age" in student
# # # # # def test_set():

# # # # #     a = {1, 2, 3}

# # # # #     b = {3, 4, 5}

# # # # #     assert a.intersection(b) == {3}

# # # # #     assert a.union(b) == {1, 2, 3, 4, 5}
# # # # def test_tuple():

# # # #     data = (10, 20, 30)

# # # #     assert len(data) == 3

# # # #     assert data[0] == 10
# # # import pytest

# # # class AgeError(Exception):
# # #     pass

# # # def validate(age):

# # #     if age < 18:

# # #         raise AgeError("Too young")

# # # def test_age():

# # #     with pytest.raises(AgeError):

# # #         validate(10)
# # import pytest

# # @pytest.fixture
# # def user():

# #     return {
# #         "username": "yes",
# #         "password": "1234"
# #     }


# # def test_login(user):

# #     assert user["username"] == "yes"


# # def test_logout(user):

# #     assert user["password"] == "1234"
# import pytest

# class Database:

#     def connect(self):

#         return "Connected"


# @pytest.fixture
# def db():

#     database = Database()

#     return database


# def test_database(db):

#     assert db.connect() == "Connected"
import pytest

@pytest.fixture
def numbers():

    return [10, 20, 30]


def test_sum(numbers):

    assert sum(numbers) == 60


def test_length(numbers):

    assert len(numbers) == 3