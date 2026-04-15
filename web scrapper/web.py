import requests

url="" 

response=requests.get(url=url)
#print(dir(response))
#print(response.status_code)
print(response.request.headers)