import json
import os

os.makedirs("output", exist_ok=True)

def find_key(data, key):
    if isinstance(data, dict):
        if key in data:
            return data[key]
        children = data.values()
    else:
        return None

    for child in children:
        found = find_key(child, key)
        if found: return found
    return None


def get_videos(data, key):
    videos = find_key(data, key)
    if videos is None:
        print(f"'{key}' not found or empty")
        return []
    return videos


def write_videos(file, title, date_label, videos):
    file.write(f"{title} ({len(videos)})\n\n")
    for count, vid in enumerate(videos, start=1):
        date, link = vid.values()
        file.write(f"Video {count}:\n")
        file.write(f"{date_label}: {date}\n")
        file.write(f"Video URL: {link}\n\n")
    print(f"{title}: {len(videos)} videos added")


with open("data/user_data_tiktok.json", "r", encoding="utf-8") as f:
    data = json.load(f)

likes = get_videos(data, "ItemFavoriteList")  # TikTok's name for likes list
favorites = get_videos(data, "FavoriteVideoList")

with open("output/liked_videos.txt", "w", encoding="utf-8") as file:
    write_videos(file, "Liked Videos", "Date Liked", likes)

with open("output/fav_videos.txt", "w", encoding="utf-8") as file:
    write_videos(file, "Favorite Videos", "Date Favorited", favorites)