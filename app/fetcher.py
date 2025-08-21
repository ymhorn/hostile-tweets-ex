import pandas as pd
import pymongo
#
# a = pymongo.MongoClient('mongodb+srv://IRGC:iraniraniran@iranmaldb.gurutam.mongodb.net/')
#
# b = a.IranMalDB


class CollectionFetcher:
    def __init__(self,uri,DB):
        self.connection = pymongo.MongoClient(uri)
        self.DB = self.connection[DB]

    def list_docs_df(self,collection):
        list_docs = []
        for doc in self.DB[collection].find():
            list_docs.append(doc)
        df = pd.DataFrame.from_records(list_docs)
        return df

a = CollectionFetcher('mongodb+srv://IRGC:iraniraniran@iranmaldb.gurutam.mongodb.net/','IranMalDB')

print(a.list_docs_df('tweets'))