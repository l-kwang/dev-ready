from django.shortcuts import render


def index(request):
    user_agent = request.headers.get("User-Agent", "").lower()

    # 모바일 UA에도 macOS/Linux 문자열이 있으므로 먼저 확인합니다.
    if any(token in user_agent for token in ("iphone", "ipad", "ipod")):
        os_name = "iOS"
    elif "android" in user_agent:
        os_name = "Android"
    elif "windows" in user_agent:
        os_name = "Windows"
    elif "macintosh" in user_agent or "mac os x" in user_agent:
        os_name = "macOS"
    elif "linux" in user_agent:
        os_name = "Linux"
    else:
        os_name = "Unknown"

    # Edge/Opera 등의 UA에도 Chrome/Safari 문자열이 포함됩니다.
    if any(token in user_agent for token in ("edg/", "edga/", "edgios/")):
        browser = "Edge"
    elif any(token in user_agent for token in ("opr/", "opios/", "opera")):
        browser = "Opera"
    elif "samsungbrowser/" in user_agent:
        browser = "Samsung Internet"
    elif "firefox/" in user_agent or "fxios/" in user_agent:
        browser = "Firefox"
    elif any(token in user_agent for token in ("chrome/", "crios/", "chromium/")):
        browser = "Chrome"
    elif "safari/" in user_agent:
        browser = "Safari"
    else:
        browser = "Unknown"

    return render(request, "home/index.html", {"os_name": os_name, "browser": browser})
