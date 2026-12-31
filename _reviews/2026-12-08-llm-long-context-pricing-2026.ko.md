# 리뷰 리포트 — llm-long-context-pricing-2026

- 초안: `_drafts/2026-12-08-llm-long-context-pricing-2026.md`
- 데이터: `_data/2026-12-08-llm-long-context-pricing-2026.json`
- 이미지 팩: `_reviews/2026-12-08-llm-long-context-pricing-2026.images.md`
- 슬롯: 화요일 데이터형 (Format D), CLUSTER_LLM, 카테고리 ai-data-statistics
- 무인 예약 실행(`jsonhouse-tuesday-data-draft`, 2026-12-07 월요일 실행)으로 만들었어요. 기획 승인을 받을 수 없어서 기획안을 0절에 함께 적었어요

## 2026-12-30 수정 기록 (이 절이 아래 내용보다 우선한다)

아래 0~9절은 12-07 데이터로 쓴 기록이다. 초안과 데이터 파일은 12-28 스냅샷으로 갱신했다.

| 항목 | 이전 | 지금 |
|---|---|---|
| 집계 | 55개 중 22개 (40%) | 60개 중 23개 (38%). 스냅샷 24개 |
| 7월 이후 추가 모델 | OpenAI·xAI 12개 전부, Anthropic 9개 중 1개 | OpenAI·xAI 13개 전부, Anthropic 11개 중 1개, Google 8개 중 0개 |
| 요청 전체에 적용 | OpenAI·xAI는 우리 해석 | 두 회사 공식 페이지에 명시 (12-30 확인) |
| Grok 4.7 경계 | 200,000 토큰 다음부터 | 200,000 토큰**부터** |
| Gemini 3.1 Pro Preview 상위 요금 | 기록 없음 | $4.00/$18.00, 캐시 $0.40 (12-30 원문 확인). 23개 집계에는 넣지 않았고, 넣으면 24개 |
| 비교 모델 | GPT-6.2-astra, Sonnet 5.5, Opus 5.5, Gemini 4 Hydrogen | GPT-6.3-astra, Sonnet 5.6, Opus 5.6, Gemini Helium (가격 같음) |
| Mistral Small 4 | 300K 비용 $0.051 | 창이 256K라 비용 없음 |

5절의 의심 항목 중 Gemini 상위 요금, 요청 전체 적용, 표에 나온 OpenAI 모델의 컨텍스트 창(105만)은 해소됐다.

**발행 전 확인**
- `date`와 파일 날짜, Changelog 날짜를 실제 발행일로 맞춘다
- ⚠ 2027년에 발행하면 제목 연도 규칙(A2)에 걸린다. 제목을 바꿀지 정해야 한다
- 가격 데이터는 7일 규칙에 따라 2027-01-04까지 유효하다

## 0. 기획안 (PRIMARY_SOURCE_GUIDE 기획 승인 요청 형식)

**주제**: LLM API의 롱컨텍스트 할증 — 프롬프트가 일정 길이(100K/200K/272K)를 넘으면 단가가 오르는 구간 요금. 누가, 어디서부터, 몇 배를 받는지와 그 변화를 20개 주간 스냅샷으로 정리.

**백로그 검토**: `_plans/topic-backlog.md`의 화요일 후보 1건("같은 글, 다른 토큰 수", 토크나이저 실측)은 측정 승인 칸이 "보류"(API 키 측정 안 함, 2026-11-29 결정)라 건너뛰었어요. 그래서 기존 기준으로 직접 골랐어요.

**1차 출처 경로**: ① 시계열 축적(주력) + ④ 정규화(보조)
- ① 공급사 가격 페이지는 오늘의 구간 요금만 보여주고, 언제 구간이 생겼는지·어떤 모델이 사라지며 구간이 같이 사라졌는지는 남기지 않아요. `_data/pricing_history/` 20개 파일의 모델별 note에만 남아 있어요
- ④ 6개사의 임계값(100K/200K/272K)과 배수(입력·출력·캐시 각각)를 한 표로 통일하고, 같은 요청(입력 300K + 출력 10K)의 실제 비용을 계산했어요

