from db import db
#from models.item import ItemModel
#from models.store import StoreModel

class ItemModel(db.Model):
    __tablename__ = "items"
    id = db.Column(db.String, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(255))
    price = db.Column(db.Float(precision=2), nullable=False)
    #Every item has a stor associated with it, and the store_id column is used to establish a relationship between the ItemModel and the StoreModel. The store_id column is defined as a foreign key that references the id column in the stores table, which means that each item must be associated with a valid store. This allows us to maintain data integrity and ensure that every item is linked to an existing store in our database >oNE TO MANY RELATIONSHIP
    store_id = db.Column(db.Integer, db.ForeignKey("stores.id"), unique=False, nullable=False)
    #db.ForeignKey("stores.id") specifies that the store_id column in the items table is a foreign key that references the id column in the stores table. This establishes a relationship between the two tables, allowing us to associate each item with a specific store. The unique=False argument indicates that multiple items can be associated with the same store, while nullable=False ensures that every item must have a valid store_id value, preventing the creation of items without an associated store.

    store = db.relationship("StoreModel", back_populates="items")
    #The store attribute is defined as a relationship to the StoreModel, allowing us to easily access the associated store for each item. The back_populates="items" argument indicates that the relationship is bidirectional, meaning that we can also access the items associated with a store from the StoreModel using the items attribute. This setup allows for efficient querying and retrieval of related data between items and stores in our database.

    tags = db.relationship("TagModel", secondary="item_tags", back_populates="items")
