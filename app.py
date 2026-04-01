import os

import tweepy
from dotenv import load_dotenv
from tweepy.errors import Forbidden, HTTPException, TweepyException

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

client = tweepy.Client(
	consumer_key=consumer_key,
	consumer_secret=consumer_secret,
	access_token=access_token,
	access_token_secret=access_secret,
)

try:
	me = client.get_me(user_auth=True)
	if not me.data:
		raise RuntimeError("Twitter authentication succeeded but no user profile was returned.")
	print(f"Authenticated as @{me.data.username}")
except TweepyException as exc:
	raise RuntimeError(f"Twitter authentication failed: {exc}") from exc

try:
	timeline = client.get_home_timeline(
		user_auth=True,
		max_results=10,
		tweet_fields=["created_at", "text"],
	)
	if timeline.data:
		for tweet in timeline.data:
			print(tweet.text)
	else:
		print("Timeline request succeeded, but no tweets were returned.")
except Forbidden:
	print(
		"Authenticated, but your current X developer tier cannot access the v2 home timeline endpoint. "
		"Upgrade your plan or use an endpoint available to your tier."
	)
except HTTPException as exc:
	if exc.response is not None and exc.response.status_code == 402:
		print(
			"Authenticated, but your account has no X API credits for this request (402 Payment Required). "
			"Add credits or change to a plan/endpoint that is available without credits."
		)
	else:
		raise