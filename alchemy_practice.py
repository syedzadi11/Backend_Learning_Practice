from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# --------connection----------
engine = create_engine(
    'mysql+pymysql://root:@localhost/alchemy practice'
)

Base = declarative_base()

# -----------table(model)----------
class Student(Base):
    __tablename__ = "student"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    age = Column(Integer)

# ---------table_create----------
Base.metadata.create_all(engine)
print("Table Created")

# ---------Insert data------------
Session = sessionmaker(bind=engine)
session = Session()

student = Student(name="ali", age=20)
session.add(student)
session.commit()
print("Data Inserted")

# ---------Read Data---------------
students = session.query(Student).all()
for s in students:
    print(s.id, s.name, s.age)

# --------Update data--------------
student = session.query(Student).filter_by(id=1).first()
if student:
    student.age = 22
    session.commit()
    print("Data Updated")

# ----------Delete Data--------------
student = session.query(Student).filter_by(id=1).first()
if student:
    session.delete(student)
    session.commit()
    print("Data Deleted")
