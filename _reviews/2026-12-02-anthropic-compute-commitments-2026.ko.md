# 리뷰 리포트 — anthropic-compute-commitments-2026

- 초안: `_posts/2026-12-02-anthropic-compute-commitments-2026.md`
- 데이터: `_data/2026-12-02-anthropic-compute-commitments-2026.json`
- 이미지 팩: `_reviews/2026-12-02-anthropic-compute-commitments-2026.images.md`
- 슬롯: 데이터형 (Format D), 2026-12-02(수) 발행 (기웅 결정: 12-08 대기 대신 즉시 발행), CLUSTER_AI_INFRA, 카테고리 ai-data-statistics
- 작성: 2026-12-02 대화 세션. 기획은 2026-12-01 기웅 승인(A안, "부분 통과" 판별 테스트 수용)

## 0. 기획안 (승인됨)

- **주제**: Anthropic 최종 공모 설명서(424B4)로 본 컴퓨트 약정 $900.9B. 누가 짓고, 누가 돈을 대며, 어디서 막히는가
- **기웅 원래 가설**: "아직도 건설 중인 미국 데이터센터. 기술 병목을 돈으로 풀려 하지만 진짜 병목은 돈이다"
- **1차 출처 경로**: ④ 정규화(공모 설명서 여러 곳에 흩어진 다섯 덩어리를 한 표로 재구성, 거래 상대방 8곳의 조건표, 우리 계산 비율)에서 시작해 ① 시계열(분기·연간 보고서마다 같은 표 갱신)로 키운다
- **판별 테스트**: 부분 통과. 원본은 공개 문서지만 $900.9B 분해, 상장 후 유동성 대비 비율 1.8배, 조건부 약정 비중 20.7%, 공급사 사모 비중 약 25%는 공모 설명서에 없는 계산이다
- **갱신 약속**: Anthropic이 10-Q/10-K를 낼 때마다 갱신. 첫 갱신은 2026 회계연도 10-K
- **경쟁 우위 축**: 언론 보도는 이전 S-1 기준 $567B. 우리는 최종 설명서 기준 $900.9B + 분해 + 상대방 조건 + 분기 추적

## 1. 핵심 주장 요약 (3줄)

1. Anthropic은 컴퓨트·인프라에 약 $900.9B를 약정했고, 그중 $451.6B가 2030년 말 전에 나간다. 상장 후 유동성 약 $251.4B의 약 1.8배다(우리 계산)
2. 약정의 절반인 $451.2B는 서명했지만 아직 시작되지 않은 임대다. 남이 아직 짓고 있는 데이터센터라는 뜻이다
3. 병목은 칩·전력보다 **건물을 지을 상대방의 자금 조달**이다. $186.2B가 상대방의 자금·시설·인허가 확보 여부에 걸려 있고, Lambda의 $34.9B 계약은 시설 임대를 못 구해 이미 해지 가능 상태다

## 2. 인용된 수치와 출처

모든 "Anthropic 424B4" 수치는 2026-12-02 SEC EDGAR 424B4 원문에서 문자열 검색으로 존재를 확인했어요.

| 수치 | 출처 | 확인일 |
|---|---|---|
| 약정 총액 $900.9B, 2030년 말까지 $451.6B, 12개월 내 $70.7B | 424B4, Business / Liquidity and Capital Resources | 2026-12-02 |
| 분해: 고정 표 $319,993M, 단기 $17.4B, 미개시 임대 $451.2B, 9-30 이후 $105.7B, 이후 단기 $6.6B | 424B4, Contractual Obligations | 2026-12-02 |
| 연도별 고정 지급 (2026 Q4 $5,231M ~ 2030 $45,070M, 이후 $148,418M) | 424B4, Contractual Obligations 표 | 2026-12-02 |
| 조건부·해지 가능 약정 $186.2B, 고정가 없는 약정 $150~175B (Google TPU $125~150B, AMD $20B 초과) | 424B4 | 2026-12-02 |
| 거래 상대방 8곳 금액·기간·조건 (Microsoft, Google, Amazon, SpaceXAI, AMD, Nscale, Lambda, Broadcom) | 424B4, Infrastructure Service Arrangements / Equipment Leases | 2026-12-02 |
| 유동성 $146.6B (현금 $95.6B, 단기투자 $36.3B, 신용한도 여유 $14.8B), 순 조달액 약 $104.8B | 424B4 | 2026-12-02 |
| 파트너 전환사채 한도 최대 $77.0B, Broadcom $42.0B 연 9%(조건 미달 시 13%) | 424B4, Convertible Notes | 2026-12-02 |
| 매출 9개월 $33.2B(+1,206%), 영업현금흐름 +$6.6B, 설비투자 $925M | 424B4, MD&A / 현금흐름표 | 2026-12-02 |
| 누적 조달 $141.1B | 424B4 | 2026-12-02 |
| 공모가 $83.00, 신주 956,351,354주, 공급사 사모 $26.0B | 424B4 표지 | 2026-12-02 |
| Class F 의결권 50.1%, LTBT 이사회 과반, controlled company | 424B4 표지 | 2026-12-02 |
| 인용 문구 4개 ("primarily consumption-based…", "did not secure the facility lease…", "financing sources or partners who guarantee…", "sought quantities of compute…in excess…") | 424B4 원문 | 2026-12-02 |
| 그리드 업그레이드 비용 부담 약속 | Anthropic 뉴스룸 (기존 글에서 이미 인용) | 기존 링크 |

