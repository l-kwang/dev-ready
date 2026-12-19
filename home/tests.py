from django.test import SimpleTestCase


MAC = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
WIN = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
CHROME = "AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
EDGE = CHROME + " Edg/131.0"
SAFARI = "AppleWebKit/605.1.15 Version/18.0 Safari/605.1.15"
FIREFOX = "Gecko/20100101 Firefox/133.0"


class GuideTests(SimpleTestCase):
    def page(self, ua=None, **params):
        headers = {"HTTP_USER_AGENT": ua} if ua else {}
        response = self.client.get("/", params, **headers)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.cookies)
        return response

    def test_desktop_guides(self):
        for system, name, prefix in [(MAC, "macOS", "Command + Option"), (WIN, "Windows", "Ctrl + Shift")]:
            for agent, browser, tool, key in [
                (CHROME, "Chrome", "Chrome DevTools", "J"),
                (EDGE, "Edge", "Edge DevTools", "J"),
                (FIREFOX, "Firefox", "Firefox DevTools", "K"),
                (SAFARI, "Safari", "Web Inspector", "C"),
            ]:
                if system == WIN and agent == SAFARI:
                    continue
                with self.subTest(os=name, browser=browser):
                    page = self.page(system + agent)
                    self.assertContains(page, f"자동 감지: {name} · {browser}")
                    self.assertContains(page, f"선택한 가이드: {name} · {browser}")
                    self.assertContains(page, f"{tool} 공식 문서")
                    for value in (name.lower(), browser.lower()):
                        self.assertContains(page, f'value="{value}" aria-pressed="true"')
                    self.assertContains(page, "disabled", count=int(system == WIN))
                    reload_key = "Command + Shift + R" if system == MAC else "Ctrl + Shift + R"
                    if agent == SAFARI:
                        reload_key = "Command + Option + R"
                        self.assertContains(page, "웹 개발자용 기능")
                    if system == WIN and agent == FIREFOX:
                        reload_key = "Ctrl + F5"
                    for shortcut in (prefix + " + I", prefix + " + " + key, reload_key):
                        self.assertContains(page, f"<kbd>{shortcut}</kbd>")

    def test_manual_selection_and_reset(self):
        ua = MAC + CHROME
        page = self.page(ua, os="windows")
        self.assertContains(page, "winget install")
        self.assertNotContains(page, "brew install")
        self.assertContains(page, 'name="os" value="windows"')
        self.assertContains(page, "Ctrl + Shift + J")
        page = self.page(ua, os="windows", browser="firefox")
        self.assertContains(page, "자동 감지: macOS · Chrome")
        self.assertContains(page, "Firefox DevTools")
        self.assertContains(page, "Ctrl + Shift + K")
        self.assertContains(page, 'name="browser" value="firefox"')
        self.assertContains(page, 'href="/"')
        page = self.page(ua)
        self.assertContains(page, "brew install python@3.12")
        self.assertContains(page, "Chrome DevTools")

    def test_invalid_params(self):
        ua = WIN + EDGE
        for params in [dict(os="linux", browser="bad"), dict(os="", browser="safari")]:
            self.assertContains(self.page(ua, **params), "선택한 가이드: Windows · Edge")
        self.assertContains(self.page(ua, os="macos", browser="?"), "macOS · Edge")
        self.assertNotContains(self.page(os="bad", browser="bad"), "<pre>")

    def test_windows_switch_from_safari(self):
        for params in [dict(os="windows"), dict(os="windows", browser="safari")]:
            page = self.page(MAC + SAFARI, **params)
            self.assertContains(page, "자동 감지: macOS · Safari")
            self.assertContains(page, "선택한 가이드: Windows · Chrome")
            self.assertContains(page, "disabled")

    def test_unsupported_and_manual_recovery(self):
        for ua in [None, "Linux " + CHROME, "Linux Android " + CHROME,
                   "iPhone Mac OS X " + SAFARI, WIN + SAFARI, WIN + CHROME + " OPR/99",
                   MAC + "Unknown/1", MAC + "Chromium/131 " + CHROME]:
            with self.subTest(ua=ua):
                page = self.page(ua)
                self.assertContains(page, "직접 선택")
                self.assertNotContains(page, "<pre>")
                self.assertContains(self.page(ua, os="macos", browser="safari"), "Web Inspector")

    def test_partial_selection_without_header(self):
        self.assertContains(self.page(os="windows"), "브라우저 선택 필요")
        self.assertContains(self.page(browser="edge"), "OS 선택 필요")
        self.assertContains(self.page(os="windows", browser="edge"), "Edge DevTools")
