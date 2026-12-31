# Phase 5 리뷰 리포트 — llm-speed-tiers-2026

- 초안: `_drafts/2026-12-11-llm-speed-tiers-2026.md`
- 데이터: `_data/2026-12-11-llm-speed-tiers-2026.json`
- 이미지 팩: `_reviews/2026-12-11-llm-speed-tiers-2026.images.md`
- 슬롯: 금요일 분석형 (2026-12-11), 무인 예약 실행으로 작성
- 카테고리 / 클러스터 / 포맷: ai-models-intelligence (CAT1) / CLUSTER_LLM / A
- 자료 확인일: 2026-12-10 (공급사 페이지 원문을 직접 받아 읽음)

## 2026-12-31 수정 기록 (이 절이 아래 내용보다 우선한다)

`_plans/2026-12-30-neon-fact-check-report.md` 2절의 14개 점검 항목을 초안, 데이터 JSON, 리뷰 리포트에 반영했다. 기준 스냅샷은 `2026-12-28`, 공식 문서 재확인일은 `2026-12-30`이다.

| # | 항목 | 이전 | 지금 |
|---|---|---|---|
| 1 | OpenAI Fast 속도 | "up to 2.5x faster" | 현행 가이드는 모델마다 다르다고만 표기 (2.5x는 7-30·8-05 GPT-5.6 변경 기록 수치라 GPT-6 계열에 미적용, Limitations 명시) |
| 2 | OpenAI Fast 용량 부족 시 | "Not stated in the guide" | 트래픽 급증 시 일부 요청을 표준으로 낮추고 표준 요금 과금 (`service_tier: "default"`) |
| 3 | Fast 배율 | "Fast is 2x" | GPT-6 계열 2x, GPT-5.5는 2.5x ($12.50/$75) |
| 4 | DeepSeek 피크 시간 | 평일 피크 | 평일 피크(**중국 공휴일 제외**) 반영 |
| 5 | FAQ 1 최고 배율 | "two to six times" | "1.8 to six times" (Google Priority 1.8x 반영) |
| 6 | 속도 vs 모델 비교 | 일반 결론 ("further than choosing a model") | Sol↔Astra 비교 범위로 한정 (전체 카탈로그에서 Luna↔Astra 차이는 80배) |
| 7 | "$2" 비교 문구 | "Two teams paying $2 per million input" | "표준 가격이 $2인 같은 모델을 쓰는 두 팀"으로 수정 |
| 8 | OpenAI 저가 옵션 설명 | "synchronous-style option" | 비동기 8시간 백그라운드 창으로 수정 |
| 9 | 백그라운드 조건 | `service_tier` set to Standard | `service_tier` set to `default` (Standard 처리) |
| 10 | OpenAI Flex 오류 | `429 Resource Unavailable` | HTTP `429` (`flex_unavailable`) |
| 11 | Anthropic Fast 한도 | `429` with `retry-after` | `429` (`retry-after`) 또는 `529` (한도·용량 초과 시) |
| 12 | Google Flex 업그레이드 | 절대 표준으로 올리지 않음 | Flex **지원 모델**에 한정 (미지원 모델은 표준으로 실행될 수 있음) |
| 13 | 지역 가산 10% | 모든 티어에 일괄 적용 | OpenAI 2026-03-05 이후 출시 모델, Anthropic Claude 4.6 이상에 한정 |
| 14 | 신규 모델 반영 | 12-10 기준 | GPT-6.3 Astra (12-11, 5단: Flex·Ultrafast 없음), Claude Opus 5.6 (12-21, Fast는 Google Cloud에서만) 추가 |

**유지한 항목 (원문 확인됨)**
- `x-gemini-service-tier` 응답 헤더: Google `generateContent`용 Priority 가이드 예제에 존재하므로 초안 유지.
- Google Priority "9개 텍스트 모델": 초안이 "we read" 범위로 한정해 적었으므로 유지.

**발행 전 확인**
- `date`, 파일 날짜, Changelog 날짜를 실제 발행일로 맞춘다.
- ⚠ **2027년 발행 시 제목 연도 규칙(A2) 저촉**: 제목에 `"2026"`이 포함돼 있으므로 **2026-12-31** 내 발행하지 않을 경우 제목·슬러그 조정 필요.
- 가격 데이터는 2026-12-28 스냅샷 기준 2027-01-04까지(12-30 공식 문서 재확인 기준 2027-01-06까지) 유효하다.

## 주제 선정 근거