**판별 테스트 통과 논리**: "구간 요금이 있는 모델이 7월 5/38에서 12월 22/55로 늘었다", "7월 이후 추가된 OpenAI·xAI 모델 12개는 전부 구간 요금, Google 8개·Anthropic 9개 중 8개는 없음" 같은 수치는 어느 공급사 페이지에도 없어요. 원본이 덮어써지는 데이터를 우리가 주간으로 쌓은 결과라 AI가 우리를 건너뛰고 원출처로 갈 수 없어요. 300K 요청 비용과 "임계값 한 토큰 너머의 점프" 표도 우리가 만든 파생 수치예요.

**기존 글과의 겹침**: 필러 `llm-api-pricing-2026`이 "flat vs tiered는 전략적 분기"라는 문단(본문 180~186행)으로 정성적으로 다뤄요. 다른 가격 글 4편(`llm-price-changes`, `llm-output-price-ratio`, `llm-cache-pricing`, `frontier-llm-price-cuts`)은 롱컨텍스트 구간을 **명시적으로 제외**했어요. 이 글은 그 빈칸을 수치로 채우는 글이라 겹침은 필러의 한 문단 수준이라고 판단했어요. 필러 문단과 표현이 겹치는지 봐 주세요.

**갱신 약속**: 주간 가격 스냅샷(매주 월요일, `pricing-snapshot` 스킬)이 이미 돌고 있어서 추가 수집 부담이 없어요. 본문에는 "구간이 추가·제거·가격 변경되거나 새 모델이 들어올 때 갱신"으로 적었어요(매주 갱신 약속은 하지 않았어요).

**경쟁 데이터셋과 이기는 축**: pricepertoken류 비교 사이트는 기본 구간 단가만 보여주는 게 일반적이에요(이번 실행에서 경쟁 사이트를 직접 확인하지는 않았어요). 이기는 축은 ① 구간 요금의 시계열(우리만 보유), ② 배수의 정규화(입력/출력/캐시 분리), ③ 같은 정가 모델끼리 실제 청구액이 1.93배 갈린다는 파생 비교예요.

## 1. 핵심 주장 요약 (3줄)

1. 2026-12-07 기준 추적 모델 55개 중 22개(40%)가 프롬프트 길이에 따른 할증 구간을 두고 있어요(7월 16일 38개 중 5개, 13%).
2. 시장은 공급사 단위로 갈렸어요: 7월 이후 추가된 OpenAI·xAI 모델 12개는 전부 할증 구간이 있고, Google 추가 8개와 Anthropic 추가 9개 중 8개는 없어요.
3. 할증은 전체 요청에 붙는 "절벽"이라, 정가가 같은 모델도 300K 요청에서 1.93배 차이가 나요(GPT-6.2-sol $1.35 vs Claude Sonnet 5.5 $0.70).

## 2. 인용된 수치/벤치마크 출처 목록

