<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img src="assets/header-light.svg" width="100%" alt="Ahn Jung-min · AI로 반복 작업을 줄이는 AI 엔지니어 안정민">
</picture>
</p>

AI 결과를 기준에 맞춰 검토하고, 개선 효과는 숫자로 확인합니다.<br>
기준 문서와 결과물을 대조하는 AI 검수 에이전트, 매일 같은 순서로 돌아가는 업무 자동화, 공공 데이터와 LLM 체인을 잇는 서비스를 만들었습니다.

<br>

## 대표 작업

### 01&ensp;크리에이티브체커

광고 포스터·영상을 기준 문서와 대조해, 항목마다 판정과 근거를 보여 주는 AI 검수 서비스

<sub>2026.09 – 11 · 5인 팀 · SK네트웍스 Family AI Camp 33기 최종 프로젝트<br>React · FastAPI · LangGraph · PostgreSQL · Claude Code로 개발</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/creativechecker-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="assets/work/creativechecker-light.webp">
  <img src="assets/work/creativechecker-light.webp" width="100%" alt="크리에이티브체커 결과 확인 화면. 포스터 위에 읽은 위치를 표시하고, 오른쪽에 항목별 적합·부적합·확인 필요 판정과 판정 이유를 보여 준다">
</picture>

<sub>결과 확인 화면 · 저장소에 포함된 예시 포스터로 캡처</sub>

**문제**&ensp;기준 문서에서 요구사항을 찾아 포스터와 하나씩 대조해야 했고, 날짜가 하루 다르거나 필수 문구가 빠져도 놓치기 쉬웠습니다.

**맡은 일**&ensp;포스터 검사 에이전트, VLM 4종 비교 실험, 날짜·시각 판정 규칙, 프론트엔드 전체 디자인, 포스터 데이터 수집·라벨링, LoRA 학습

**결과**&ensp;판정마다 기준 원문·읽은 위치·판정 이유를 한 화면에 보여 주고, 확신할 수 없는 항목은 ‘확인 필요’로 남겨 사람이 판단합니다. 테스트는 에이전트 15개, 판정 규칙 31개, 이력 조회 API 14개를 짰습니다.

**전후 비교**&ensp;글자 F1을 끌어내린 원인이 반복 출력임을 찾아 중단 규칙을 넣었고, Qwen3.5-4B의 글자 F1이 <code>88.3%&nbsp;→&nbsp;94.6%</code>로 올랐습니다. LoRA 학습으로 줄 읽기 완전 일치는 <code>52.8%&nbsp;→&nbsp;82.0%</code>로 올랐지만, 행사 정보를 모두 맞힌 비율은 <code>46.0%&nbsp;→&nbsp;45.6%</code>로 그대로여서 기존 모델을 유지했습니다.

