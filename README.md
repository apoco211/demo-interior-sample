# STUDIO J 인테리어 — 시안 (Demo)

숨고 요청(인테리어 회사 홈페이지) 대응용 **제작 시안**입니다.
빌더스튜디오랩이 제작했으며, 상호·연락처·주소·사진은 모두 예시입니다.

- 라이브: https://apoco211.github.io/demo-interior-sample/
- 구성: 소개 / 포트폴리오 / 문의 / 포트폴리오 관리자(체험용)
- 기술: HTML + CSS + Vanilla JS 단일 페이지, 외부 라이브러리 없음
- 관리자 등록 데이터는 `localStorage`에만 저장 (실제 납품 시 비밀번호 + DB로 교체)
- 사진: Unsplash 무료 라이선스 이미지 (시안용, 실제 시공 사진으로 교체)

## 파일

```
index.html            앱 전체 (스타일·스크립트 포함)
manifest.webmanifest  PWA 매니페스트
icon-192.png / icon-512.png / apple-touch-icon.png
assets/img/           hero.jpg, p1~p4.jpg, og.jpg
```

## 실제 오픈 시 교체할 것

1. 상호(`STUDIO J`)·로고 → 고객 상호
2. 전화번호, 이메일, 주소, 상담 시간
3. 포트폴리오 사진 4장과 시공 정보
4. 관리자: 비밀번호 로그인 + DB(Firebase/Supabase 등) 저장
5. 상단 `제작 시안` 안내 바 제거
