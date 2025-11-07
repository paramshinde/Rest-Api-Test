import requests
import pytest
#defining base url
BaseUrl="https://reqres.in/api"
def test_get_single_user():
    #1-sending get request
    response=requests.get(f"{BaseUrl}/users/2")
    #2-checking status code(200-0k)
    assert response.status_code==200,"Status code was not 200"
    #3- parsing the json response
    response_data=response.json()
    #print(response_data)
    #4-check the data
    assert response_data['data']['id']==2
    assert response_data['data']['email']=="janet.weaver@reqres.in"
    assert "Janet" in response_data['data']['first']

def test_create_user_post():
    #1-new user data
    payload={
        "name":"Morpheus",
        "job":"Leader"
    }
    #2-sending the post request
    response=response.post(f"{BaseUrl}/users",data=payload)
    #3-check the status code
    assert response.status_code==201,"Status code was not 201"
    #4-check response body
    response_data=response.json()
    assert response_data["name"]==payload['name']
    assert response_data["job"]==payload['job']
    assert "id" in response_data
    
    