| 수치 | 출처 | 확인일 |
|---|---|---|
| 구간 요금 행 수 5/38 → 22/55, 날짜별 표 | `_data/pricing_history/` 20개 파일 note, 스크립트 집계 | 2026-12-07 |
| OpenAI 272K, 2x/1.5x/2x, 16개 중 14개 | OpenAI 가격 페이지(12-07 스냅샷) | 2026-12-07 |
| xAI 200K, 2x/2x/2x, 7개 전부 | xAI 모델 페이지(12-07 스냅샷) | 2026-12-07 |
| Haiku 5.5 100,000토큰 초과 시 $0.50/$2.50, 캐시 $0.05, 캐시 읽기·쓰기도 프롬프트 길이에 포함 | Anthropic 가격 페이지(스냅샷 + 이번 실행 원문 재확인) | 2026-12-07 |
| "Claude 4.6 and later models (except Claude Haiku 5.5) … full 1M token context window at standard pricing" | Anthropic 가격 페이지 원문 | 2026-12-07 |
| Gemini 4 네 모델 200K 분할 없음 | Google 가격 페이지(스냅샷 note + 이번 실행 원문 재확인) | 2026-12-07 |
| GPT-5.6-sol 롱컨텍스트 $8/$30 → $10/$45 | 12-07 스냅샷 note | 2026-12-07 |
| Gemini 2.5 Pro 2x 입력/1.5x 출력 | 11-10 스냅샷 note ($1.25/$10 → $2.50/$15) | 2026-11-10 |
| 300K 요청 비용, 임계값 점프, 배수 | jsonhouse 파생(스크립트, assert로 재검증) | 2026-12-07 |
| Claude 4.7+ 토크나이저 약 30% 더 많은 토큰 | Anthropic 가격 페이지(스냅샷 공통 note) | 2026-12-07 |

## 3. 적용된 스타일 + 근거

**jsonhouse DNA** (CAT5 ai-data-statistics). 데이터형 화요일 글이라 맥락(왜 갈렸나) + 표 5개 + 실무 시사점 구조예요. 5단계: 훅+TL;DR → Methodology·시계열·공급사별 표(팩트+데이터) → "Why the Market Split"(이면 분석) → 300K 비용·절벽 표와 Builders 섹션(큰 그림·실용) → FAQ.

## 4. 이면 분석 핵심

KV 캐시 메모리는 프롬프트 길이에 비례해 커지므로 긴 요청이 더 비싸요. 구간 요금은 그 비용을 긴 요청에 바로 물리는 방식이고, 균일 요금은 짧은 요청이 다수라는 데 베팅해 비용을 평균화하는 방식이에요. Anthropic의 유일한 예외가 가장 싼 Haiku 5.5라는 점이 이 비용 해석을 뒷받침하고, Google은 구간을 없애는 대신 Gemini 4 기본 단가를 올렸다는 해석은 우리 추론이라고 본문에 밝혔어요.

## 5. 의심스러운 사실 관계

- **OpenAI 구간 요금의 시작 시점**: 7-28 note에 "<272K" 표시가 이미 있었는데 가격은 8-24(GPT-5.6-sol)·9-01(6개)부터 기록돼요. 8-24 스냅샷 note는 "OpenAI가 이전엔 균일 요금"이라고 적었지만 7-28 note와 충돌해요. 본문은 "기록 시점 기준이며 7~8월 OpenAI 수치는 하한"이라고만 썼어요
- **Gemini 3.1 Pro Preview 고구간 가격**: 8-10까지 $4.00/$18.00(캐시 $0.40)으로 기록되고 그 뒤로는 "higher tier"라고만 적혀 있어요. 이번 실행의 웹 확인도 도구 요약본($4/$18/$0.40 일치)이라 원문 검증이 아니에요. 7일 신선도 규칙 때문에 본문 표에서는 "Not recorded"로 두었어요. 기웅이 페이지에서 확인해 주시면 값을 넣을 수 있어요
- **전체 요청 적용 규칙**: Anthropic만 명시. OpenAI·xAI는 페이지 문구 해석이라 Limitations와 본문에 그렇게 적었어요. 300K·절벽 표가 이 가정에 기대요
- **OpenAI 컨텍스트 창 미기록**: 300K 예시는 272K 초과 구간이 있으니 300K를 받는다고 가정했어요(Limitations에 명시)
- **Haiku 5.5 vs GPT-6 Luna 2.6배**: $0.175 / $0.0675 = 2.59배를 반올림했어요

## 6. 내부 링크 목록 + 검증 결과

