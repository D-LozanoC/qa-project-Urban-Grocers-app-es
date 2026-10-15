import data
import sender_stand_request as ssr

response = ssr.create_user(data.user_body)
auth_token = ssr.get_auth_token(response)
headers_with_auth_token = ssr.get_header_with_auth_token(auth_token)

def get_kit_body(kit_name):
    return {
        "name" : kit_name
    }

def positive_assert(kit_body):
    response = ssr.create_kit(kit_body, headers_with_auth_token)
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]

def negative_assert(kit_body):
    response = ssr.create_kit(kit_body, headers_with_auth_token)
    assert response.status_code == 400

# Test 1
def test_kit_name_with_1_character():
    positive_assert(get_kit_body("a"))

# Test 2
def test_kit_name_with_511_characters():
    positive_assert(get_kit_body("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC"))

# Test 3
def test_kit_name_with_0_characters():
    negative_assert(get_kit_body(""))

# Test 4
def test_kit_name_with_512_characters():
    negative_assert(get_kit_body("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcD"))

# Test 5
def test_kit_name_with_special_characters():
    positive_assert(get_kit_body("\"№%@\","))

# Test 6
def test_kit_name_with_spaces():
    positive_assert(get_kit_body(" A Aaa"))

# Test 7
def test_kit_name_with_numbers():
    positive_assert(get_kit_body("123"))

# Test 8
def test_kit_name_without_parameter():
    negative_assert({})

# Test 9
def test_kit_name_more_than_1_letter():
    negative_assert(get_kit_body(123))