- 이번 주 금요일(1211) 주제 후보 파일이 없어 자율 선정했다. `_plans/2026-11-29-friday-1204-topic-candidates.md`는 다른 주 파일이라 쓰지 않았다.
- 12-07 스냅샷의 변동(GPT-5.6-sol 프로모션 종료, Gemini 4 Argon·Carbon 2배, 4개 모델 퇴장)은 `llm-price-changes-2026`, `frontier-llm-price-cuts-2026`, `llm-model-retirements-2026`, 대기 중인 `llm-long-context-pricing-2026` 초안이 이미 다뤄서 피했다.
- 대신 기존 글 어디에도 주제로 다뤄지지 않은 **속도 티어 요금**을 골랐다. 계기는 OpenAI의 12-04 Admin API 변경(프로젝트별 선택 서비스 티어 허용 설정)과 11-17 변경(GPT-6.2에서 Flex 제외, 2h/8h 백그라운드 완료창 도입)이다. 11-17은 "최근 1~2주"보다 조금 오래됐다. 12-04 사건을 훅으로 쓰고, 11-17 사건은 분석 대상으로 삼았다.

## 1. 핵심 주장 요약 (3줄)

1. 같은 모델(GPT-6.2 Sol)이 속도 하나로 6개 가격을 갖는다: 0.5배(Batch)부터 6배(Ultrafast 정가, 2027-03-01부터)까지 12배 차이이며, 이는 Sol↔Astra 모델 간 차이(4배)보다 크다.
2. 느린 쪽은 50%로 수렴했고(OpenAI·Anthropic·Google Batch, DeepSeek 비피크), 빠른 쪽은 수렴하지 않았다(Fast 2배, Google Priority 1.8배, Ultrafast 6배).
3. OpenAI는 신모델에서 Flex(50% 할인, best effort)를 없애고 30%/40% 할인 완료창으로 바꿔 싼 쪽 할인 폭을 오히려 줄였다.

## 2. 인용된 수치 / 출처 목록 (모두 2026-12-10 확인)

