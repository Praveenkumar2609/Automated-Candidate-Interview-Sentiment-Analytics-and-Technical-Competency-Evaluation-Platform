import hashlib
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

users = []


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def generate_token(email: str) -> str:
    return hashlib.sha256(f"token-{email}".encode('utf-8')).hexdigest()


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send(200, {'ok': True})

    def do_GET(self):
        if self.path == '/':
            self._send(200, {'message': 'Backend scaffold is running'})
            return
        self._send(404, {'detail': 'Not found'})

    def do_POST(self):
        length = int(self.headers.get('Content-Length', '0'))
        raw = self.rfile.read(length).decode('utf-8')
        payload = json.loads(raw) if raw else {}

        if self.path == '/api/auth/register':
            email = payload.get('email')
            password = payload.get('password')
            if not email or not password:
                self._send(400, {'detail': 'Email and password are required'})
                return

            existing = any(user['email'] == email for user in users)
            if existing:
                self._send(400, {'detail': 'Email already registered'})
                return

            user = {
                'full_name': payload.get('full_name', ''),
                'email': email,
                'role': payload.get('role', 'candidate'),
                'password': hash_password(password)
            }
            users.append(user)
            token = generate_token(email)
            self._send(201, {'access_token': token, 'token_type': 'bearer', 'user': {
                'full_name': user['full_name'],
                'email': user['email'],
                'role': user['role']
            }})
            return

        if self.path == '/api/auth/login':
            email = payload.get('email')
            password = payload.get('password')
            user = next((u for u in users if u['email'] == email), None)
            if not user or hash_password(password) != user.get('password'):
                self._send(401, {'detail': 'Incorrect email or password'})
                return
            token = generate_token(email)
            self._send(200, {'access_token': token, 'token_type': 'bearer', 'user': {
                'full_name': user['full_name'],
                'email': user['email'],
                'role': user['role']
            }})
            return

        self._send(404, {'detail': 'Not found'})


if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8000), Handler)
    print('Simple backend server running on http://localhost:8000')
    server.serve_forever()
