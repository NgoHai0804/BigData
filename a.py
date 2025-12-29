import requests
import json

def get_tiktok_data():
    # --- Request 1: Lấy cookies từ trang chủ ---
    url1 = "https://www.tiktok.com/api/post/item_list/?WebIdLastTime=1766897631&aid=1988&app_language=en&app_name=tiktok_web&browser_language=en-US&browser_name=Mozilla&browser_online=true&browser_platform=Win32&browser_version=5.0%20%28Windows%20NT%2010.0%3B%20Win64%3B%20x64%29%20AppleWebKit%2F537.36%20%28KHTML%2C%20like%20Gecko%29%20Chrome%2F143.0.0.0%20Safari%2F537.36&channel=tiktok_web&cookie_enabled=true&count=35&coverFormat=2&cursor=0&data_collection_enabled=false&device_id=7588767516169602568&device_platform=web_pc&focus_state=true&history_len=2&is_fullscreen=false&is_page_visible=true&language=en&odinId=7588767223696491538&os=windows&priority_region=&referer=&region=VN&screen_height=1080&screen_width=1920&secUid=MS4wLjABAAAAKAk-ZdXbUvnzJeiXDK1IRL1-wdAjSYiaxmMSerLt2ZUwpJ8akQcxqglp9ikw8UHD&tz_name=Asia%2FBangkok&user_is_login=false&video_encoding=mp4&webcast_language=en&msToken=6pCpPNwodZ-XK42z5L9YFCBtrW-gufzBTsFV3yP3PggQq3wkhWCYSmzXQMbJHWhlp8F21cUp7XVg7Rz6VQs0pOBaR7jJOifsMG674Kt7S8PFu0gmdq6szENTFN0h_Tb9gb126bqxqXRMlCZ1ncPW0po=&X-Bogus=DFSzsIVOF/TANVlZCmve0c26xkVx&X-Gnarly=MR15DuT4bveV2xh27vEjLb-v3fkkMQQDod/TETCw9ZZUlgme8tmm9TU2n8J8USvZyOZhk8urXCYsvvpDH3bXJVEI8VFRZzC/5z9IEG89DVeFCFgsTSRhXtTrFczASmTHcKfs/6z8g262SV34MfSWqkuP5OOA7QGuBobVgmcxxQqYJLpbSvOL7tKPCGxiUv7eA1t1lYlfBfoSD/LRFUSm6EJmER0v/ff2coSD8b521BJzJLKaME0mtAOmmPvNTglmQ1m-2lE3JEBp97Kh-Nj01vdRvjYDMVrxWAdgSZnafVIPTNjv3nO/ICSjjt-O9rNAq1z="
    headers1 = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "accept-language": "en-US,en;q=0.9",
        "cache-control": "max-age=0",
        "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "document",
        "sec-fetch-mode": "navigate",
        "sec-fetch-site": "none",
        "sec-fetch-user": "?1",
        "upgrade-insecure-requests": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
    }

    print(">>> Request 1: Lấy cookies từ TikTok...")
    response1 = requests.get(url1, headers=headers1)
    ms_token = response1.cookies.get("msToken")
    print(f"msToken: {ms_token}")

    # --- Request 2: Lấy dữ liệu video ---
    url2 = "https://www.tiktok.com/api/post/item_list/?WebIdLastTime=1766897631&aid=1988&app_language=en&app_name=tiktok_web&browser_language=en-US&browser_name=Mozilla&browser_online=true&browser_platform=Win32&browser_version=5.0%20%28Windows%20NT%2010.0%3B%20Win64%3B%20x64%29%20AppleWebKit%2F537.36%20%28KHTML%2C%20like%20Gecko%29%20Chrome%2F143.0.0.0%20Safari%2F537.36&channel=tiktok_web&cookie_enabled=true&count=35&coverFormat=2&cursor=0&data_collection_enabled=false&device_id=7588767516169602568&device_platform=web_pc&focus_state=true&history_len=2&is_fullscreen=false&is_page_visible=true&language=en&odinId=7588767223696491538&os=windows&priority_region=&referer=&region=VN&screen_height=1080&screen_width=1920&secUid=MS4wLjABAAAAKAk-ZdXbUvnzJeiXDK1IRL1-wdAjSYiaxmMSerLt2ZUwpJ8akQcxqglp9ikw8UHD&tz_name=Asia%2FBangkok&user_is_login=false&video_encoding=mp4&webcast_language=en&msToken=6pCpPNwodZ-XK42z5L9YFCBtrW-gufzBTsFV3yP3PggQq3wkhWCYSmzXQMbJHWhlp8F21cUp7XVg7Rz6VQs0pOBaR7jJOifsMG674Kt7S8PFu0gmdq6szENTFN0h_Tb9gb126bqxqXRMlCZ1ncPW0po=&X-Bogus=DFSzsIVOF/TANVlZCmve0c26xkVx&X-Gnarly=MR15DuT4bveV2xh27vEjLb-v3fkkMQQDod/TETCw9ZZUlgme8tmm9TU2n8J8USvZyOZhk8urXCYsvvpDH3bXJVEI8VFRZzC/5z9IEG89DVeFCFgsTSRhXtTrFczASmTHcKfs/6z8g262SV34MfSWqkuP5OOA7QGuBobVgmcxxQqYJLpbSvOL7tKPCGxiUv7eA1t1lYlfBfoSD/LRFUSm6EJmER0v/ff2coSD8b521BJzJLKaME0mtAOmmPvNTglmQ1m-2lE3JEBp97Kh-Nj01vdRvjYDMVrxWAdgSZnafVIPTNjv3nO/ICSjjt-O9rNAq1z="
    headers2 = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "en-US,en;q=0.9",
        "cache-control": "no-cache",
        "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
        "cookie": f"msToken={ms_token}"
    }

    print(">>> Request 2: Lấy dữ liệu video...")
    response2 = requests.get(url2, headers=headers2)
    print(response2.text)
    if response2.status_code == 200:
        try:
            data = response2.json()
            if "itemList" in data:
                print(f"Thành công! Lấy được {len(data['itemList'])} video.")
                return data
            else:
                print("Thất bại: TikTok trả về JSON nhưng itemList rỗng.")
        except json.JSONDecodeError:
            print("Lỗi: Không thể parse JSON.")
    else:
        print(f"Lỗi HTTP: {response2.status_code}")

    return None

if __name__ == "__main__":
    result = get_tiktok_data()
