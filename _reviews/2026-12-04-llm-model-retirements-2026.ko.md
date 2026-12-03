# 리뷰 리포트 — llm-model-retirements-2026

- 초안: `_drafts/2026-12-04-llm-model-retirements-2026.md`
- 데이터: `_data/2026-12-04-llm-model-retirements-2026.json`
- 이미지 팩: `_reviews/2026-12-04-llm-model-retirements-2026.images.md`
- 슬롯: 2026-12-04(금) 분석형. 무인 예약 작업 `jsonhouse-friday-analysis-draft`가 2026-12-03에 작성
- 주제 출처: `_plans/2026-11-29-friday-1204-topic-candidates.md` 1순위(기웅 승인 2026-11-29). 순위 재검토 조건 두 가지를 확인했어요
  - 11-30 스냅샷: 예고 없던 큰 변동 없음. 퇴장 1건(grok-build-0.1)은 오히려 이 주제의 사례라 본문에 넣었어요
  - Google 12-01 인상: 취소·연기되지 않았어요. 12-01 changelog에 Argon·Carbon $4/$20 적용이 기록돼 있어요
- 카테고리 / 포맷 / 클러스터: ai-models-intelligence (CAT1) / A / CLUSTER_LLM

## 1. 핵심 주장 요약 (3줄)

1. 11-30~12-11 사이에 공급사들이 모델을 끝내는 방식이 넷으로 갈렸어요: 오류(Anthropic·xAI), 예고된 종료(OpenAI), 조용한 재라우팅+새 모델 요금 청구(Google), 같은 ID 아래 모델 교체(DeepSeek).
2. Google 재라우팅은 2단계 가격 변경이에요. 12월엔 2.5 Pro 호출이 싸지고, 2027-01-01 3.8 Flash가 2배로 오르면 입력이 옛 2.5 Pro보다 20% 비싸져요. 입력:출력 10:1이 손익분기예요(우리 계산).
3. 방식 차이는 "모델 ID가 무엇을 약속하나"(모델 vs 경로), 용량 회수, 고객층에 따른 예고 기간으로 설명된다는 게 이 글의 해석이에요.

## 2. 인용된 수치·사실 출처 목록 (모두 2026-12-03 확인)

