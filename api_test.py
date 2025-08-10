import requests
#calculator
url = "http://localhost:8000/calculator"

payloads = [
    {"operand1": 5, "operand2": 2, "operation": "add"},
    {"operand1": 5, "operand2": 2, "operation": "subtract"},
    {"operand1": 5, "operand2": 2, "operation": "multiply"},
    {"operand1": 5, "operand2": 2, "operation": "devide"},
    {"operand1": 5, "operand2": 0, "operation": "devide"}  # division by zero
]

for data in payloads:
    resp=requests.post(url,json=data)
    print("Input:", data)
    print("Status code:", resp.status_code)
    print("Response:", resp.json())
    print("-" * 20)

#multiply
url = "http://localhost:8000/multiply"
data = {"a":10,"b":12}
r=requests.post(url,json=data)
print(r.status_code,r.json())

#Registration
url = "http://localhost:8000/register"

# Success
payload = {"username": "carol", "email": "carol@example.com", "password": "longenough"}
print(requests.post(url, json=payload).json())

payload = {"username": "saran", "email": "saran@example.com", "password": "longenough"}
print(requests.post(url, json=payload).json())

# Invalid password
payload = {"username": "dan", "email": "dan@example.com", "password": "short"}
print(requests.post(url, json=payload).json())

# Invalid email
payload = {"username": "eve", "email": "notanemail", "password": "somelongpassword"}
print(requests.post(url, json=payload).json())

# Get all users
print(requests.get("http://localhost:8000/users").json())