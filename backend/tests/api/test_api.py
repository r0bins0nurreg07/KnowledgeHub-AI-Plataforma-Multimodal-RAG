from conftest import auth_headers


def test_registro_y_login(client):
    data = {"username": "ana", "email": "ana@example.com", "password": "Prueba12345"}

    assert client.post("/auth/register", json=data).status_code == 201
    assert client.post("/auth/register", json=data).status_code == 400

    login = client.post("/auth/login", json=data)
    assert login.status_code == 200
    assert login.json()["access_token"]


def test_datos_invalidos_responden_400(client):
    response = client.post(
        "/auth/register",
        json={"username": "ana", "email": "no-es-correo", "password": "123"},
    )

    assert response.status_code == 400
    assert "email" in response.json()["detail"]


def test_crud_de_workspaces(client, deleted_vectors):
    headers = auth_headers(client)

    created = client.post("/workspaces", json={"name": "RRHH"}, headers=headers)
    assert created.status_code == 201
    url = f"/workspaces/{created.json()['id']}"

    renamed = client.patch(url, json={"name": "Talento"}, headers=headers)
    assert renamed.json()["name"] == "Talento"

    assert client.delete(url, headers=headers).status_code == 204
    assert client.get(url, headers=headers).status_code == 404
    assert [str(i) for i in deleted_vectors] == [created.json()["id"]]


def test_un_usuario_no_accede_a_workspaces_ajenos(client):
    owner = auth_headers(client, "ana")
    other = auth_headers(client, "beto")
    workspace = client.post("/workspaces", json={"name": "Privado"}, headers=owner).json()

    response = client.get(f"/workspaces/{workspace['id']}", headers=other)

    assert response.status_code == 403
