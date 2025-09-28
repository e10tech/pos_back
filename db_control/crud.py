from sqlalchemy.orm import sessionmaker
from .connect_MySQL import engine
from .mymodels_MySQL import User

Session = sessionmaker(bind=engine)


def create_user(name):
    session = Session()
    new_user = User(name=name)
    session.add(new_user)
    session.commit()
    session.close()
    return new_user


def get_users():
    session = Session()
    users = session.query(User).all()
    session.close()
    return users
