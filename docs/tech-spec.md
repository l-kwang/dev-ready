# Dev Ready MVP 기술 명세

웹 개발 입문자가 접속 환경에 맞는 Python·Git·Django 설치 명령과 디버깅 단축키를 확인하고 다른 환경과 비교할 수 있게 한다.

## 범위와 구조

- macOS는 Chrome, Safari, Edge, Firefox를 지원한다. Windows는 Safari를 제외한 세 브라우저를 지원한다.
- 기존 config/urls.py의 루트 경로를 사용한다. home/views.py가 요청을 해석하고 home/guides.py의 사전에서 안내 데이터를 조회한다.
- home/templates/home/index.html이 선택 폼, 명령어, 단축키, 공식 문서 링크를 서버에서 HTML로 렌더링한다. JavaScript, 저장소, 세션은 사용하지 않는다.

## 요청과 응답

1. GET / 요청마다 User-Agent에서 detected_os와 detected_browser를 새로 판별한다.
2. selected_os와 selected_browser는 지원되는 감지값으로 시작한다. GET /?os=windows&browser=firefox처럼 전달된 유효한 소문자 값만 개별 적용한다. 잘못된 값은 해당 감지값으로 대체한다.
3. 각 GET 폼은 상대 항목을 hidden 필드로 유지한다. Windows에서 Safari는 비활성화한다. 명시적으로 Windows를 선택하면 Safari를 Chrome으로 전환한다. 자동 감지된 Windows + Safari는 브라우저 선택을 요청한다.
4. 지원 조합이면 두 가이드를 함께 반환한다. 미지원 환경은 안내를 표시하고 부족한 선택을 직접 완료할 수 있게 한다. 복원 링크는 /로 이동한다.

## 검증과 한계

Django System Check와 Test Client로 7개 조합, 선택 변경과 복원, 모바일·Linux·미지원 브라우저·헤더 누락·잘못된 값과 조합을 검증한다. requests.http로 요청을 재현한다.
User-Agent는 변경할 수 있고 일부 브라우저와 데스크톱 모드 태블릿은 구분할 수 없다. 환경 설정과 버전에 따라 단축키나 설치 절차가 다를 수 있다.
