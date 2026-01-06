from sqlalchemy import create_engine, Column,Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
engine = create_engine(
    "mysql+pymysql://root:@localhost:3306/rs_practice",
    echo=True
)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# ----------Table(Model)-----------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(50))


    posts = relationship("Post", back_populates="user")

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    user_id = Column(Integer,ForeignKey("users.id"))
     
    user = relationship("User", back_populates="posts")

Base.metadata.create_all(engine) 


# -------------insert data----------------
user1 = User(name="syeda")

post1 = Post(title="First post", user=user1)
post2 = Post(title="second Post", user=user1)

session.add_all([user1, post1, post2])
session.commit()
     