| 수치 | 출처 |
|---|---|
| GPT-6.2 Sol Standard $2/$10, Batch $1/$5, Fast $4/$20, Ultrafast 프로모 $6/$30·정가 $12/$60 | [OpenAI pricing](https://developers.openai.com/api/docs/pricing) |
| GPT-6.2 Astra Standard $8/$40 | 같은 페이지 |
| GPT-6 Astra Ultrafast $60/$300, GPT-6.1 Sol Ultrafast $12/$60 (=6배) | 같은 페이지 |
| Ultrafast GPT-6.2: 2027-02-28까지 3배, 2027-03-01부터 6배 (태평양 시간) | 같은 페이지 |
| 백그라운드 2h 30%↓, 8h 40%↓ (GPT-6.2 Astra/Sol, 6.1 Terra, 6 Luna) | 같은 페이지 + [background guide](https://developers.openai.com/api/docs/guides/background) |
| 2h/8h 백그라운드가 만든 캐시를 Standard 요청이 재사용 불가 | background guide |
| Flex = Batch 요율, 신모델 미지원, 은퇴일 미공개, 429 시 과금 없음 | [Flex guide](https://developers.openai.com/api/docs/guides/flex-processing) |
| Fast "up to 2.5x faster", Priority→Fast 개명 2026-07-30 | [Fast guide](https://developers.openai.com/api/docs/guides/fast-mode), pricing |
| Ultrafast "up to 14x faster" (GPT-5.6 Sol 프리뷰 발표, 2026-08-13) | [OpenAI changelog](https://developers.openai.com/api/docs/changelog) |
| 12-04 Admin API 서비스 티어 설정, 11-17 완료창 도입 | changelog |
| OpenAI Batch 24시간, 50% | OpenAI batch guide |
| Anthropic Fast: Fable 5.2 $16/$80, Opus 5.5 $8/$40, 2.5배 OTPS, Batch와 병용 불가 | [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing), [fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode) |
| Anthropic Batch 50%, 대부분 1시간 내, 24시간 후 만료 | [batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) |
| Google Batch·Flex 50%, Priority 1.8배(9개 텍스트 모델), Flex 1~15분 목표, Priority 초과분 Standard 다운그레이드·Standard 과금 | [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing), [Flex](https://ai.google.dev/gemini-api/docs/flex-inference), [Priority](https://ai.google.dev/gemini-api/docs/priority-inference) |
| DeepSeek 피크 = 비피크 2배, 피크 시간대 | [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing) |
| DeepSeek 비피크 요금 첫 기록 2026-08-17 | 우리 `_data/pricing_history/2026-08-17.json` |
| Anthropic 컴퓨트 약정 $900.9B | 기발행 `anthropic-compute-commitments-2026` |

jsonhouse 계산값(본문·표 헤더에 "jsonhouse derived" 표기): 배율 전부, 8h $1.20/$6.00·2h $1.40/$7.00, 10M+2M 작업비 $20~$240, 12배·4배, Flex 대비 +20%/+40%, DeepSeek 피크 35/168시간(약 21%).

## 3. 적용 스타일 + 근거

**jsonhouse DNA.** CAT1(ai-models-intelligence) 가격 분석이므로 STYLE_GUIDE ④ 선택표의 "CAT1~2 → 합성 스타일"에 해당한다. 5단계: ① 훅+TL;DR → ② 사다리 표·GPT-6.2 Sol 6가격 표 → ③ 이면 분석 2개 섹션("Why Providers Started Pricing Time", "OpenAI Narrowed the Cheap End") → ④ Bigger Picture → ⑤ 실용 결론 6개 + FAQ.

## 4. 이면 분석 핵심

속도 티어는 GPU 한 장을 여러 요청에 나눠 처리량을 파느냐, 한 요청에 몰아 속도를 파느냐의 가격표이며, Google(“off-peak, sheddable compute”)과 DeepSeek(시간대 요금)이 수요 골짜기를 할인으로 파는 구조를 직접 드러낸다. 빠른 쪽은 컴퓨트가 부족할 때 가격으로 배급하는 장치로 읽히며(6배, 별도 레이트 리밋, 관리자 스위치), 출시 할인 후 정가 복귀라는 기존 패턴이 모델이 아니라 티어에 적용됐다. 모두 공급사가 이유를 밝히지 않아 본문에서 "our reading / interpretation"으로 명시했다.

## 5. 의심스러운 사실 관계 (검토 요청)

- **Google Priority 배율 불일치**: 가이드 표는 "75-100% more than Standard"인데 가격 페이지는 우리가 본 9개 텍스트 모델 모두 1.8배(+80%)다. 본문은 가격 페이지 값을 쓰고 가이드 문구도 함께 적었다.
- **Ultrafast 속도**: 현행 모델의 속도 배수는 공개되지 않았다. "14x"는 8월 GPT-5.6 Sol 프리뷰 발표 문구라 현행 모델에 적용하지 않는다고 Limitations에 명시했다.
- **12-04 Admin API 해석**: 변경 문구는 "choose which optional service tiers projects can use"다. "티어 선택이 청구서를 몇 배로 만들 때 필요한 통제"라는 해석은 우리 해석이다.
- **"GPT-6.2 Astra·Sol만 6단"**: 백그라운드 완료창 + Ultrafast를 둘 다 가진 모델이 이 둘뿐이라는 근거는 가격 페이지의 Ultrafast 표(4개 모델)와 완료창 대상 모델(4개)의 교집합이다.
- **GPU 배치 트레이드오프**: 일반적인 추론 서빙 원리로 서술했고, 공급사 수치가 없다고 본문에 적었다.
- 11-17 사건은 발행일 기준 24일 전이다. "최근 1~2주" 기준에는 12-04 사건이 해당한다.

## 6. 내부 링크 + 검증

| 링크 | `_posts/` 존재 |
|---|---|
| /posts/llm-api-pricing-2026/ (2회) | ✅ 2026-07-17 |
| /posts/anthropic-compute-commitments-2026/ | ✅ 2026-12-02 (CLUSTER_AI_INFRA, 클러스터 밖 링크 1개) |
| /posts/llm-price-changes-2026/ | ✅ 2026-11-23 |
| /posts/llm-output-price-ratio-2026/ | ✅ 2026-12-03 |

미발행 초안(`llm-long-context-pricing-2026`)으로는 링크하지 않았다.

## 커버 이미지 프롬프트

이미지 생성 모델로 만들 것. 코드로 그리지 말 것. 가로세로비 16:9, raw 저장 경로 `assets/img/posts/llm-speed-tiers-2026-cover-raw.png` → 정규화 `assets/img/posts/llm-speed-tiers-2026-cover.jpg`.

```
PURPOSE: Editorial cover art for a technical blog post. Decorative only.
It must not depict data, and it does not need to relate to the article topic.

SUBJECT: A thick rectangular block of clear optical glass with polished, slightly bevelled edges.

SCENE: The glass block stands upright on its narrow end on a dark slate surface, a cool cyan beam entering one broad face and bending as it passes through, while warm amber light catches one vertical edge.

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

alt 초안: "A thick block of clear optical glass standing on end on dark slate, a cyan light beam passing through it at an angle"

## 품질 자가 점수

| 항목 | 점수 | 가중 |
|---|---|---|
| technical_accuracy | 8.5 | 2.55 |
| structural_quality | 8.5 | 2.13 |
| practical_value | 8.5 | 2.13 |
| data_completeness | 8.0 | 1.60 |
| **합계** | | **8.4** |

감점 사유: 속도를 실측하지 않았고, xAI·Mistral과 클라우드 재판매 요금을 다루지 않았다.
