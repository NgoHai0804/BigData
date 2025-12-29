import requests

url = "https://www.tiktok.com/api/post/item_list/?WebIdLastTime=1766897631&aid=1988&app_language=en&app_name=tiktok_web&browser_language=en-US&browser_name=Mozilla&browser_online=true&browser_platform=Win32&browser_version=5.0%20%28Windows%20NT%2010.0%3B%20Win64%3B%20x64%29%20AppleWebKit%2F537.36%20%28KHTML%2C%20like%20Gecko%29%20Chrome%2F143.0.0.0%20Safari%2F537.36&channel=tiktok_web&cookie_enabled=true&count=35&coverFormat=2&cursor=0&data_collection_enabled=false&device_id=7588767516169602568&device_platform=web_pc&focus_state=true&history_len=2&is_fullscreen=false&is_page_visible=true&language=en&odinId=7588767223696491538&os=windows&priority_region=&referer=&region=VN&screen_height=1080&screen_width=1920&secUid=MS4wLjABAAAAKAk-ZdXbUvnzJeiXDK1IRL1-wdAjSYiaxmMSerLt2ZUwpJ8akQcxqglp9ikw8UHD&tz_name=Asia%2FBangkok&user_is_login=false&video_encoding=mp4&webcast_language=en&msToken=6pCpPNwodZ-XK42z5L9YFCBtrW-gufzBTsFV3yP3PggQq3wkhWCYSmzXQMbJHWhlp8F21cUp7XVg7Rz6VQs0pOBaR7jJOifsMG674Kt7S8PFu0gmdq6szENTFN0h_Tb9gb126bqxqXRMlCZ1ncPW0po=&X-Bogus=DFSzsIVOF/TANVlZCmve0c26xkVx&X-Gnarly=MR15DuT4bveV2xh27vEjLb-v3fkkMQQDod/TETCw9ZZUlgme8tmm9TU2n8J8USvZyOZhk8urXCYsvvpDH3bXJVEI8VFRZzC/5z9IEG89DVeFCFgsTSRhXtTrFczASmTHcKfs/6z8g262SV34MfSWqkuP5OOA7QGuBobVgmcxxQqYJLpbSvOL7tKPCGxiUv7eA1t1lYlfBfoSD/LRFUSm6EJmER0v/ff2coSD8b521BJzJLKaME0mtAOmmPvNTglmQ1m-2lE3JEBp97Kh-Nj01vdRvjYDMVrxWAdgSZnafVIPTNjv3nO/ICSjjt-O9rNAq1z="


headers = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.9",
    "priority": "u=1, i",
    "referer": "https://www.tiktok.com/",
    "sec-ch-ua": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=headers, timeout=30)

print("Status:", response.status_code)
print("Response:")
print(response.cookies)
