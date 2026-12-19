# Project Guidelines

## 프로젝트 목적
- 웹 프로그래밍 과제: Device-aware and OS-aware Web
- HTTP Request Header를 활용한 맞춤형 웹 서비스 구현
- 구체적인 서비스 주제는 추후 확정

## 기술 스택
- Python 3.12
- Django 5.2
- HTML, CSS, JavaScript
- PyCharm Professional
- Git

## 개발 원칙
- KISS: 불필요한 복잡성을 피한다.
- YAGNI: 현재 요구사항에 없는 기능은 구현하지 않는다.
- DRY: 중복 코드를 최소화한다.
- 기존 Django MVT 구조를 최대한 유지한다.
- 추가 라이브러리는 필요한 경우에만 사용자 승인 후 도입한다.

## 작업 프로세스
1. 요구사항 및 기존 코드 분석
2. 구현 계획 수립
3. 기능 단위 코드 작성
4. 테스트 및 검증
5. 변경사항 검토
6. 사용자 승인 후 Commit

## Git 규칙
- main 브랜치에는 검증된 코드를 유지한다.
- 신규 기능은 feat 브랜치에서 개발한다.
- Conventional Commits 형식을 사용한다.
- 하나의 커밋에는 하나의 논리적 변경 단위를 포함한다.
- 사용자 승인 없이 Commit, Push, Merge하지 않는다.

## 테스트 규칙
- Django System Check를 수행한다.
- Django Test Client를 활용한다.
- PyCharm HTTP Client에서 테스트할 수 있는 요청을 작성한다.
- 정상 입력과 예외 입력을 모두 검증한다.
- User-Agent 및 Request Header 판별의 기술적 한계를 고려한다.

## 커뮤니케이션
- 설명과 작업 보고서는 한국어로 작성한다.
- 기술 용어는 영어 원문을 유지한다.
- 코드 변경의 이유와 적용된 기술 개념을 설명한다.
- 테스트 결과와 발견된 한계를 명시한다.

## 프로젝트 범위
- 오늘 안에 완성 가능한 MVP를 목표로 한다.
- 인증, 데이터베이스, 배포 등 불필요한 기능은 추가하지 않는다.
- 서비스 주제가 확정되기 전에는 신규 기능을 구현하지 않는다.
