# mongo db connection
# from pymongo import MongoClient

# client = MongoClient('localhost', 27017)

# db = client['fenrir']

# coll = db['names']

from pymongo import MongoClient
import os

MONGO_HOST = os.environ.get('MONGO_HOST', 'localhost')
MONGO_PORT = int(os.environ.get('MONGO_PORT', 27017))
MONGO_DB   = os.environ.get('MONGO_DB', 'fenrir')

client = MongoClient(MONGO_HOST, MONGO_PORT)
db = client['MONGO_DB']
coll = db['names']