| 수치·사실 | 출처 |
|---|---|
| Sonnet 4.5: 09-30 deprecated, 11-30 retired, 대체 sonnet-5-5, 404 `not_found_error`, Bedrock엔 남음, 최소 60일 예고 | [Anthropic model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| gpt-5·mini·nano·pro·o3·o3-pro 12-11 종료, 예고 06-11, 대체 모델, 예고 정책(GA 6개월/변형 3개월/프리뷰 약 2주), 전용 용량 구매 가능 | [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations) |
| 2.5 Pro→3.8 Flash, 2.5 Flash→3.5 Flash-Lite 라우팅(12-01, 공지 11-02, 새 모델 요금), Omni 1.1→1.2(12-03, 공지 11-05), Argon→Carbon(12-15, 공지 12-01), "earliest possible" 문구 | [Gemini deprecations](https://aistudio.google.com/docs/deprecations), [Gemini changelog](https://aistudio.google.com/docs/changelog) |
| 09-18 changelog: 2.5 접근을 기존 사용자로 제한, 용량 사유 | Gemini changelog (요약 보고 기반, 아래 5절) |
| 3.8 Flash $0.75/$3.75/캐시 $0.075 (~12-31), $1.50/$7.50/$0.15 (01-01~), 3.5 Flash-Lite $0.30/$2.50/$0.03 | [Gemini pricing](https://aistudio.google.com/docs/pricing) |
| 2.5 Pro $1.25/$10.00/캐시 $0.125, 2.5 Flash $0.30/$2.50 | 우리 `_data/pricing_history/2026-11-30.json` (Google 가격 페이지에서 이제 독립 항목이 사라져 재확인 불가) |
| deepseek-flash → V4.1-Flash-1017 (10-17, ID·요금 그대로), 레거시 ID 수용 | [DeepSeek updates](https://api-docs.deepseek.com/updates), [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing) |
| grok-build-0.1 11-19 EOL, 날짜 접미사 ID는 갱신 안 됨 | [xAI release notes](https://docs.grok.com/docs/release-notes), [xAI models](https://docs.grok.com/docs/models) |
| 예고 일수 61/183/29/28/14, +20%/−25%, 손익분기 10:1, 예시 $22.50/$11.25/$22.50 | 우리 계산 (본문·데이터에 derived 표시) |
| 스냅샷 19개, ID 70개, 등장 32, 퇴장 11 | 우리 `_data/pricing_history/` 19개 파일 집계 |

## 3. 적용 스타일과 근거

**jsonhouse DNA.** CAT1(AI Models & Intelligence)이라 STYLE_GUIDE ④에 따라 합성 스타일이에요. 5단계: ① 훅+TL;DR → ② 사건 표·방식 표·요금 표 → ③ "Why the Methods Differ" 6문단(이면 분석) → ④ 스냅샷 데이터와 기존 2편 연결 → ⑤ 12-11 전 실무 대응 5단계 + FAQ.

## 4. 이면 분석 핵심

모델 ID를 "모델 하나"로 약속하는 공급사(Anthropic·OpenAI·xAI)는 모델을 바꿔치기할 수 없으니 오류로 끝낼 수밖에 없고, ID를 "경로"로 보는 공급사(Google·DeepSeek)는 코드를 안 깨뜨려 고객 이탈 기회를 없애는 대신 모델 변화와 요금 결정을 고객에게 넘겨요. 예고 기간은 고객층과 방식에 따라 달라요: 재라우팅은 아무것도 안 깨지니 29일·14일 예고로도 성립해요. 이 해석은 공급사가 밝힌 이유가 아니라 우리 추론이고, 본문에도 그렇게 적었어요.

## 5. 의심스러운 사실 관계

- **Google 가격 페이지의 2.5 Pro·2.5 Flash 항목 부재**: fetch 도구가 페이지 뒷부분을 요약으로만 줬어요. 표에는 쓰지 않았고 Limitations에만 적었어요. 2.5 Pro 요금은 11-30 스냅샷 값이에요.
- **09-18 Gemini changelog(2.5 접근 제한, 용량 사유)**: 서브에이전트 보고의 verbatim 구간에 있었다고 했지만 제가 원문을 직접 보지는 않았어요. 발행 전에 한 번 확인해 주세요.
- **OpenAI 종료 후 오류 코드**: 페이지에 없어요. 본문은 "no longer accepts requests"만 썼어요.
- **grok-build-0.1 예고 날짜**: 찾지 못해 "Not determined"로 적었어요.
- **후보 파일과 다른 점**: 후보 파일은 "Opus 4.5는 새 종료 공지 없음"이라 했지만, 12-03 현재 Anthropic 페이지에 Opus 4.5가 11-23 deprecated, 2027-01-22 retire로 나와요. 본문에는 쓰지 않았어요(이번 주 사건이 아님). Haiku 4.5는 "not sooner than 2026-10-15"를 지났는데 여전히 Active예요. 이것도 본문에서 뺐어요.
- **OpenAI 12-11 목록**: 후보 파일의 "gpt-5 계열"에 gpt-5-chat·codex는 포함되지 않아요(07-23에 이미 종료). 본문은 6개 모델만 썼어요.
- **"Gemini 3.5 Flash-Lite는 새 세대의 작은 등급"**: 이름에서 읽은 서술이에요. 거슬리면 지워도 논지에 영향 없어요.

## 6. 내부 링크 검증

| 링크 | 존재 |
|---|---|
| `/posts/llm-price-changes-2026/` | 있음 (`_posts/2026-11-23-…`) |
| `/posts/frontier-llm-price-cuts-2026/` | 있음 (`_posts/2026-11-29-…`) |
| `/posts/llm-api-pricing-2026/` | 있음 (`_posts/2026-07-17-…`) |
| agents.jsonhouse.com | 외부(자체) 링크. skill.md에서 `/alerts`가 주간 스냅샷 기반, 최대 7일 지연임을 확인. 후보 파일의 "D-14·D-7 종료 예고 경보"는 skill.md에서 확인하지 못해 본문에 쓰지 않았어요 |

## 7. 커버 이미지 프롬프트 전문

CLUSTER_LLM 소재 풀(광학과 굴절)에서 골랐어요. 최근 LLM 커버(프리즘, 쐐기, 구, 소리굽쇠, 문진, 흑요석 등)와 겹치지 않게 **커팅 유리 디캔터 마개 하나**로 했어요. 광섬유 다발 단면은 셀 수 있는 반복 요소라 뺐어요.

- 가로세로비: 16:9
- 저장 경로: `assets/img/posts/llm-model-retirements-2026-cover-raw.png`
- 이미지 생성 모델로 만들 것. 코드로 그리지 말 것

```
PURPOSE: Editorial cover art for a technical blog post. Decorative only.
It must not depict data, and it does not need to relate to the article topic.

SUBJECT: A single heavy cut-glass decanter stopper, about the size of a fist,
lying on its side. Clear optical glass with a few broad polished facets on
its head and a smooth tapered stem, free of any markings, engravings or text.

SCENE: The stopper rests on a slab of rough dark slate. Light passing through
the faceted head throws a soft, irregular caustic glow onto the slate beside
it; the tip of the stem catches a thin warm edge of light.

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

alt 초안(장면 서술): "A heavy cut-glass decanter stopper lying on its side on dark slate, cyan light raking its facets and amber at one edge"

## 8. 검증 결과

2026-12-03 실행 결과:

| 검사 | 결과 |
|---|---|
| `post-validation.sh` (A·B 섹션) | 통과. ERROR 0, WARN 0 |
| `geo_validation.py` (D1~D6) | 통과. 본문 1차 출처 링크 9개, primary_sources 9개, key_facts 9개, attribution 완비, license 없음 |
| `image_validation.py` (C) | 통과. 커버 1200×630, 76KB |
| `taxonomy_validation.py` | 이 글 문제 없음 (deprecated 클러스터 기존 글 5개 WARN은 원래 있던 것) |
| `link_graph.py --report` | ERROR 0 (기존 WARN 5개) |

- 처음 돌렸을 때 WARN 2개: 내부 링크를 절대 URL로 써서 0개로 셌고(A9), 번호 목록이 한 문단으로 묶였어요(B8). 링크를 `/posts/…` 상대 경로로 바꾸고 목록 항목 사이에 빈 줄을 넣어 해결했어요
- 제목 57자, description 159자

**품질 자가 점수**: technical_accuracy 8.5 × 0.30 + structural_quality 8.5 × 0.25 + practical_value 8.5 × 0.25 + data_completeness 8.0 × 0.20 = **8.4**

## 9. 다음 단계

- 초안을 검토해 주세요. 승인 전에는 커밋·발행하지 않았어요
- 12-11 OpenAI 종료가 이 글의 실무 마감일이라, 승인되면 12-11 전에 발행하는 게 좋아요
