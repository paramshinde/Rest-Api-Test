import requests
import pytest
BaseUrl="https://reqres.in/api"
def test_get_single_user():
    response=requests.get(f"{BaseUrl}/users/2")
    assert response.status_code==200,"Status code was not 200"
    response_data=response.json()
    assert response_data['data']['id']==2
    assert response_data['data']['email']=="janet.weaver@reqres.in"
    assert "Janet" in response_data['data']['first']