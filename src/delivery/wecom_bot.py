import requests


def send(title: str, body: str, webhook_url: str) -> bool:
    """Send via 企业微信机器人 webhook. Returns True on success."""
    if not webhook_url:
        return False

    content = f"{title}\n\n{body}"

    try:
        resp = requests.post(
            webhook_url,
            json={"msgtype": "markdown", "markdown": {"content": content}},
            timeout=15,
        )
        data = resp.json()
        if data.get("errcode") == 0:
            print("企业微信: sent successfully")
            return True
        else:
            print(f"企业微信: API error (errcode={data.get('errcode')}, errmsg={data.get('errmsg', '')})")
            return False
    except requests.RequestException as e:
        print(f"企业微信: network error ({e})")
        return False
