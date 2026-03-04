from flask.views import MethodView
from flask_smorest import Blueprint, abort
from sqlalchemy.exc import SQLAlchemyError
from db import db
from .blocklist import BLOCKLIST
from passlib.hash import pbkdf2_sha256
from schemas import UserSchema
from models import UserModel
from flask_jwt_extended import create_access_token, get_jwt, get_jwt_identity,create_refresh_token, jwt_required
#from flask_jwt_extended import create_access_token # This import is not used in the provided code snippet, but it is commonly used for generating JWT tokens after user authentication. You may want to implement a login endpoint where this function would be utilized to create access tokens for authenticated users.

blp = Blueprint("Users", "users", description="Operations on users")

@blp.route("/register")
class UserRegister(MethodView):
    @blp.arguments(UserSchema)
    @blp.response(201, UserSchema)
    def post(self, user_data):
        if UserModel.query.filter(UserModel.username == user_data["username"]).first():
            abort(409, message="A user with that username already exists.")

        user = UserModel(
            username=user_data["username"],
            password=pbkdf2_sha256.hash(user_data["password"]),
        )
        db.session.add(user)
        db.session.commit()

        return user
    
@blp.route("/login")
class UserLogin(MethodView):
    @blp.arguments(UserSchema)
    def post(self, user_data):
        #user = UserModel.query.filter(
        #    UserModel.username == user_data["username"]
        #).first() is checking if the user exists in the database by filtering the UserModel based on the provided username. If a user with the specified username is found, it will be stored in the variable 'user'. If no such user exists, 'user' will be None.
        user = UserModel.query.filter(
            UserModel.username == user_data["username"]
        ).first()

        if user and pbkdf2_sha256.verify(user_data["password"], user.password): #user must exist and the provided password must match the hashed password stored in the database. The pbkdf2_sha256.verify function is used to compare the plaintext password provided by the user with the hashed password stored in the database. If both conditions are satisfied, it means the user has provided valid credentials.
            access_token = create_access_token(identity=str(user.id), fresh=True)
            refresh_token = create_refresh_token(identity=str(user.id))
            return {"access_token": access_token, "refresh_token": refresh_token}, 200

        abort(401, message="Invalid credentials.")

@blp.route("/refresh")
class TokenRefresh(MethodView):
    @jwt_required(refresh=True)
    def post(self):
        current_user = get_jwt_identity()
        new_token = create_access_token(identity=current_user, fresh=False)
        jti = get_jwt()["jti"]
        BLOCKLIST.add(jti)
        return {"access_token": new_token}, 200
    
@blp.route("/logout")
class UserLogout(MethodView):
    def post(self):
        jti = get_jwt()["jti"]
        BLOCKLIST.add(jti)
        return {"message": "Successfully logged out"}, 200


@blp.route("/user/<int:user_id>")
class User(MethodView):
    @blp.response(200, UserSchema)
    def get(self, user_id):
        user = UserModel.query.get_or_404(user_id)
        return user

    @blp.response(200, {"message": "User deleted."})
    def delete(self, user_id):
        user = UserModel.query.get_or_404(user_id)
        db.session.delete(user)
        db.session.commit()
        return {"message": "User deleted."}, 200
