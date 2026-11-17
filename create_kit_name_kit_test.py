
import data
import sender_stand_request

def get_kit_body(kit_name):
    current_kit_body = data.kit_body.copy()
    current_kit_body["name"] = kit_name
    return current_kit_body

def get_new_user_token():
    response = sender_stand_request.post_new_user(data.user_body)

    assert response.status_code == 201, (
        f"No se pudo crear el usuario. "
        f"Código: {response.status_code}. "
        f"Respuesta: {response.text}"
    )

    response_body = response.json()
    return response_body["authToken"]

def positive_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body,get_new_user_token())
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]

def negative_assert_code_400(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())
    assert response.status_code == 400

def test1_create_a_kit_with_a_letter():
    current_kit_body = get_kit_body("a")
    positive_assert(current_kit_body)

def test2_create_a_kit_with_511_characters():
    current_kit_body = get_kit_body("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC")
    positive_assert(current_kit_body)

def test3_create_a_kit_with_zero_characters():
    current_kit_body = get_kit_body("")
    negative_assert_code_400(current_kit_body)

def test4_create_a_kit_with_512_characters():
    current_kit_body = get_kit_body("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcD")
    negative_assert_code_400(current_kit_body)

def test5_create_a_kit_with_special_characters():
    current_kit_body = get_kit_body("№%@,")
    positive_assert(current_kit_body)

def test6_create_a_kit_with_spaces_between_characters():
    current_kit_body = get_kit_body("A Aaa")
    positive_assert(current_kit_body)

def test7_create_a_kit_with_numbers():
    current_kit_body = get_kit_body("123")
    positive_assert(current_kit_body)

def test8_create_a_kit_with_empty_kit_body():
    negative_assert_code_400({})

def test9_create_a_kit_with_a_different_parameter():
    current_kit_body = get_kit_body(123)
    negative_assert_code_400(current_kit_body)