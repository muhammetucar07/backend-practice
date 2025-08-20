from http.server import BaseHTTPRequestHandler, HTTPServer
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
import json, re

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)

engine = create_engine("sqlite:///users_project.db")
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

class UserAPIHandler(BaseHTTPRequestHandler):
    def _send_json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):
        if self.path == "/users":
            users = session.query(User).all()
            self._send_json([{"id": u.id, "name": u.name, "email": u.email} for u in users])
        else:
            self._send_json({"error": "Not found"}, 404)

    def do_POST(self):
        if self.path == "/users":
            content_length = int(self.headers['Content-Length'])
            post_data = json.loads(self.rfile.read(content_length))
            new_user = User(name=post_data["name"], email=post_data["email"])
            session.add(new_user)
            session.commit()
            self._send_json({"message": "User created"}, 201)

    def do_DELETE(self):
        match = re.match(r"^/users/(\d+)$", self.path)
        if match:
            user_id = int(match.group(1))
            user = session.query(User).filter_by(id=user_id).first()
            if user:
                session.delete(user)
                session.commit()
                self._send_json({"message": "User deleted"})
            else:
                self._send_json({"error": "User not found"}, 404)
        else:
            self._send_json({"error": "Invalid endpoint"}, 404)

server = HTTPServer(("localhost", 8002), UserAPIHandler)
print("Server running at http://localhost:8002")
server.serve_forever()
