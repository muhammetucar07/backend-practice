from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)

engine = create_engine("sqlite:///users.db")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# CREATE
new_user = User(name="Ali", email="ali@example.com")
session.add(new_user)
session.commit()

# READ
users = session.query(User).all()
for u in users:
    print(u.id, u.name, u.email)

# UPDATE
user = session.query(User).first()
user.name = "Ali Veli"
session.commit()

# DELETE
session.delete(user)
session.commit()
