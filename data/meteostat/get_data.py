import requests
import json
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any


class MeteostatDownloader:
    BASE_URL = "https://d.meteostat.net/app/proxy/stations/hourly"

    def __init__(
        self,
        station: str,
        tz: str = "Asia/Ho_Chi_Minh",
        timeout: int = 15,
        sleep: float = 0.5
    ):
        self.station = station
        self.tz = tz
        self.timeout = timeout
        self.sleep = sleep

        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/143.0.0.0 Safari/537.36"
            ),
            "Referer": "https://meteostat.net/",
            "Accept": "*/*"
        })

    def _date_chunks(self, start: datetime, end: datetime, chunk_days: int = 30):
        current = start
        while current <= end:
            chunk_end = min(current + timedelta(days=chunk_days - 1), end)
            yield current, chunk_end
            current = chunk_end + timedelta(days=1)

    def fetch_range(self, start_date: str, end_date: str) -> List[Dict[str, Any]]:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")

        all_data = []

        for chunk_start, chunk_end in self._date_chunks(start, end):
            params = {
                "station": self.station,
                "tz": self.tz,
                "start": chunk_start.strftime("%Y-%m-%d"),
                "end": chunk_end.strftime("%Y-%m-%d")
            }

            print(f"[+] Fetch {params['start']} → {params['end']}")

            try:
                r = self.session.get(
                    self.BASE_URL,
                    params=params,
                    timeout=self.timeout
                )
                r.raise_for_status()

                data = r.json()

                # Meteostat trả data trong key "data"
                if isinstance(data, dict) and "data" in data:
                    all_data.extend(data["data"])
                else:
                    print("⚠ Unexpected response structure")

            except Exception as e:
                print(f"❌ Error {params['start']} → {params['end']}: {e}")

            time.sleep(self.sleep)

        return all_data

    def save_json(self, data: List[Dict[str, Any]], filename: str):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "station": self.station,
                    "timezone": self.tz,
                    "records": len(data),
                    "data": data
                },
                f,
                ensure_ascii=False,
                indent=2
            )

if __name__ == "__main__":
    downloader = MeteostatDownloader(
        station="48820",  # ví dụ
        tz="Asia/Ho_Chi_Minh",
        sleep=0.4  # tránh rate-limit
    )

    data = downloader.fetch_range(
        start_date="1900-01-01",
        end_date="2025-12-29"
    )

    downloader.save_json(data, "meteostat_48820_1900_2026.json")

    print(f"✅ Saved {len(data)} records")
