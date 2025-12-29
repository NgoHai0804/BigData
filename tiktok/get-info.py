import requests

url = "https://www.tiktok.com/@realjayllnn"

headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-language": "en-US,en;q=0.9",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=0, i",
    "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "none",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "cookie": "tt_csrf_token=QA4v3YMX-m9DU7N4QNJtfkyqsg7M6A_GAgzA; tt_chain_token=9xxgKbbQiEPOtvztZpukoQ==; tiktok_webapp_theme_source=auto; tiktok_webapp_theme=light; ttwid=1%7CuMPljSaDUzJlvRz5dJmK3gzen74JdmNNKD3wlxI0ZXE%7C1766897632%7C010bf08812441830d6b05955671a63ceb826685e6fb3349003820830e43c741f; delay_guest_mode_vid=5; g_state={\"i_l\":0,\"i_ll\":1766897632308,\"i_b\":\"3euQ7sQbnj8ugyTzZagzqHrSRQbu5PZ3EgB/oF56Rjg\",\"i_e\":{\"enable_itp_optimization\":0}}; msToken=-OBJS4qgv2Xmvy0BXX1bHdFMQpOblqNmddy2Ees2kChE43ZJNsWccQRU4_02w0a0B8OTED-aVRznZwLvCck00XriNKlsheWhp6aLWradi4OHSlgAm9ZHjDsyKaW-YRAPDR2tyQPH9t4t2eZN7TsTeYU=; msToken=-OBJS4qgv2Xmvy0BXX1bHdFMQpOblqNmddy2Ees2kChE43ZJNsWccQRU4_02w0a0B8OTED-aVRznZwLvCck00XriNKlsheWhp6aLWradi4OHSlgAm9ZHjDsyKaW-YRAPDR2tyQPH9t4t2eZN7TsTeYU="
}

response = requests.get(url, headers=headers)

# In status code
print("Status Code:", response.status_code)

# In HTML nội dung trang
# print(response.text)  # In 1000 ký tự đầu tiên

import json
from bs4 import BeautifulSoup

def extract_tiktok_data(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Tìm thẻ script chứa dữ liệu quan trọng của TikTok
    script_tag = soup.find('script', id='__UNIVERSAL_DATA_FOR_REHYDRATION__')
    
    if not script_tag:
        return "Không tìm thấy dữ liệu phù hợp."

    # Parse nội dung JSON
    raw_data = json.loads(script_tag.string)
    
    # Truy cập vào phần dữ liệu người dùng (User Detail)
    user_detail = raw_data.get('__DEFAULT_SCOPE__', {}).get('webapp.user-detail', {})
    user_info = user_detail.get('userInfo', {}).get('user', {})
    stats = user_detail.get('userInfo', {}).get('stats', {})

    # Trích xuất các trường dữ liệu quan trọng
    important_data = {
        "Thông tin cơ bản": {
            "ID người dùng": user_info.get('id'),
            "Tên đăng nhập (Unique ID)": user_info.get('uniqueId'),
            "Biệt danh (Nickname)": user_info.get('nickname'),
            "Tiểu sử (Signature)": user_info.get('signature'),
            "Ảnh đại diện": user_info.get('avatarLarger'),
            "Vùng quốc gia": user_info.get('language'),
            "Tài khoản riêng tư": user_info.get('privateAccount'),
            "Đã xác minh (Verified)": user_info.get('verified')
        },
        "Số liệu thống kê": {
            "Số người theo dõi (Followers)": stats.get('followerCount'),
            "Số người đang theo dõi (Following)": stats.get('followingCount'),
            "Tổng lượt thích (Hearts)": stats.get('heartCount'),
            "Số lượng video": stats.get('videoCount')
        }
    }
    
    return important_data

# Ví dụ sử dụng (giả sử html_string là nội dung bạn đã cung cấp)
data = extract_tiktok_data(response.text)
print(json.dumps(data, indent=4, ensure_ascii=False))


def get_all_raw_data(html):
    soup = BeautifulSoup(html, 'html.parser')
    tag = soup.find('script', id='__UNIVERSAL_DATA_FOR_REHYDRATION__')
    if tag:
        data = json.loads(tag.string)
        # Lưu toàn bộ dữ liệu thô ra file để xem
        with open('tiktok_full_data.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return "Đã trích xuất toàn bộ dữ liệu vào file tiktok_full_data.json"
    return "Không tìm thấy dữ liệu."

get_all_raw_data(response.text)