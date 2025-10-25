from instagrapi import Client
import time
import random
import sys

def log(message):
    timestamp = time.strftime("%H:%M:%S")
    print(f"[{timestamp}] {message}")
    sys.stdout.flush()

cl = Client()

try:
    log("Starting Instagram login process...")
    cl.login("username", "password")
    log("Login successful.")
except Exception as e:
    log(f"Login failed: {e}")
    sys.exit(1)

try:
    log("Fetching list of liked posts (this may take a few seconds)...")
    liked_media = cl.liked_medias(amount=100)
    total = len(liked_media)
    log(f"Fetched {total} liked posts.")
except Exception as e:
    log(f"Error fetching liked posts: {e}")
    sys.exit(1)

if total == 0:
    log("No liked posts found.")
    sys.exit(0)

count = 0
for media in liked_media:
    count += 1
    try:
        log(f"[{count}/{total}] Attempting to unlike post: {media.pk}")
        cl.media_unlike(media.pk)
        log(f"[{count}/{total}] Successfully unliked post: {media.pk}")
        delay = random.uniform(2, 5)
        log(f"Sleeping for {delay:.2f} seconds to avoid rate limits...")
        time.sleep(delay)
    except Exception as e:
        log(f"Error while unliking post {media.pk}: {e}")
        log("Sleeping for 10 seconds before continuing...")
        time.sleep(10)

log("All possible posts processed.")
