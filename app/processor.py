import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

class TweetProcess:
    def __init__(self,data_frame):
        self.df = data_frame

    def word_dict(self,text_column):
        all_words = []
        for text in self.df[text_column]:
            all_words.append(text.split(' '))
        dict_of_words = {}
        for i in all_words:
            for j in i:
                if j in dict_of_words:
                    dict_of_words[j] += 1
                else:
                    dict_of_words[j] = 1
        return dict_of_words

    @staticmethod
    def rare_word_in_tweet(values_dict,tweet_text):
        word_list = tweet_text.split(' ')
        rare_word = word_list[0]
        for word in word_list:
            if values_dict[word] < values_dict[rare_word]:
                rare_word = word
        return rare_word

    @staticmethod
    def tweet_sentiment(tweet_text):
        nltk.download('vader_lexicon')
        score = SentimentIntensityAnalyzer().polarity_scores(tweet_text)
        if score['compound'] > 0.5:
            return 'Positive'
        elif score['compound'] < -0.5:
            return 'Negative'
        else:
            return 'Neutral'

    @staticmethod
    def weapon_mentioned(tweet_text,weapon_list):
        weapon = ' '
        word_list = tweet_text.split(' ')
        for word in word_list:
            if word in weapon_list:
                weapon = word
                return weapon
        return weapon

    @staticmethod
    def weapon_list(path):
        w_list = []
        with open(path) as f:
            for weapon in f:
                weapon = weapon.strip('\n')
                w_list.append(weapon)
        return w_list