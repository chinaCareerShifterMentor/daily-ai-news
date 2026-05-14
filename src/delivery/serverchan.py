import requests


def send(title: str, body: str, sendkey: str) -> bool:
    """Send via Server酱. Returns True on success."""
    if not sendkey:
        print("ERROR: SERVERCHAN_SENDKEY is not set")
        return False

    try:
        resp = requests.post(
            f"https://sctapi.ftqq.com/{sendkey}.send",
            json={"title": title, "desp": body},
            timeout=15,
        )
        data = resp.json()
        code = data.get("code")
        if code == 0:
            print(f"Server酱: sent successfully (push_id={data.get('data', {}).get('pushid', 'N/A')})")
            return True
        else:
            print(f"Server酱: API error (code={code}, message={data.get('message', '')})")
            return False
    except requests.RequestException as e:
        print(f"Server酱: network error ({e})")
        return False
