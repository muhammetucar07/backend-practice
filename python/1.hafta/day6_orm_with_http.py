from http.server import BaseHTTPRequestHandler, HTTPServer
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
import json

Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True)
    title = Column(String)

engine = create_engine("sqlite:///todos.db")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/todos":
            todos = session.query(Todo).all()
            todos_list = [{"id": t.id, "title": t.title} for t in todos]
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(todos_list).encode())

server = HTTPServer(("localhost", 8001), Handler)
print("Server running at http://localhost:8001")
server.serve_forever()
