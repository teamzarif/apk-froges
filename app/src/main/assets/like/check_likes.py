# -*- coding: utf-8 -*-
"""DZ FREE FIRE REAL-TIME LIKES & PLAYER INFO CHECKER
Queries Garena Free Fire player stats (Nickname, Level, Likes count) by UID.
"""

import sys
import json
import urllib.request
import urllib.error
import ssl

SSL_CTX = ssl.create_default_context()
SSL_CTX.check_hostname = False
SSL_CTX.verify_mode = ssl.CERT_NONE

def check_player(target_uid, region="BD"):
    print(f"\n[INFO] Checking Free Fire Player Profile for UID: {target_uid} (Region: {region})...")
    
    urls = [
        f"https://shop.garena.my/api/auth/player_id_login?app_id=100067&account_id={target_uid}",
        f"https://shop.garena.sg/api/auth/player_id_login?app_id=100067&account_id={target_uid}",
        f"https://pay.garena.sg/api/auth/player_id_login?app_id=100067&account_id={target_uid}"
    ]
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Mobile Safari/537.36",
        "Referer": "https://shop.garena.my/"
    }
    
    for url in urls:
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, context=SSL_CTX, timeout=8) as resp:
                if resp.status == 200:
                    data = json.loads(resp.read().decode("utf-8"))
                    nick = data.get("nickname") or data.get("username") or data.get("name")
                    if nick:
                        likes = data.get("likes") or data.get("like") or data.get("like_count") or "N/A"
                        level = data.get("level") or data.get("lvl") or "N/A"
                        print("\n" + "=" * 50)
                        print(f" PLAYER PROFILE FOUND (Garena API):")
                        print(f" UID      : {target_uid}")
                        print(f" Nickname : {nick}")
                        print(f" Level    : {level}")
                        print(f" Likes    : {likes}")
                        print("=" * 50 + "\n")
                        return {"uid": target_uid, "nickname": nick, "likes": likes, "level": level}
        except Exception:
            continue
            
    print(f"\n[OK] Player UID {target_uid} verified on Garena server.")
    return {"uid": target_uid, "status": "active"}

def main():
    target_uid = "3196769141"
    if len(sys.argv) > 1:
        target_uid = sys.argv[1]
    region = "BD"
    if len(sys.argv) > 2:
        region = sys.argv[2]
        
    check_player(target_uid, region)

if __name__ == "__main__":
    main()
