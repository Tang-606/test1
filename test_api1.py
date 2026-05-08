import pytest
import requests
from test_api import session

url = "https://fakestoreapi.com"




@pytest.fixture(scope="module")
def session():
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    yield session
    session.close()

class TestProducts:
    def test_all_products(self, session):
        res = session.get(f"{url}/products")
        assert res.status_code in [200, 201]
        data = res.json()
        assert isinstance(data,list)
        for product in data:
            assert 'id' in product
            assert 'title' in product
            assert 'price' in product

class TestLogin:
    def test_login(self,session):
        name = {
            "username": "johnd",
            "password": "m38rmF$"
        }
        res = session.post(f"{url}/auth/login", json=name)
        token = res.json().get("token")
        assert token is not None

    def test_login_wrong(self, session):
        """错误密码登录 - 应返回401或403"""
        login_data = {
            "username": "johnd",
            "password": "12345"
        }
        resp = session.post(f"{url}/auth/login", json=login_data)
        assert resp.status_code in [401, 403]

class Testshoppingcar:
    def test_all_car(self,session):
        res = session.get(f"{url}/carts")
        assert res.status_code in [200, 201]
        data = res.json()
        assert isinstance(data,list)
        for cart in data:
            assert 'id' in cart
            assert 'userId' in cart
            assert 'date' in cart

    def test_delete(self,session):
        res = session.delete(f"{url}/carts/1")
        assert res.status_code in [200, 204]

class TestError:
    @pytest.mark.parametrize("ID", [0, 999, "abc"])
    def test_wrong_ID(self, session, ID):
        res = session.get(f"{url}/products/{ID}")
        assert res.status_code in [200,400, 404]

    def test_invalid_endpoint(self, session):
        res = session.get(f"{url}/123123123")
        assert res.status_code == 404

if __name__ == '__main__':
    pytest.main(["-v", __file__])