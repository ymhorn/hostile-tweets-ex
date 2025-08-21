import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from fetcher import CollectionFetcher
from processor import TweetProcess
import pandas
import pymongo


a = CollectionFetcher('mongodb+srv://IRGC:iraniraniran@iranmaldb.gurutam.mongodb.net/','IranMalDB')

b = a.list_docs_df('tweets')

c = TweetProcess(b)

d = c.word_dict('Text')

e = []

with open('C:\\Users\\Yisroel Meir\\PycharmProjects\\hostile-tweets-ex\\data\\weapon_list.txt') as f:
    for p in f:
        p = p.strip('\n')
        e.append(p)



ls = []
for index, row in b.iterrows():
    dic1 = {}
    dic1['Rare'] = c.rare_word_in_tweet(d,row['Text'])
    # dic1['Sent'] = c.tweet_sentiment(row['Text'])
    dic1['wea'] = c.weapon_mentioned(row['Text'],e)
    ls.append(dic1)

# print(ls)

print(b)