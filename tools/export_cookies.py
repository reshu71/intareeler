import browser_cookie3
import requests
import os

def export_instagram_cookies():
    print("🍪 Attempting to extract Instagram cookies from your browser...")
    try:
        # Try different browsers
        cj = None
        for browser in [browser_cookie3.chrome, browser_cookie3.firefox, browser_cookie3.brave]:
            try:
                cj = browser(domain_name='instagram.com')
                if any('sessionid' in str(c) for c in cj):
                    print(f"✅ Found Instagram session in {browser.__name__}")
                    break
            except Exception:
                continue
        
        if not cj:
            print("❌ No Instagram session found. Please log into Instagram in Chrome or Firefox first.")
            return

        # Format as Netscape cookies.txt
        cookie_content = "# Netscape HTTP Cookie File\n"
        for cookie in cj:
            # Netscape format: domain, flag, path, secure, expiration, name, value
            domain = cookie.domain
            flag = "TRUE" if domain.startswith(".") else "FALSE"
            path = cookie.path
            secure = "TRUE" if cookie.secure else "FALSE"
            expiry = int(cookie.expires) if cookie.expires else 0
            name = cookie.name
            value = cookie.value
            cookie_content += f"{domain}\t{flag}\t{path}\t{secure}\t{expiry}\t{name}\t{value}\n"

        # Upload to backend
        print("📤 Uploading cookies to ReelRecall backend...")
        url = "http://localhost:8000/api/v1/upload-cookies"
        files = {'file': ('cookies.txt', cookie_content, 'text/plain')}
        response = requests.post(url, files=files)
        
        if response.status_code == 200:
            print("🎉 Success! Cookies updated. You can now process Reels.")
        else:
            print(f"⚠️ Upload failed: {response.text}")

    except Exception as e:
        print(f"❌ Error: {e}")
        print("Tip: Install dependencies with: pip install browser-cookie3 requests")

if __name__ == "__main__":
    export_instagram_cookies()
