import requests

# URL của request
url = "https://www.tiktok.com/api/story/item_list/"
params = {
    "WebIdLastTime": "1766897631",
    "aid": "1988",
    "app_language": "en",
    "app_name": "tiktok_web",
    "authorId": "7386718609437213712",
    "browser_language": "en-US",
    "browser_name": "Mozilla",
    "browser_online": "true",
    "browser_platform": "Win32",
    "browser_version": "5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "channel": "tiktok_web",
    "cookie_enabled": "true",
    "count": "4",
    "cursor": "0",
    "data_collection_enabled": "false",
    "device_id": "7588767516169602568",
    "device_platform": "web_pc",
    "focus_state": "true",
    "from_page": "user",
    "history_len": "2",
    "is_fullscreen": "false",
    "is_page_visible": "true",
    "loadBackward": "false",
    "odinId": "7588767223696491538",
    "os": "windows",
    "priority_region": "",
    "referer": "",
    "region": "VN",
    "screen_height": "1080",
    "screen_width": "1920",
    "tz_name": "Asia/Bangkok",
    "user_is_login": "false",
    "webcast_language": "en"
}

# Headers giống trình duyệt
headers = {
    # "accept": "*/*",
    # "accept-encoding": "gzip, deflate, br, zstd",
    # "accept-language": "en-US,en;q=0.9",
    # "cache-control": "no-cache",
    # "pragma": "no-cache",
    "referer": "https://www.tiktok.com/@pitiendangiu",
    "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "cookie": "ttwid=1%7CuMPljSaDUzJlvRz5dJmK3gzen74JdmNNKD3wlxI0ZXE%7C1766897631%7C1935b94649d6457be8d20605d8cb27e21515e4e532ac5b0a75966de3fe73459e; tt_csrf_token=QA4v3YMX-m9DU7N4QNJtfkyqsg7M6A_GAgzA; tt_chain_token=9xxgKbbQiEPOtvztZpukoQ==; msToken=xXWrI-JVQaM1ajoDK9e0GClnW0vQnytOxJFVtzKptIWNUF805FPauwIDKl3I_ebSxiEOlQC_VjahH7DEk44cvbE0y2QIIrq1fT4_SutKKHDiLFjwsUDe854hYnfy4Q==; tiktok_webapp_theme_source=auto; tiktok_webapp_theme=light"
}

# Gửi request
response = requests.get(url, headers=headers, params=params)

# In status code
print("Status Code:", response.status_code)

try:
    data = response.json()
    print(data)
    item = data['itemList'][0]

    video_id = item['id']
    author_name = item['author']['nickname']
    author_avatar = item['author']['avatarMedium']
    description = item['desc']

    # Lấy thời lượng video từ item['video']
    duration = item.get('video', {}).get('duration', 'Unknown')  # fallback nếu không có

    # Thống kê
    likes = item['stats']['diggCount']
    views = item['stats']['playCount']
    shares = item['stats']['shareCount']

    # URL video (chọn chất lượng 540p)
    video_url = item['video']['PlayAddrStruct']['UrlList'][0]

    print(f"Video ID: {video_id}")
    print(f"Tác giả: {author_name}")
    print(f"Avatar: {author_avatar}")
    print(f"Mô tả: {description}")
    print(f"Thời lượng: {duration} giây")
    print(f"Lượt thích: {likes}, Lượt xem: {views}, Lượt chia sẻ: {shares}")
    print(f"URL video: {video_url}")
except Exception as e:
    print("Error parsing JSON:", e)
    print(response.text)


