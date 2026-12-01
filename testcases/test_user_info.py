def test_get_user_info(session, base_url, login_token):
    """
    验证用户信息接口：reqres.in 的 /users/{id} 为公开接口，无需认证即可访问
    """
    url = f"{base_url}/users/2"

    response = session.get(url)

    assert response.status_code == 200
    json_data = response.json()
    assert json_data["data"]["id"] == 2
    assert json_data["data"]["email"] == "janet.weaver@reqres.in"
    assert login_token is not None