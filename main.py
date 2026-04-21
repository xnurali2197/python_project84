class RestClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, endpoint, params=None):
        url = self.base_url + endpoint
        response = self.session.get(url, params=params)
        return response.json()

    def post(self, endpoint, data=None, json=None):
        url = self.base_url + endpoint
        response = self.session.post(url, data=data, json=json)
        return response.json()

    def put(self, endpoint, data=None, json=None):
        url = self.base_url + endpoint
        response = self.session.put(url, data=data, json=json)
        return response.json()

    def delete(self, endpoint, params=None):
        url = self.base_url + endpoint
        response = self.session.delete(url, params=params)
        return response.json()

    def patch(self, endpoint, data=None, json=None):
        url = self.base_url + endpoint
        response = self.session.patch(url, data=data, json=json)
        return response.json()

    def head(self, endpoint, params=None):
        url = self.base_url + endpoint
        response = self.session.head(url, params=params)
        return response

    def options(self, endpoint, params=None):
        url = self.base_url + endpoint
        response = self.session.options(url, params=params)
        return response

import requests
import json

class RestClientError(Exception):
    pass

class RestClientBadRequest(RestClientError):
    pass

class RestClientUnauthorized(RestClientError):
    pass

class RestClientForbidden(RestClientError):
    pass

class RestClientNotFound(RestClientError):
    pass

class RestClientInternalServerError(RestClientError):
    pass

class RestClientBadGateway(RestClientError):
    pass

class RestClientServiceUnavailable(RestClientError):
    pass

def main():
    base_url = "https://jsonplaceholder.typicode.com"
    client = RestClient(base_url)
    try:
        response = client.get("/posts")
        print(json.dumps(response, indent=4))
    except RestClientError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()