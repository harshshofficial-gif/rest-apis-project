from db import db
from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_smorest import abort
#from db import items
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from models.item import ItemModel
from schemas import ItemSchema, ItemUpdateSchema
from sqlalchemy.exc import SQLAlchemyError

blp = Blueprint("items",__name__, description="Operations on items")
#blueprints are a way to organize your Flask application into smaller, reusable components. They allow you to group related routes and views together, making your code more modular and easier to maintain.
#blueprint syntax:
#blp = Blueprint("name_of_blueprint", __name__, description="Description of the

@blp.route("/item/<string:item_id>")
#this is the route for the item resource. It will handle all requests to /item/<item_id>
#the <string:item_id> part is a variable that will be passed to the view function as an argument. This allows us to access the item_id in our view function and use it to retrieve the item from our items dictionary.

class Item(MethodView):
    @blp.response(200, ItemSchema)
    def get(self,item_id):
        # try:
        #     return items[item_id]
        # except KeyError:
        #     abort(404, message="Item not found.")

        item = ItemModel.query.get_or_404(item_id)
        return item
    
    @jwt_required()
    def delete(self, item_id):
        # try:
        #     del items[item_id]
        #     return {"message": "Item deleted successfully."}
        # except KeyError:
        #     abort(404, message="Item not found.")
        jwt = get_jwt_identity()
        if not jwt.get("is_admin"):
            abort(401, message="Admin privilege required.")

        item = ItemModel.query.get_or_404(item_id)
        db.session.delete(item)
        db.session.commit()
        return {"message": "Item deleted successfully."}
        #raise NotImplementedError("Deleting an item is not implemented yet.")
        #raise NotImplementedError("Deleting an item is not implemented yet.") is used to indicate that the functionality for deleting an item has not been implemented yet. When this line is executed, it will raise a NotImplementedError exception with the message "Deleting an item is not implemented yet." This serves as a placeholder to indicate that the delete functionality is planned but has not been developed at this time. It allows developers to acknowledge that this feature is missing and can be implemented in the future without causing confusion or errors in the current codebase.
        #By raising this exception, we can prevent any accidental deletion of items while we are still working on the implementation of the delete functionality. It also provides a clear message to anyone who tries to use the delete endpoint that this feature is not available yet, which can help manage expectations and avoid confusion for users of the API.

    @blp.arguments(ItemUpdateSchema)
    @blp.response(200, ItemSchema)
    def put(self, item_data, item_id):
        # try:
        #     item = items[item_id]
        #     item.update(item_data)
        #     return item
        # except KeyError:
        #     abort(404, message="Item not found.")

        # item = ItemModel.query.get_or_404(item_id)
        # raise NotImplementedError("Updating an item is not implemented yet.")
        
        #raise NotImplementedError("Updating an item is not implemented yet.") is used to indicate  
        #that the functionality for updating an item has not been implemented yet. When this line is executed, it will raise a NotImplementedError exception with the message "Updating an item is not implemented yet." This serves as a placeholder to indicate that the update functionality is planned but has not been developed at this time. It allows developers to acknowledge that this feature is missing and can be implemented in the future without causing confusion or errors in the current codebase.
        #By raising this exception, we can prevent any accidental updates to items while we are still working on the implementation of the update functionality. It also provides a clear message to anyone who tries to use the update endpoint that this feature is not available yet, which can help manage expectations and avoid confusion for users of the API.
        
# #How to update models with SQL Alchemy:
        item = ItemModel.query.get(item_id)
        if item:
            item.price = item_data["price"]
            item.name = item_data["name"]
            #item.store_id = item_data.get("store_id", item.store_id)
        else:
            item = ItemModel(id=item_id, **item_data) #This line creates a new instance of the ItemModel class with the specified id and the data from item_data. The **item_data syntax is used to unpack the dictionary item_data and pass its key-value pairs as keyword arguments to the ItemModel constructor. This allows us to create a new item with the provided data if an item with the specified id does not already exist in the database.

        db.session.add(item)
        db.session.commit()

        return item

@blp.route("/item")
class ItemList(MethodView):
    @blp.response(200, ItemSchema(many=True))   #the @blp.response(200, ItemSchema(many=True)) decorator is used to specify that the get method of the ItemList class will return a list of items, and each item in the list should be serialized according to the ItemSchema defined in schemas.py. The many=True argument indicates that we are returning multiple items (a list), and it tells Flask-Smorest to apply the ItemSchema to each item in the list when serializing the response. This ensures that the output will be properly formatted according to our defined schema for each item in the list when we return all items from the /item endpoint.
    def get(self):
        #return items.values()   #the get method of the ItemList class returns items.values(), which is a view object that provides a dynamic view of the values in the items dictionary. This means that when we call items.values(), we get a list-like object that contains all the item data stored in the items dictionary. By returning items.values(), we are effectively returning a list of all the items that have been created and stored in our application, which can then be serialized according to the ItemSchema when we send the response back to the client. This allows clients to retrieve a complete list of items from the /item endpoint.
        return ItemModel.query.all()

    @jwt_required(fresh=True) #the @jwt_required() decorator is used to protect the post method of the ItemList class, ensuring that only authenticated users with a valid JWT (JSON Web Token) can access this endpoint. When a client tries to access the post method, they must include a valid JWT in the Authorization header of their request. If the token is missing or invalid, the request will be denied, and an appropriate error response will be returned. This helps to secure the endpoint and restrict access to authorized users only, preventing unauthorized creation of items in the application.
    @blp.arguments(ItemSchema)
    #the @blp.arguments(ItemSchema) decorator is used to specify that the post method of the ItemList class expects input data that should be validated and deserialized according to the ItemSchema defined in schemas.py. This means that when a client sends a POST request to the /item endpoint, the input data will be automatically validated against the rules defined in ItemSchema (such as required fields and data types), and if the validation passes, the deserialized data will be passed as an argument (item_data) to the post method. If the validation fails, an appropriate error response will be returned to the client, indicating what went wrong with the input data.
    @blp.response(201, ItemSchema)
    #the @blp.response(201, ItemSchema) decorator is used to specify that
    def post(self, item_data):
    #def post(self, item_data): This line defines the post method of the ItemList class, which is responsible for handling POST requests to the /item endpoint. The item_data parameter is the deserialized input data that has been validated against the ItemSchema due to the @blp.arguments(ItemSchema) decorator. This means that when a client sends a POST request with JSON data to create a new item, the input data will be automatically processed according to the rules defined in ItemSchema, and if it is valid, it will be passed to this method as item_data for further processing (such as checking for duplicates and adding the new item to the items dictionary).
        # for item in items.values():
        #     if (
        #         item_data["name"] == item["name"]
        #         and item_data["store_id"] == item["store_id"]
        #     ):
        #         abort(400, message="Item already exists.")
        # item_id = uuid.uuid4().hex
        # item = {**item_data, "id": item_id}
        # items[item_id] = item

        item = ItemModel(**item_data)
        try:
            db.session.add(item)
            db.session.commit()
        except SQLAlchemyError: 
            abort(400, message="An error occured .")

        
        
        
        return item, 201
