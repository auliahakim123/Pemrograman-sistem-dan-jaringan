# import requests

# data = {"title": "belajar HTTP", "body": "contoh", "userId": 1}

# res = requests.post("https://jsonplaceholder.typicode.com/posts/1", json=data)
# print(res.status_code)
# print(res.json())  # Bukan 'prints', harus 'print'

# get_response = requests.get("https://jsonplaceholder.typicode.com/users")
# print("=== GET /users ===")
# print("Status Code:", get_response.status_code)
# print("Headers:", get_response.headers)
# print("Body:", get_response.json())
# print("\n")

# user_data = {
#     "name": "John Doe",
#     "username": "johndoe",
#     "email": "johndoe@example.com"}
   
# post_response = requests.post("https://jsonplaceholder.typicode.com/users", json=user_data)
# print("=== POST /users ===")
# print("Status Code:", post_response.status_code)
# print("Headers:", post_response.headers)
# print("Body:", post_response.json())
from flask import Flask, request, jsonify

app = Flask(__name__)

# Tempat penyimpanan data monitoring
monitoring_data = []

@app.route('/')
def home():
    return "Server Monitoring Aktif!"

@app.route('/monitor', methods=['POST'])
def monitor():
    data = request.get_json()
    monitoring_data.append(data)
    return jsonify({"status": "Data diterima", "data": data}), 201

@app.route('/status', methods=['GET'])
def status_all():
    return jsonify(monitoring_data), 200

@app.route('/status/<hostname>', methods=['GET'])
def status_hostname(hostname):
    filtered = [item for item in monitoring_data if item['hostname'] == hostname]
    if not filtered:
        return jsonify({"error": "Hostname tidak ditemukan"}), 404
    return jsonify(filtered), 200

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)



