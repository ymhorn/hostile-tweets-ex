from fetcher import CollectionFetcher
from processor import TweetProcess
from pprint import pprint

class InfoBuilder:
    def __init__(self):
        self.json = None

    def build(self,uri,DB,collection,id_column,text_column,weapon_file_path):
        final_object = []
        connection = CollectionFetcher(uri,DB)
        df = connection.list_docs_df(collection)
        process = TweetProcess(df)
        word_dict = process.word_dict(text_column)
        weapon_list = process.weapon_list(weapon_file_path)
        for index, row in df.iterrows():
            full_dict = {}
            full_dict['id'] = row[id_column]
            full_dict['original_text'] = row[text_column]
            full_dict['rarest_word'] = process.rare_word_in_tweet(word_dict,row[text_column])
            full_dict['sentiment'] = process.tweet_sentiment(row[text_column])
            full_dict['Weapons'] = process.weapon_mentioned(row[text_column],weapon_list)
            final_object.append(full_dict)
        self.json = final_object
        return final_object


# a = InfoBuilder()
# print(a.json)
# a.build('mongodb+srv://IRGC:iraniraniran@iranmaldb.gurutam.mongodb.net/',
#         'IranMalDB','tweets','_id','Text',
#         '..\data\weapon_list.txt')
# pprint(a.json)
