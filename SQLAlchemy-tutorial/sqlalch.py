from sqlalchemy import create_engine, ForeignKey, String, Integer, Column
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import uuid

# creating user class
Base = declarative_base()

def generate_uuid():
    return str(uuid.uuid4())


class users(Base):
    __tablename__ = "users"
    userID = Column("userID", String, primary_key=True, default=generate_uuid)
    fname = Column("fname", String)
    lname = Column("lname", String)
    profileName = Column("profileName", String)
    email = Column("email", String)

    def __init__(self, fname, lname, profileName, email):
        self.fname = fname
        self.lname = lname
        self.profileName = profileName
        self.email = email
    
class posts(Base):
    __tablename__ = "posts"
    postID = Column("postID", String, primary_key=True, default=generate_uuid)
    userID = Column("userID", String, ForeignKey("users.userID"))
    postContent = Column("postContent", String)

    def __init__(self, userID, postContent):
        self.userID = userID
        self.postContent = postContent

class likes(Base):
    __tablename__ = "likes"
    linkedID = Column("linkID", String, primary_key=True, default=generate_uuid)
    userID = Column("userID", String, ForeignKey("users.userID"))
    postID = Column("postID", String, ForeignKey("posts.postID"))

    def __init__(self, userID, postID):
        self.userID = userID
        self.postID = postID


"""
CREATE A USER
"""
def addUser(session, fname, lname, profileName, email):
    # query to finds if email addres is in users in DB
    exist = session.query(users). filter(users.email==email).all()

    if len(exist)>0:
        print("email addres already exist")
    else:
        # creation of user
        user = users(fname, lname, profileName, email)

        #adding user to staging area
        session.add(user)

        #pushing user(all things from staging) to DB
        session.commit()
        print("user added to DB")


"""
CREATE A POST
"""
def addPost(session, userID, postContent):
    post = posts(userID, postContent)
    session.add(post)
    session.commit()
    print("new Post added")

"""
CREATE A LIKE
"""
def addlike(session, userID, postID):
    like = likes(userID, postID)
    session.add(like)
    session.commit()
    print("new like added")


# Creation of sqllite DB
db = "sqlite:///socialDB.db"
engine = create_engine(db)
Base.metadata.create_all(bind=engine)

# Session creation
Session = sessionmaker(bind=engine)
session = Session()

#addUser(session, "Clark", "Kent", "CK123", "CK@gmail.com")
#addPost(session, "2f750c92-d006-4bda-8aa6-6f428d40a59b", "So meet up")

# get all posts of certain user
posts_of_user = session.query(posts).filter(posts.userID=="2f750c92-d006-4bda-8aa6-6f428d40a59b")
postsContent_of_user= [p.postContent for p in posts_of_user]
print(postsContent_of_user)


#add a like to some post
USERID = "2f750c92-d006-4bda-8aa6-6f428d40a59b"
POSTID = "b02fa695-e800-4cff-8be0-4e4333e2871e"

# addlike(session, USERID, POSTID)


#counting likes under post
post_likes = session.query(likes).filter(likes.postID==POSTID).all()
print(len(post_likes))

user_like_post= session.query(users, likes).filter(likes.postID==POSTID).filter(likes.userID == users.userID).all()
for u in user_like_post:
    print(u["users"].fname, u["users"].lname)