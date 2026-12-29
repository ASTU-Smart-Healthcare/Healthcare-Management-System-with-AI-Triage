import pytest
from django.core.cache import cache
from rest_framework.test import APIClient

from accounts.models import Role, User

pytestmark = pytest.mark.django_db
PASSWORD = "Str0ng-Test-Pass!"


@pytest.fixture(autouse=True)
def reset_throttle():
    cache.clear()


def make_user(name, role=Role.PATIENT):
    return User.objects.create_user(name, f"{name}@example.com", PASSWORD, role=role)


def client_for(name):
    client = APIClient()
    response = client.post("/api/auth/login/", {"username": name, "password": PASSWORD})
    client.credentials(HTTP_AUTHORIZATION=f"Token {response.data['token']}")
    return client


def test_register_always_creates_patient():
    response = APIClient().post("/api/auth/register/", {
        "username": "abebe", "email": "abebe@example.com",
        "password": PASSWORD, "role": "admin"})
    assert response.status_code == 201
    user = User.objects.get(username="abebe")
    assert user.role == Role.PATIENT
    assert user.password.startswith("argon2")


def test_weak_password_and_duplicate_email_rejected():
    make_user("first")
    response = APIClient().post("/api/auth/register/", {
        "username": "second", "email": "FIRST@example.com", "password": PASSWORD})
    assert "email" in response.data
    response = APIClient().post("/api/auth/register/", {
        "username": "third", "email": "third@example.com", "password": "123"})
    assert "password" in response.data


def test_wrong_password_rejected():
    make_user("sara")
    response = APIClient().post("/api/auth/login/", {"username": "sara", "password": "nope"})
    assert response.status_code == 400


def test_me_and_logout():
    make_user("sara")
    client = client_for("sara")
    assert client.get("/api/auth/me/").data["role"] == "patient"
    assert client.post("/api/auth/logout/").status_code == 204
    assert client.get("/api/auth/me/").status_code == 401


def test_only_admin_manages_users():
    make_user("boss", Role.ADMIN)
    patient = make_user("pat")
    assert client_for("pat").get("/api/users/").status_code == 403
    admin = client_for("boss")
    response = admin.post("/api/users/", {
        "username": "drhana", "email": "hana@example.com",
        "password": PASSWORD, "role": "doctor"})
    assert response.status_code == 201
    assert response.data.get("password") is None
    assert admin.patch(f"/api/users/{patient.id}/", {"role": "pharmacist"}).status_code == 200


def test_admin_cannot_change_own_role():
    boss = make_user("boss", Role.ADMIN)
    response = client_for("boss").patch(f"/api/users/{boss.id}/", {"role": "patient"})
    assert response.status_code == 400


def test_deactivated_user_loses_access():
    user = make_user("sara")
    client = client_for("sara")
    user.is_active = False
    user.save()
    assert client.get("/api/auth/me/").status_code == 401


def test_login_is_rate_limited():
    client = APIClient()
    codes = [client.post("/api/auth/login/", {"username": "x", "password": "y"}).status_code
             for _ in range(11)]
    assert codes[-1] == 429


def test_superuser_is_admin():
    assert User.objects.create_superuser("root", "root@example.com", PASSWORD).role == Role.ADMIN
