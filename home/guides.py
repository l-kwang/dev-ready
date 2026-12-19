OS_GUIDES = {
    "macos": {
        "name": "macOS",
        "shell": "Terminal",
        "note": "Homebrew가 필요합니다. 프로젝트 폴더에서 명령을 순서대로 실행하세요.",
        "python": "brew install python@3.12",
        "git": "brew install git",
        "venv": "python3.12 -m venv .venv\nsource .venv/bin/activate",
    },
    "windows": {
        "name": "Windows",
        "shell": "PowerShell",
        "note": "winget이 필요합니다. 설치 후 PowerShell을 다시 열고 프로젝트 폴더로 이동하세요. "
                "활성화가 차단되면 PowerShell 실행 정책을 확인하세요.",
        "python": "winget install --id Python.Python.3.12 -e --source winget",
        "git": "winget install --id Git.Git -e --source winget",
        "venv": r"py -3.12 -m venv .venv" + "\n" + r".\.venv\Scripts\Activate.ps1",
    },
}

# 개발자 도구, 웹 콘솔, 강력 새로고침 순서
CHROMIUM_KEYS = {
    "macos": ("Command + Option + I", "Command + Option + J", "Command + Shift + R"),
    "windows": ("Ctrl + Shift + I", "Ctrl + Shift + J", "Ctrl + Shift + R"),
}

BROWSER_GUIDES = {
    "chrome": {
        "name": "Chrome",
        "tool": "Chrome DevTools",
        "url": "https://developer.chrome.com/docs/devtools/shortcuts",
        "keys": CHROMIUM_KEYS,
    },
    "safari": {
        "name": "Safari",
        "tool": "Web Inspector",
        "url": "https://webkit.org/web-inspector/",
        "note": "Safari → 설정 → 고급에서 ‘웹 개발자용 기능 보기’를 켜세요.",
        "keys": {"macos": ("Command + Option + I", "Command + Option + C", "Command + Option + R")},
    },
    "edge": {
        "name": "Edge",
        "tool": "Edge DevTools",
        "url": "https://learn.microsoft.com/en-us/microsoft-edge/devtools/shortcuts/",
        "keys": CHROMIUM_KEYS,
    },
    "firefox": {
        "name": "Firefox",
        "tool": "Firefox DevTools",
        "url": "https://firefox-source-docs.mozilla.org/devtools-user/keyboard_shortcuts/index.html",
        "keys": {
            "macos": ("Command + Option + I", "Command + Option + K", "Command + Shift + R"),
            "windows": ("Ctrl + Shift + I", "Ctrl + Shift + K", "Ctrl + F5"),
        },
    },
}