[팀 저장소 →](https://github.com/20260528-skn-family-ai-33/SKN33-Final-1Team)

<br>

### 02&ensp;ASAB

주식 데이터 수집과 모의매매를 하루 일정으로 묶어, 장 시작부터 마감 뒤 백업·종료까지 자동으로 실행하는 개인 프로젝트

<sub>2026.06.03 – 06.16 · 개인(기획·개발·운영) · 모의투자 계좌로 운영<br>Python · SQLite · Flask · Chart.js · Streamlit · 한국투자증권 Open API · Claude Code로 개발(커밋 107건 중 90건)</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/asab-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="assets/work/asab-light.webp">
  <img src="assets/work/asab-light.webp" width="100%" alt="ASAB 웹 대시보드 개요 탭. 계좌 요약, 보유 종목, 단타 봇 요약, 자산 곡선과 청산 사유 차트">
</picture>

<sub>Flask·Chart.js 웹 대시보드 · 종목명과 금액은 캡처용 예시 데이터</sub>

**문제**&ensp;장 시작(9시)과 마감(15시 30분)에 맞춰 봇 실행, 분봉 수집, 백업, 종료를 매일 같은 순서로 직접 챙겨야 했습니다.

**맡은 일**&ensp;하루 일정 스크립트, API 토큰 자동 재발급과 호출 간격 조절, 통합 실행 메뉴, 웹 대시보드, README

**결과**&ensp;아침에 실행해 두면 9시 매매 시작부터 마감 뒤 분봉 수집·백업, 18시 노트북 종료 예약까지 이어서 진행됩니다. 이미 장중이면 바로 시작하고, 주말에는 실행하지 않습니다.

**운영 중 수정**&ensp;잔고 조회 재시도가 모두 시간 초과되며 봇 전체가 멈춘 원인을 찾아 그 주기만 건너뛰게 했습니다. 같은 계좌의 다른 전략 보유분까지 손절하던 문제는 직접 매수한 포지션만 관리하도록 고쳤습니다.

**전후 비교**&ensp;흩어져 있던 실행 파일 <code>14개&nbsp;→&nbsp;메뉴&nbsp;1개</code>. 초당 호출 한도 초과(EGW00201)에 맞춰 요청 간격 <code>0.35초&nbsp;→&nbsp;0.8초</code>, 재시도 <code>4회&nbsp;→&nbsp;6회</code>.

[저장소 →](https://github.com/AhnJung-min/ASAB)

<br>

### 03&ensp;Wayfinder

경력을 옮겨 쓸 수 있는 역량으로 나누고, 실제 채용공고·훈련과정과 잇는 AI 커리어 서비스

<sub>2026.07 – 08 · 6인 팀 PM·풀스택(기여도 80% 이상) · 제8회 K-디지털 트레이닝 해커톤 예선 통과<br>OpenAI API(Structured Outputs) · Solar Embedding 2 · FastAPI · React 18 · PostgreSQL 17 + pgvector · Docker Compose</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/wayfinder-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="assets/work/wayfinder-light.webp">
  <img src="assets/work/wayfinder-light.webp" width="100%" alt="Wayfinder 시작 화면. 설문 또는 이력서 파일로 시작하는 두 가지 방법과 시작·탐색·계획·실행·회고 5단계 여정">
</picture>

<sub>시작 화면 · 시작·탐색·계획·실행·회고 5단계 여정</sub>

**문제**&ensp;AI 전환기에 직무를 바꿔야 하는 직장인은 자기 경력을 어디에 쓸 수 있는지 알기 어렵습니다.

**맡은 일**&ensp;5단계 대화 흐름 기획, 역량 분해·직무 후보 선별·매칭 판정·로드맵 생성 등 LLM 체인 5종, 서울·경기 채용정보와 HRD-Net 훈련과정 공공 API 수집기, pgvector 검색, FastAPI REST API, React 화면

**결과**&ensp;Structured Outputs로 응답 형식을 고정해 결과 카드가 항상 같은 구조로 그려집니다. 목데이터 없이 실제 채용공고·훈련과정 데이터로 수집부터 화면까지 동작을 확인했습니다.

<sub>팀 저장소는 비공개입니다.</sub>

<br>

## 게임

### Simple Miner Tycoon

기획은 직접 쓰고 개발·디자인·보안은 Claude Code 에이전트 부서에 맡겨 만드는 Roblox 채광 타이쿤 게임

<sub>2026.11 – 진행 중 · 개인(기획·결정·AI 에이전트 운영) · 1주 차 프로토타입<br>Roblox Studio · Luau · ProfileStore · Python 밸런스 시뮬레이션 · Claude Code 워크플로</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/work/simpleminertycoon-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="assets/work/simpleminertycoon-light.webp">
  <img src="assets/work/simpleminertycoon-light.webp" width="100%" alt="Simple Miner Tycoon 플레이 화면. 캐릭터가 존 1의 광석 노드를 캐고, 위쪽에 코인과 가방 무게, 왼쪽에 튜토리얼 목표, 가운데에 목표 달성 알림이 보인다">
</picture>

<sub>Roblox Studio 모의 플레이 녹화(2026-11-15) · 위쪽 ‘저장 안 됨’은 저장을 끈 테스트 모드 표시</sub>

**기획**&ensp;채광 → 가방(kg) 가득 → 존 입구 상인에게 판매 → 업그레이드 → 포탈 해금을 한 바퀴로 두고, 곡괭이 16단계·가방 14단계·근력과 스피드·집·펫의 성장 축 5개와 환생·끝없는 심연·4주 시즌을 얹었습니다. 모바일 플레이 비중이 크고 곡괭이 업그레이드가 체감 속도를 정해야 해서, 채광은 연타 대신 누르고 있으면 휘두르는 방식으로 정했습니다.

**밸런스**&ensp;경제·성장, 첫 15분, 환생, 스텝업 랜덤 상자 모델 4개를 Python으로 만들어 숫자를 맞췄습니다. 시뮬레이션 기준 무과금 유저는 첫 포탈까지 15분, 첫 환생까지 3.4시간이 걸립니다.

**맡은 일**&ensp;기획안 작성과 결정, PM 1명과 부서 8개로 된 AI 조직과 모델 배분 설계, 부서 에이전트를 함께 돌리는 Claude Code 워크플로 33개 실행

**결과**&ensp;존 1(초원 채석장)에서 채광, 가방, 판매, 상점, 튜토리얼 목표가 이어지는 프로토타입입니다. 판정은 모두 서버가 하고 저장은 ProfileStore로 짰으며, Luau 스크립트 98개(약 3만 6천 줄)를 Studio와 dev 저장소에 같은 경로로 맞춰 두고 대조 도구로 확인합니다. AI 메시 생성은 모양이 원하는 대로 나오지 않아, 맵과 에셋은 기본 파트를 Luau 빌드 스크립트로 조립해 존마다 다시 찍어낼 수 있게 했습니다.

**검수·보안**&ensp;구현 계획은 독립 검토 34건과 보안 검토 16건을 반영하고 보안 재검토를 통과한 뒤 확정했습니다. 단계마다 구현 전 보안 검토와 구현 후 모의 해킹을 게이트로 두고, 이동 검사 같은 보안 임계값은 모든 클라이언트에 복제되는 Config가 아닌 서버 전용 모듈에 두었습니다.

[기획·운영 저장소 →](https://github.com/SimpleMinerTycoon/hq)&ensp;·&ensp;[게임 코드 →](https://github.com/SimpleMinerTycoon/dev)&ensp;·&ensp;[맵·UI →](https://github.com/SimpleMinerTycoon/design)

<br>

**[FManager](https://github.com/AhnJung-min/fm_shrew)**<br>
<sub>2026.11 – 12 · 개인 · Electron · React · TypeScript, C# 게임 플러그인</sub><br>
Football Manager 26 옆에 띄워 두는 Windows 보조 앱과 게임 안 플러그인. 세이브 파일을 읽어 대시보드, 전술판, 영입 후보 추천, 선수 비교를 보여 주고, 에디터로 실행 중인 게임의 값을 바로 수정

<br>

## 그 밖의 작업

**[Shrew AI Company](https://github.com/AhnJung-min/ShrewAICompany)**<br>
<sub>2026.10 · 개인</sub><br>
Claude Code 서브에이전트 8개 역할이 작은 디지털 상품을 만들고, 사람 오너가 검수·승인하는 가상 회사 실험

**[통신사 고객 이탈 예측](https://github.com/skn-2nd-churn-pred/skn-2nd-project-churnpred)**<br>
<sub>2026.07 · 4인 팀 · PM</sub><br>
Streamlit 탭을 막던 버그를 고치고 pytest 추론 테스트를 추가. 상위 10% 고객의 이탈률은 18.5%로 평균의 1.85배

**[EV 공공데이터 대시보드](https://github.com/skn1stevcar/skn_1st_project_evcar)**<br>
<sub>2026.06 · 5인 팀 · PM</sub><br>
FAQ 425건을 크롤링해 MySQL에 적재. 커밋 49건 중 26건을 Claude Code와 작성

**[CPAgent](https://github.com/CPAgent/CPAgent-nextjs)**<br>
<sub>2025.09 – 12 · 2인 팀 · 개발</sub><br>
영수증 사진을 Clova OCR과 GPT-4o-mini로 읽어 자동 기록하는 가계부 웹 앱. Next.js 반응형 화면과 사용자 수정값 교정 DB

**K-Travel**<br>
<sub>2025.09 – 12 · 5인 팀 · 백엔드</sub><br>
기상·대기질 공공 API 4종을 CLI로 묶어 검증한 뒤 백엔드 엔드포인트로 옮기고, 네이버 지도 길찾기 API를 연동

**[AI 두피 자가진단](https://github.com/AhnJung-min/AIOps)**<br>
<sub>2025.04 – 06 · 4인 팀 · 풀스택</sub><br>
팀원이 학습한 두피 질환 분류 모델 6개를 React·FastAPI 웹 서비스에 연동해 Render에 배포

<br>

## 이력

**교육**<br>
SK네트웍스 Family AI Camp 33기 수료 · 2026.05 – 11<br>
선문대학교 AI소프트웨어학과 졸업 · 2019.03 – 2026.08<br>
IoT 빅데이터 응용 과정 수료 · 2024.09 – 12

**경력·활동**<br>
제8회 K-디지털 트레이닝 해커톤 예선 통과 · 2026.07 – 08<br>
SJTech SW개발 인턴, 태양광 패널 전력 데이터 EMS 모니터링 DB 설계·구축 · 2025.10 – 11

**수상**<br>
한국디지털콘텐츠학회 하계종합학술대회 대학생 논문경진대회 금상 · 2025<br>
IoT 빅데이터 응용 교육과정 성과물 경진대회 장려상 · 2024.12

<br>

## 기술과 도구

**AI 코딩 에이전트**&ensp;Claude Code, Copilot Agent<br>
**LLM · 모델**&ensp;OpenAI API(Structured Outputs), LangGraph, vLLM, LoRA, Upstage Solar Embedding<br>
**백엔드 · 데이터**&ensp;Python, FastAPI, Flask, PostgreSQL · pgvector, SQLite, MySQL, Neo4j<br>
**프론트엔드**&ensp;React, TypeScript, Next.js, Streamlit, Chart.js<br>
**게임**&ensp;Roblox Studio, Luau, ProfileStore, Electron, C# 게임 플러그인<br>
**자동화 · 품질**&ensp;일정 자동 실행·백업 스크립트, 판정 규칙 코드화, pytest, Docker Compose

<br>

## 기록

**[Shrew Log](https://shrew-log.tistory.com/)**&ensp;개발 블로그. Python, 에이전트, 개발하며 겪은 일<br>
**[Football of TFT](https://footballoftft.tistory.com/)**&ensp;축구 블로그. 경기 분석과 전술 이야기
