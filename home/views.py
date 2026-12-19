from django.shortcuts import render

from .guides import BROWSER_GUIDES, OS_GUIDES


def detect_environment(user_agent):
    user_agent = user_agent.lower()

    # 모바일 UA에도 macOS/Linux 문자열이 있으므로 먼저 확인합니다.
    if any(token in user_agent for token in ("iphone", "ipad", "ipod")):
        os_name = "iOS"
    elif "android" in user_agent:
        os_name = "Android"
    elif "mobile" in user_agent:
        os_name = "Mobile"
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
    elif "chromium/" in user_agent:
        browser = "Chromium"
    elif "vivaldi/" in user_agent:
        browser = "Vivaldi"
    elif "chrome/" in user_agent or "crios/" in user_agent:
        browser = "Chrome"
    elif "safari/" in user_agent:
        browser = "Safari"
    else:
        browser = "Unknown"

    return os_name, browser


def index(request):
    detected_os, detected_browser = detect_environment(request.headers.get("User-Agent", ""))
    os_key, browser_key = detected_os.lower(), detected_browser.lower()

    selected_os = os_key if os_key in OS_GUIDES else None
    selected_browser = browser_key if browser_key in BROWSER_GUIDES else None

    if selected_os == "windows" and selected_browser == "safari":
        selected_browser = None
    supported = bool(selected_os and selected_browser)

    # 각 항목은 유효한 요청값이 있을 때만 감지 결과를 덮어쓴다.
    requested_os = request.GET.get("os")
    requested_browser = request.GET.get("browser")
    if requested_os in OS_GUIDES:
        selected_os = requested_os

    if requested_browser in BROWSER_GUIDES:
        if selected_os != "windows" or requested_browser != "safari":
            selected_browser = requested_browser

    # macOS에서 Safari를 보다가 Windows로 전환한 경우
    if requested_os == "windows" and "safari" in (selected_browser, requested_browser):
        selected_browser = "chrome"

    browser_guide = BROWSER_GUIDES.get(selected_browser)
    return render(request, "home/index.html", {
        "detected_os": detected_os,
        "detected_browser": detected_browser,
        "supported": supported,
        "selected_os": selected_os,
        "selected_browser": selected_browser,
        "systems": OS_GUIDES,
        "browsers": BROWSER_GUIDES,
        "os_guide": OS_GUIDES.get(selected_os),
        "browser_guide": browser_guide,
        "keys": browser_guide["keys"].get(selected_os) if browser_guide else None,
    })
