# reddit_image_fetcher.py
import os
import csv
import requests
import html
from dotenv import load_dotenv
import praw

load_dotenv()

CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
USER_AGENT = os.getenv("REDDIT_USER_AGENT", "deepfakeDetectionScript")

if not CLIENT_ID or not CLIENT_SECRET:
    raise RuntimeError("Set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET in .env")

reddit = praw.Reddit(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    user_agent=USER_AGENT
)

OUT_DIR = "reddit_images"
os.makedirs(OUT_DIR, exist_ok=True)
CSV_PATH = os.path.join(OUT_DIR, "downloaded_images.csv")

def get_full_reddit_url(post):
    return "https://www.reddit.com" + post.permalink

def download_file(url, out_path):
    # Fix common HTML entities in reddit preview URLs (&amp; -> &)
    url = html.unescape(url)
    try:
        resp = requests.get(url, stream=True, timeout=15)
        resp.raise_for_status()
        with open(out_path, "wb") as f:
            for chunk in resp.iter_content(1024 * 8):
                if chunk:
                    f.write(chunk)
        return True
    except Exception as e:
        print(f"Failed to download {url}: {e}")
        return False

def extract_reddit_image_urls(post):
    """
    Return a list of (image_url, label) for images that are actually from reddit domains
    """
    imgs = []

    # 1) If post is a reddit-hosted single image (i.redd.it) or the reddit preview image
    try:
        # Many single-image posts have post.url like https://i.redd.it/xxxx.jpg
        if post.url and "i.redd.it" in post.url:
            imgs.append((post.url, "i.redd.it"))
        # If reddit gives a preview (works for many posts)
        elif hasattr(post, "preview") and post.preview:
            # preview['images'] is a list, take the first image source
            try:
                img_src = post.preview["images"][0]["source"]["url"]
                if "i.redd.it" in img_src or "preview.redd.it" in img_src:
                    imgs.append((img_src, "preview"))
            except Exception:
                pass
    except Exception:
        pass

    # 2) If post is a gallery (multiple images), media_metadata contains images
    if getattr(post, "is_gallery", False):
        try:
            for key, meta in (post.media_metadata or {}).items():
                # Each meta usually has 's' -> { 'u': url } or 'm' keys
                if "s" in meta and "u" in meta["s"]:
                    url = meta["s"]["u"]
                    if "i.redd.it" in url or "preview.redd.it" in url:
                        imgs.append((url, f"gallery_{key}"))
        except Exception:
            pass

    # 3) If post is hosted on reddit domain (catch-all), we can still check post.url
    # but we avoid external sites like nytimes.com or youtube
    if getattr(post, "is_reddit_media_domain", False):
        # If previous checks didn't add anything, try to append post.url anyway
        if not imgs and post.url:
            imgs.append((post.url, "reddit_media_domain"))

    return imgs

def fetch_images_from_subreddit(subreddit_name="news", limit=50, sort="hot"):
    results = []
    sub = reddit.subreddit(subreddit_name)
    iterator = getattr(sub, sort)(limit=limit)

    for post in iterator:
        # Skip posts that are just links to other websites (we want Reddit-hosted images)
        image_candidates = extract_reddit_image_urls(post)
        if not image_candidates:
            # nothing reddit-hosted; skip
            continue

        reddit_post_url = get_full_reddit_url(post)
        for idx, (img_url, label) in enumerate(image_candidates):
            # make safe filename
            ext = os.path.splitext(img_url.split("?")[0])[1]
            if not ext or len(ext) > 6:
                ext = ".jpg"
            filename = f"{post.id}_{idx}{ext}"
            out_path = os.path.join(OUT_DIR, filename)
            success = download_file(img_url, out_path)
            if success:
                record = {
                    "post_id": post.id,
                    "post_title": post.title,
                    "reddit_post_url": reddit_post_url,
                    "image_source_url": img_url,
                    "saved_path": out_path,
                    "score": post.score,
                    "num_comments": post.num_comments,
                    "subreddit": subreddit_name
                }
                results.append(record)
                print(f"Saved: {out_path}  from post: {post.id}")
    # save CSV
    if results:
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=list(results[0].keys()))
            writer.writeheader()
            writer.writerows(results)
        print(f"\nSaved metadata to {CSV_PATH}")
    else:
        print("No reddit-hosted images found in the fetched posts.")
    return results

if __name__ == "__main__":
    # Example usage:
    # fetch_images_from_subreddit("news", limit=100, sort="hot")
    out = fetch_images_from_subreddit(subreddit_name="news", limit=100, sort="hot")
    print(f"Total images downloaded: {len(out)}")
