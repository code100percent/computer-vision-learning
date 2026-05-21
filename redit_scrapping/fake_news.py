import praw

reddit = praw.Reddit(
    client_id="NzBfMsiWigyhxcO66bCsLA",
    client_secret="jvql0cVViI256Qe9LXLbfIDN6SLi7w",
    user_agent="deepfakeDetection by /u/Careful_Way2411"
)

# Fetch top 10 'hot' posts from r/news
for post in reddit.subreddit("news").hot(limit=10):
    print("📰 Title:", post.title)
    print("🔗 URL:", post.url)
    print("⬆️ Upvotes:", post.score)
    print("💬 Comments:", post.num_comments)
    print("-" * 60)