| 링크 | 대상 파일 | 존재 |
|---|---|---|
| `/posts/llm-output-price-ratio-2026/` | `_posts/2026-12-03-llm-output-price-ratio-2026.md` | 있음 |
| `/posts/llm-api-pricing-2026/` | `_posts/2026-07-17-llm-api-pricing-2026.md` | 있음 |
| `/posts/llm-cache-pricing-2026/` | `_posts/2026-08-01-llm-cache-pricing-2026.md` | 있음 |

## 7. 커버 이미지 프롬프트

CLUSTER_LLM 소재 풀(광학과 굴절)에서 골랐어요. 최근 LLM 커버(프리즘, 쐐기, 구, 소리굽쇠, 흑요석, 디캔터 마개, 문진)와 겹치지 않게 **한쪽 끝이 완만하게 휜 통유리 막대 하나**로 했어요. 빛이 막대 안을 따라 흐르는 장면이라 눈금·반복 요소가 없어요.

- 가로세로비: 16:9
- 저장 경로: `assets/img/posts/llm-long-context-pricing-2026-cover-raw.png`
- 이미지 생성 모델로 만들 것. 코드로 그리지 말 것

```
PURPOSE: Editorial cover art for a technical blog post. Decorative only.
It must not depict data, and it does not need to relate to the article topic.

SUBJECT: A single long rod of solid clear optical glass, about as thick as a
finger, lying on its side. Straight for most of its length, then bending in
one gentle smooth curve near the far end. Polished ends, no markings,
engravings, notches or text anywhere on it.

SCENE: The rod rests on a slab of rough dark slate. Light enters one polished
end and travels inside the glass, so the curve glows softly and the far tip
throws a small warm spot of light onto the slate.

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

alt 초안(장면 서술): "A solid glass rod with a gentle bend resting on dark slate, glowing amber inside while cyan light falls across the stone"

## 8. 검증 결과

2026-12-07 실행 결과:

| 검사 | 결과 |
|---|---|
| `post-validation.sh` (A·B 섹션) | 통과. ERROR 0, WARN 0 |
| `geo_validation.py` (D1~D6) | 통과. 본문 1차 출처 링크 7개(6개사 + Anthropic 재인용), primary_sources 6개, key_facts 9개, attribution 완비, license 없음 |
| `image_validation.py` (C) | 통과. 커버 1200×630, 79KB |
| `taxonomy_validation.py` | 이 글 문제 없음 (deprecated 클러스터 기존 글 5개 WARN은 원래 있던 것) |
| `link_graph.py --report` | ERROR 0 |

- 제목 52자, description 150자
- 집계는 스크래치패드 스크립트(`longctx.py`)로 하고 assert로 대표값(GPT-6.2-astra 고구간 $16/$60, Haiku 5.5 5배, Grok 4.7 캐시 $1.00, 행 수 22/55, 300K 비용)을 다시 확인했어요. 데이터 JSON도 같은 출력에서 생성해 손으로 옮긴 숫자가 없어요
- 초안을 쓴 뒤 스크립트 출력과 대조해 과장된 문장 3개를 고쳤어요: "매달 증가"(실제로는 11-23 정점 뒤 감소), "모든 공급사가 전체 요청에 적용"(Anthropic만 명시), "Gemini Pro가 2배"(입력 2배·출력 1.5배)

**품질 자가 점수**: technical_accuracy 8.0 × 0.30 + structural_quality 8.5 × 0.25 + practical_value 8.5 × 0.25 + data_completeness 8.5 × 0.20 = **8.35**
(technical_accuracy를 깎은 이유: OpenAI 시작 시점 기록 공백, Gemini 3.1 Pro 고구간 값 미기록, OpenAI·xAI 전체 요청 적용은 해석)

## 9. 다음 단계

- 기획과 초안을 함께 검토해 주세요. 승인 전에는 커밋·발행하지 않았어요
- 승인되면 `publish-post`로 `_posts/`로 옮길 때 날짜를 실제 발행일로 맞춰 주세요(파일 날짜 접두사 2026-12-08)
