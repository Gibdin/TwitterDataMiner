import os

import tweepy
from dotenv import load_dotenv
from tweepy import OAuthHandler

load_dotenv()

consumer_key = os.getenv("TWITTER_CONSUMER_KEY")
consumer_secret = os.getenv("TWITTER_CONSUMER_SECRET")
access_token = os.getenv("TWITTER_ACCESS_TOKEN")
access_secret = os.getenv("TWITTER_ACCESS_SECRET")

missing = [
	name
	for name, value in {
		"TWITTER_CONSUMER_KEY": consumer_key,
		"TWITTER_CONSUMER_SECRET": consumer_secret,
		"TWITTER_ACCESS_TOKEN": access_token,
		"TWITTER_ACCESS_SECRET": access_secret,
	}.items()
	if not value
]

if missing:
	raise RuntimeError(
		"Missing required environment variables: " + ", ".join(missing)
	)

auth = OAuthHandler(consumer_key, consumer_secret)
auth.set_access_token(access_token, access_secret)

api = tweepy.API(auth)