**우리 계산 (jsonhouse derived)**: 상장 후 유동성 $251.4B = 146.6 + 104.8 / 1.8배 = 451.6 ÷ 251.4 / 12개월 약정 비중 28% = 70.7 ÷ 251.4 / 미개시 임대 비중 50.1% / 조건부 비중 20.7% / 신주 공모 총액 약 $79.4B = 956,351,354 × $83 / 공급사 비중 약 25% = 26.0 ÷ (79.4 + 26.0) / 약정 ÷ 누적 조달 약 6.4배 = 900.9 ÷ 141.1. 다섯 덩어리 합계 900.893 ≈ 900.9 검산 완료.

## 3. 적용된 스타일과 근거

jsonhouse DNA. 카테고리 ai-data-statistics(CAT5)라 CAT1~6 기본값이에요. 5단계: 훅+TL;DR → 팩트·데이터(분해표, 상대방 조건표, 유동성 표) → 이면 분석("Why the Bottleneck Is Financing, Not Hardware", 공급사 순환 구조) → 큰 그림(업계 구조, 전력 반론) → 실용 결론(Claude로 개발하는 사람 관점)+FAQ. 데이터형 필수 요소인 Methodology, Limitations, Update Cadence and Changelog, Raw data 콜아웃을 넣었어요.

## 4. 이면 분석 핵심

Anthropic Direct는 "건물은 일찍, 칩은 늦게" 약정하는 구조라서 건설 자본을 개발사·임대인·대주의 대차대조표로 넘겨요. 그 상대방들은 Anthropic의 임대 계약서를 담보로 돈을 빌려야 착공할 수 있고, 그래서 약정의 20.7%가 상대방의 자금 조달 성공에 걸려 있어요. 여기에 공급사 7곳이 공모 자금의 약 4분의 1을 내고, 그 돈이 다시 그들의 칩·클라우드 대금으로 돌아오는 순환까지 더해져 "병목은 돈"이라는 기웅의 가설을 숫자로 뒷받침해요.

## 5. 의심스러운 사실 관계 / 확인 필요

- **가설을 조정했어요.** 원래 가설은 "기술 병목을 돈으로 푼다"였는데, 공모 설명서가 보여주는 건 정확히는 "Anthropic이 아니라 **건물을 지을 상대방**의 자금이 병목"이에요. 본문도 이 방향으로 썼어요
- **전력 반론은 약하게 다뤘어요.** "2026년 데이터센터 절반 지연" 같은 통계는 1차 보고서(Sightline 등)를 확인하지 못해서 숫자 없이 "대부분의 보도"로만 적었어요. 1차 출처를 찾으면 숫자를 넣을 수 있어요
- **$251.4B는 단순 합이에요.** RSU 세금 원천징수 $3.8B(공모가 범위 중간값 $74 기준; $83이면 더 커요), 제한 현금, 9-30 이후 현금흐름을 빼거나 더하지 않았어요. Limitations에 적었어요
- **"약 25%"의 분모**는 신주 공모 총액(수수료 차감 전) + 사모 $26.0B예요. 순 조달액 $104.8B를 분모로 쓰면 약 24.8%라 결론은 같아요
- **"미개시 임대 = 아직 짓는 중"은 해석이에요.** 공모 설명서는 공사 현황을 밝히지 않아요. 본문 Limitations에 "임대가 시작되지 않았다는 뜻이지 착공 전이라는 뜻은 아니다"라고 적었어요
- **상장 첫날 주가, 개인투자자 배정 비율(최대 20%), 시리즈 F~H 금액**은 2차 보도뿐이라 본문에 쓰지 않았어요
- **투자 조언 아님**을 Limitations에 명시했어요. 주가 전망은 쓰지 않았어요
- 공모 설명서 속 "SpaceXAI (formerly X.AI LLC)" 표기를 그대로 썼어요

## 6. 내부 링크 목록과 검증 결과

| 링크 | `_posts/` 존재 |
|---|---|
| `/posts/llm-price-war-balance-sheet-2026/` | 있음 (`2026-08-21-llm-price-war-balance-sheet-2026.md`) |
| `/posts/6g-agi-convergence-2026/` | 있음 (`2026-08-21-6g-agi-convergence-2026.md`, 같은 CLUSTER_AI_INFRA) |

