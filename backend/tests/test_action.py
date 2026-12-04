from .data import user_data, user_login_number, user_data_m, user_data_o, user_data_c, action_data, maction_data
from .data_def import _register_and_login


def test_create_action(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    response = client.post(
        "/action/create_action",
        json=action_data,
        headers=headers
    )
    
    assert response.status_code == 200
    assert response.json()["action"]["action"] == action_data["действие"]


def test_create_action_empty(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    response = client.post(
        "/action/create_action",
        json={},
        headers=headers
    )
    assert response.status_code in (400, 500)


def test_get_all_actions(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    response = client.get("/action/get_all", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_action_by_id(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    res = client.post("/action/create_action", json=action_data, headers=headers)
    action_id = res.json()["action"]["id"]

    response = client.get(
        f"/action/get?действие_id={action_id}",
        headers=headers
    )
    assert response.status_code == 200


def test_get_action_not_found(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    response = client.get(
        "/action/get?действие_id=999999",
        headers=headers
    )
    assert response.status_code in (400, 404, 500)


def test_delete_action(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    res = client.post("/action/create_action", json=action_data, headers=headers)
    action_id = res.json()["action"]["id"]

    delete_res = client.delete(
        f"/action/action_delete?действие_id={action_id}",
        headers=headers
    )
    assert delete_res.status_code == 200


def test_create_maction(client):
    user, headers = _register_and_login(client, user_data, user_login_number)

    act = client.post(
        "/action/create_action",
        json=action_data,
        headers=headers
    )
    
    response = client.post(
        "/maction/create",
        json=maction_data,
        headers=headers
    )
    print(response.json())
    assert response.status_code == 200


def test_get_all_mactions(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    response = client.get("/maction/get_all", headers=headers)
    assert isinstance(response.json(), list)


def test_get_maction_by_id(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    res = client.post("/maction/create", json=maction_data, headers=headers)
    if res.status_code == 200:
        maction_id = res.json()["action_log"]["id"]
        
        response = client.get(
            f"/maction/get_by_id?действие_id={maction_id}",
            headers=headers
        )
        assert response.status_code == 200


def test_delete_maction(client):
    user, headers = _register_and_login(client, user_data, user_login_number)
    
    res = client.post("/maction/create", json=maction_data, headers=headers)
    if res.status_code == 200:
        maction_id = res.json()["action_log"]["id"]
        
        delete_res = client.delete(
            f"/maction/delete?действие_id={maction_id}",
            headers=headers
        )
        assert delete_res.status_code == 200


def test_get_actions_without_token(client):
    response = client.get("/action/get_all")
    assert response.status_code == 401


def test_create_action_as_manager(client):
    login_data_m = {"номер": "79990000002", "пароль": "securepassword"}
    user, headers = _register_and_login(client, user_data_m, user_data_m)
    
    response = client.post(
        "/action/create_action",
        json=action_data,
        headers=headers
    )
    assert response.status_code == 403


def test_create_action_as_operator(client):
    login_data_o = {"номер": "79990000003", "пароль": "securepassword"}
    user, headers = _register_and_login(client, user_data_o, user_data_o)
    
    response = client.post(
        "/action/create_action",
        json=action_data,
        headers=headers
    )
    assert response.status_code == 403


def test_create_action_as_client(client):
    login_data_c = {"номер": "79990000004", "пароль": "securepassword"}
    user, headers = _register_and_login(client, user_data_c, user_data_c)
    
    response = client.post(
        "/action/create_action",
        json=action_data,
        headers=headers
    )
    assert response.status_code == 403