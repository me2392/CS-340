# CRUD Python module for the Austin Animal Center (AAC) data in MongoDB.
# The AnimalShelter class handles create, read, update, and delete for the
# animals collection in the aac database.

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password, host='localhost', port=27017,
                 db='aac', collection='animals'):
        """
        Connects to MongoDB with the login passed in.
        Host, port, database, and collection default to the Codio setup
        but can be changed if the database moves.
        """
        try:
            # timeout so a bad login or stopped server fails in 5 seconds instead of hanging
            self.client = MongoClient('mongodb://%s:%s@%s:%d' % (username, password, host, port),
                                      serverSelectionTimeoutMS=5000)
            self.client.admin.command('ping')  # check the connection right away
            self.database = self.client[db]
            self.collection = self.database[collection]
        except PyMongoError as e:
            raise ConnectionError("Could not connect to MongoDB: %s" % e)  # clear message for the caller

    def create(self, data):
        """
        C in CRUD. Inserts one document.
        Returns True if the insert worked, otherwise False.
        """
        if data is not None and isinstance(data, dict) and data:  # make sure there is data and it is a dictionary
            try:
                self.collection.insert_one(data)  # insert the document into the animals collection
                return True  # insert worked
            except PyMongoError as e:
                print("Insert failed:", e)  # show what went wrong
                return False  # insert did not work
        else:
            print("Nothing to save, data must be a non-empty dictionary")  # bad or empty input
            return False

    def read(self, query, projection=None):
        """
        R in CRUD. Finds every document that matches the query.
        An empty query {} returns all documents. The optional projection
        picks which fields come back, like {"_id": 0} to leave out the id.
        Returns a list, or an empty list if the read fails.
        """
        if query is not None and isinstance(query, dict):  # make sure the query is a dictionary
            if projection is not None and not isinstance(projection, dict):
                print("Projection must be a dictionary")  # bad projection input
                return []
            try:
                cursor = self.collection.find(query, projection)  # find all documents that match the query
                return list(cursor)  # turn the cursor into a list and return it
            except PyMongoError as e:
                print("Read failed:", e)  # show what went wrong
                return []  # return an empty list if the read fails
        else:
            print("Query must be a dictionary")  # bad or empty input
            return []

    def update(self, query, new_values):
        """
        U in CRUD. Changes every document that matches the query.
        new_values uses MongoDB update syntax, like {"$set": {"outcome_type": "Transfer"}}.
        Returns the number of documents changed.
        """
        if query is not None and isinstance(query, dict) and new_values is not None and isinstance(new_values, dict) and new_values:  # both must be dictionaries
            try:
                result = self.collection.update_many(query, new_values)  # change every document that matches the query
                return result.modified_count  # number of documents changed
            except PyMongoError as e:
                print("Update failed:", e)  # show what went wrong
                return 0  # nothing was changed
        else:
            print("Query and new values must be dictionaries")  # bad or empty input
            return 0

    def delete(self, query):
        """
        D in CRUD. Removes every document that matches the query.
        An empty query is refused so the whole collection can't be wiped by mistake.
        Returns the number of documents removed.
        """
        if query is not None and isinstance(query, dict) and query:  # make sure the query is a dictionary and not empty so the whole collection is not wiped
            try:
                result = self.collection.delete_many(query)  # remove every document that matches the query
                return result.deleted_count  # number of documents removed
            except PyMongoError as e:
                print("Delete failed:", e)  # show what went wrong
                return 0  # nothing was removed
        else:
            print("Query must be a non-empty dictionary")  # bad or empty input
            return 0