외부 1차 출처 링크: SEC 424B4, SEC S-1/A-3, Anthropic 뉴스룸(전기요금 약속).

## 7. 커버 이미지 프롬프트 전문

CLUSTER_AI_INFRA는 §8 소재 풀에 따로 없어서 "그 외 / 신규 — 지질과 재료"를 써요. 최근 이 계열 커버(암석 코어, 콘크리트 쐐기, 철 운석, 산화 구리판)와 겹치지 않게 **날것의 흑요석 덩어리 하나**로 했어요. 처음 생각한 공사 중인 계단은 계단 칸이 셀 수 있는 반복 요소라 P6 위험이 있어서 뺐어요.

- 가로세로비: 16:9
- 저장 경로: `assets/img/posts/anthropic-compute-commitments-2026-cover-raw.png`
- 이미지 생성 모델로 만들 것. 코드로 그리지 말 것

```
PURPOSE: Editorial cover art for a technical blog post. Decorative only.
It must not depict data, and it does not need to relate to the article topic.

SUBJECT: A single fist-sized lump of raw black obsidian volcanic glass, with
one broad smooth conchoidal fracture face and rough matte edges elsewhere,
free of any markings, engravings or carved shapes.

SCENE: The obsidian rests on a slab of rough dark stone. Light slides across
the glassy fracture face in one long soft highlight; the rough far edge
catches a thin warm rim of light.

COMPOSITION: Wide horizontal establishing shot. One dominant subject placed on
the left or right third, not dead center. Clear foreground-to-background
separation with real depth. Keep the outer 8% of the top and bottom edges free
of critical detail — the frame is cropped to 1.91:1 afterwards.

STYLE: High-end technical magazine cover art. Photographic realism with an
editorial, restrained mood. Tactile real-world materials with visible surface
texture — machined metal, glass, stone, paper, fabric. Shallow depth of field.
Single subject, generous empty space, quiet and precise rather than busy.

LIGHTING & COLOR: Deep navy base environment (#0F172A). Cool cyan key light
(#38BDF8) raking from one side; warm amber rim light (#F59E0B) from the
opposite edge. Strong directional light with soft falloff. No flat ambient
fill, no uniform studio lighting.

AVOID: text, letters, numbers, captions, watermarks, logos, brand marks,
charts, graphs, axes, bars, gauges, readable scales or dials, UI screenshots,
app windows, code editors, robots, humanoids, androids, human faces, hands,
brains, glowing orbs, circuit-board motifs, holographic HUD overlays, neon
cyberpunk cliché, stock-photo business people, collage, split panels, grids of
thumbnails, borders, frames, vignette.

ASPECT RATIO: 2048x1152

MUST KEEP: Exactly one subject. Consistent light direction across the whole
frame. Large areas of unbroken dark background. Nothing that could be read as
a measurement.
```

alt 초안(장면 서술): "A single lump of raw black obsidian on rough stone, cyan light sliding across its glassy fractured face and amber on one edge"

## 8. 검증 결과

- `post-validation.sh` (2026-12-02, 커버 반영 후): PASSED, ERROR·WARN 없음
- `image_validation.py --report`: 이 슬러그 OK (커버 1200×630, 64KB, 22,358색)
- `geo_validation.py --report`: 이 슬러그 ok
- `taxonomy_validation.py`: 이 글 관련 경고 없음 (출력된 WARN 5건은 기존 CLUSTER_AI_CONTENT_POLICY 글)
- 본문 약 2,140단어, 가장 긴 문단 78단어 (B8 기준 120 이하)
- 품질 자가 점수: technical_accuracy 8.5 × 0.30 + structural_quality 8.5 × 0.25 + practical_value 7.5 × 0.25 + data_completeness 9.0 × 0.20 = **8.35** (기준 7.0). 실용 가치가 가장 낮은 이유는 개발자 관점 결론이 "용량·한도 변동 대비" 수준에 머물러서예요
- 제목 56자, 설명 155자, 비교표 4개, FAQ 5개, 내부 링크 2개, 1차 출처 인라인 링크 3개, 데이터 링크 있음
- 데이터 파일: 필수 13필드, key_facts 9개, faq_summary 4개, primary_sources 3개, attribution 6키, `license` 없음, `data_updated` 2026-12-02 일치

## 9. 다음 단계

- 2026-12-02 기웅 승인 → 같은 날 발행. 파일 날짜를 12-08에서 12-02로 바꿨어요 (슬러그 불변)
- 발행 전 `data_updated`를 그대로 둘지(공모 설명서 확인일), 발행일로 올릴지 결정 필요 없음 — 원문 수치가 바뀌지 않으므로 그대로 둬요
- 첫 갱신: Anthropic 2026 회계연도 10-K 제출 시
