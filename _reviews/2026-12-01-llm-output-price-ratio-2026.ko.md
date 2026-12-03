# 리뷰 리포트 — llm-output-price-ratio-2026

- 초안: `_drafts/2026-12-01-llm-output-price-ratio-2026.md`
- 데이터: `_data/2026-12-01-llm-output-price-ratio-2026.json`
- 이미지 팩: `_reviews/2026-12-01-llm-output-price-ratio-2026.images.md`
- 슬롯: 화요일 데이터형 (Format D), CLUSTER_LLM, 카테고리 ai-data-statistics
- 작성: 2026-11-30 무인 예약 실행 (`jsonhouse-tuesday-data-draft`). 기획 승인과 초안 검토를 한 번에 받아요

## 0. 기획안

- **주제**: LLM API의 출력/입력 단가 비율(output-to-input ratio). 추적 모델 중 출력이 입력의 정확히 5배인 비율이 7-16 12/38(32%)에서 11-30 32/59(54%)로 올랐어요. 8-17 이후 처음 기록된 Anthropic·OpenAI·Google 모델 20개는 입력가 $0.10~$10.00인데 전부 5배예요
- **1차 출처 경로**: ① 시계열 축적이 주력이에요(19개 주간 스냅샷, `_data/pricing_history/`). 공급사 페이지는 현재가만 보여서 "7월에 OpenAI가 전부 6배였다", "언제 들어온 모델이 몇 배였다"는 우리 기록에만 있어요. ④ 정규화(6개사 비율을 같은 기준으로 계산, 교차점 계산)가 보조예요
- **판별 테스트 논리**: 현재 비율 하나하나는 공급사 페이지에서 직접 계산할 수 있어요. 그래서 그 부분만으로는 통과하지 못해요. 통과하는 것은 **추세**(5배 비중 32%→54%, 도입 시점별 비율, 같은 ID에서 비율이 바뀐 4건)예요. 이건 덮어써지는 원본에서 복구할 수 없어서 AI가 우리를 건너뛸 수 없어요
- **갱신 약속**: 매주 월요일 가격 스냅샷 뒤에 비율 표를 다시 계산하고, 5배 비중이나 공급사별 비율이 바뀌면 글을 갱신해요. 스냅샷 파이프라인(`pricing-snapshot` 스킬)이 이미 돌고 있어서 추가 수집 비용이 없어요. 계산 스크립트는 이번엔 스크래치패드에 있고 레포에는 넣지 않았어요(아래 5절)
- **경쟁 우위 축**: pricepertoken류 가격 비교 사이트는 현재 입·출력가를 보여주지만 비율의 **시계열**과 "비율 그룹 사이에서만 순위가 뒤집힌다"는 교차점 분석은 없어요. 축은 신선도(주간)와 시간(7월부터 축적)이에요
- **백로그 검토**: `_plans/topic-backlog.md`의 화요일 후보 "같은 글, 다른 토큰 수(토크나이저 실측)"는 측정 승인 칸이 **보류**(2026-11-29 기웅 결정, API 키 측정 안 함)라 측정 전이라 건너뛰었어요
- **다른 후보를 고르지 않은 이유**: 모델 종료·재라우팅은 12-04 금요일 1순위(승인됨)이고 `best-llm-2026` 수명 표와 겹쳐요. 도입가·데이터 상주는 금요일 백로그예요. 캐시 단가는 `llm-cache-pricing-2026`과 겹쳐요

## 1. 핵심 주장 요약 (3줄)

1. 출력 단가 = 입력 단가 × 5가 업계 표준이 되고 있어요: 추적 모델의 54%(32/59), 7월엔 32%(12/38)
2. 이 변화는 재가격이 아니라 새 모델 ID로 왔어요. 8-17 이후 3대 랩 신모델 20/20이 5배이고, 6배·8배는 7월부터 있던 옛 모델에만 남았어요
3. 같은 비율끼리는 입력가만 비교하면 순위가 정해지고, 5배와 2~4배(xAI·DeepSeek·Mistral) 사이에서는 출력 비중에 따라 순위가 뒤집혀요(예: Gemini 4 Hydrogen vs Grok 4.7은 출력 25%에서 교차)

## 2. 인용된 수치와 출처

| 수치 | 출처 | 확인일 |
|---|---|---|
| 5배 비중 12/38 → 32/59, 중간 시점 표 6행 | jsonhouse 주간 스냅샷 19개, 스크립트 집계 후 Fraction으로 재검증 | 2026-11-30 |
| 7-16 이후 처음 기록 32개 중 5배 23개, 3대 랩 25개 중 23개(예외 2개는 7-28 기록) | 같음 | 2026-11-30 |
| 8-17 이후 3대 랩 신규 20/20 5배, 입력가 $0.10~$10.00 | 같음 | 2026-11-30 |
| 공급사별 비율 분포 (7-16 vs 11-30) | 같음 (각사 가격 페이지 값으로 계산) | 2026-11-30 |
| 비율이 바뀐 4건: GPT-5.6-sol 6→5배(8-24), DeepSeek V4 Flash·Pro 2→3배(8-17), Mistral Large 4 3.07→3배 | 같음 | 2026-11-30 |
| 최빈 가격점 $2/$10 7개, $10/$50·$5/$25 각 5개 | 같음 | 2026-11-30 |
| 교차점 5쌍 (25%, 9.1%, 교차 없음 3쌍) | 11-30 정가로 jsonhouse 계산, Fraction 재검증 | 2026-11-30 |
| Google 12-01 Argon·Carbon $4/$20, 2027-01-01 3.8·3.6 Flash $1.50/$7.50, 2.5 Pro·Flash 12-01 재라우팅 | 11-30 스냅샷 노트 (Google 가격 페이지·changelog) | 2026-11-30 |
| GPT-5.6-sol 장문 등급 $8/$30, Grok 200K 이상 등급 | 11-30 스냅샷 모델 노트 | 2026-11-30 |
| Claude 4.7 이후 토크나이저 약 30% 토큰 증가 | Anthropic 가격 페이지 (11-30 스냅샷 노트) | 2026-11-30 |
| 프롬프트 단계는 연산 집약, 생성 단계는 메모리 집약 | Splitwise, arXiv 2311.18677 초록 (Patel 외, 2023-11-30 제출) | 2026-11-30 |

## 3. 적용된 스타일과 근거

jsonhouse DNA. 카테고리가 ai-data-statistics(CAT5)라 CAT1~6 기본값이에요. 5단계: 훅+TL;DR → 팩트·데이터(시계열 표, 공급사 표) → 이면 분석(비용 설명과 관행 설명) → 큰 그림(가격은 새 ID로 움직인다, $8/$40 일치) → 실용 결론(출력 비중 측정, 교차점 함수)+FAQ.

## 4. 이면 분석 핵심

출력이 비싼 데는 물리적 이유(토큰을 하나씩 생성하며 메모리를 다시 읽음)가 있지만, 그건 "더 비싸다"를 설명할 뿐 "정확히 5배"를 설명하지 못해요. 가격대가 100배 벌어지는 동안 비율은 오히려 좁혀졌으니 원가가 아니라 **가격 관행**으로 읽는 게 맞다고 봤어요. 비율이 같으면 두 숫자 비교가 한 숫자 비교가 되고 같은 가격점($2/$10 7개)에 나란히 설 수 있어요. 예정된 인상도 두 열을 같이 올려 비율을 지켜요. 이건 데이터에서 끌어낸 추론이고, 본문에도 공급사가 밝힌 이유가 아니라고 적었어요.

## 5. 의심스러운 사실 관계 / 확인 필요

- **"관행" 해석은 추론이에요.** 공급사는 비율을 고른 이유를 공개하지 않았어요. 본문과 Limitations에 추론이라고 적었어요
- **7-28 진입 7개**는 추적 범위를 채우던 시점이라 출시 증거가 아니에요. 그래서 "20/20"은 8-17부터 셌어요. 주장의 시작점이 이 선택에 달려 있으니 판단해 주세요
- **스냅샷은 2차 기록이에요.** 이번 실행은 공급사 페이지를 다시 읽지 않고 오늘(11-30) 수집된 스냅샷 값을 썼어요(7일 이내 조건 충족). Google 12-01 변경은 스냅샷 노트에 적힌 예고라서 발행 시점(12-01)에 실제로 적용됐는지 확인하는 게 좋아요
- **Splitwise 인용 범위**: 초록이 확인해 주는 건 "연산 집약 / 메모리 집약" 구분과 생성 단계의 연산 저활용이에요. "가중치와 캐시를 다시 읽는다"는 일반적 설명이고 초록 문구는 아니에요
- **Mistral Large 4의 3.07배**는 10-14~10-26 기록값($0.68/$2.09, $1.36/$4.18)에서 나온 거예요. 반올림이라고 보면 "비율 변화 4건"이 사실상 3건이에요. 본문에 그대로 적었어요
- **계산 스크립트는 레포에 없어요** (스크래치패드). 매주 다시 계산하기로 약속했으니, 승인되면 `.claude/hooks/` 쪽 스크립트로 옮길지 정해 주세요. 백로그·스크립트 추가는 이번 실행 범위가 아니라서 만들지 않았어요

## 6. 내부 링크 목록과 검증 결과

| 링크 | `_posts/` 존재 |
|---|---|
| `/posts/llm-api-pricing-2026/` | 있음 (2026-07-17) |
| `/posts/llm-price-changes-2026/` | 있음 (2026-11-23) |
| `/posts/frontier-llm-price-cuts-2026/` | 있음 (2026-11-29) |
| `/posts/llm-cost-per-task-2026/` | 있음 (2026-09-05) |

## 7. 커버 이미지 프롬프트 전문

CLUSTER_LLM 소재 풀(광학과 굴절)에서 골랐어요. 최근 LLM 커버는 막대, 판유리, 수면, 렌즈, 프리즘, 블록, 돔, 쐐기, 구라서 겹치지 않게 **물방울 모양 통유리 문진 하나**로 했어요. 처음 생각한 회중시계는 다이얼(눈금)이 값으로 읽혀서 뺐어요.

- 가로세로비: 16:9
- 저장 경로: `assets/img/posts/llm-output-price-ratio-2026-cover-raw.png`
- 이미지 생성 모델로 만들 것. 코드로 그리지 말 것

```
PURPOSE: Editorial cover art for a technical blog post. Decorative only.
It must not depict data, and it does not need to relate to the article topic.

SUBJECT: A single solid teardrop-shaped paperweight of clear optical glass,
about the size of a fist, lying on its side, flawless and free of any
markings, engravings, bubbles or inclusions.

SCENE: The paperweight rests on a slab of rough dark slate. Light passes
through the thick end of the glass and lays a soft, curved caustic highlight
on the slate beside it; the narrow tip catches a thin warm edge of light.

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

alt 초안(장면 서술): "A teardrop-shaped solid glass paperweight lying on dark slate, cyan light raking one side and amber catching its tip"

## 8. 검증 결과

2026-11-30 실행 결과:

| 검사 | 결과 |
|---|---|
| `post-validation.sh` (A·B 섹션) | 통과. ERROR 0, WARN 1 (B6 FAQ/CODE MISMATCH) |
| `geo_validation.py` (D1~D6) | 통과. 출처 링크 8개, primary_sources 7개, key_facts 9개, attribution 완비, license 없음 |
| `image_validation.py` (C) | 통과. 커버 1200×630, 82KB, 37,974색 |
| `taxonomy_validation.py` | 이 글 문제 없음 (deprecated 클러스터 기존 글 5개 WARN은 원래 있던 것) |

- 처음 돌렸을 때 코드블록 ERROR 3개(B2·B3·B4)가 났어요. 펜스 앞뒤 빈 줄과 코드 안 `# 0.25` 주석이 원인이라, 하우스 관례대로 빈 줄을 없애고 주석을 뺐어요
- B6 WARN은 본문 어디든 "open/remains" 같은 단어가 있으면 걸리는 휴리스틱이에요. 코드 바로 뒤에 한계를 적은 `> Note:`가 이미 있어서 남겨 뒀어요
- 코드 스니펫은 실제로 실행해 0.25가 나오는 걸 확인했어요
- 제목 56자, description 154자

**품질 자가 점수**: technical_accuracy 8.5 × 0.30 + structural_quality 8.5 × 0.25 + practical_value 8.0 × 0.25 + data_completeness 8.5 × 0.20 = **8.4**

## 9. 다음 단계

- 기획(0절)과 초안을 함께 검토해 주세요. 승인 전에는 커밋·발행하지 않았어요
- 승인되면 `publish-post` 스킬로 발행해요. 발행 당일 Google 12-01 변경이 실제 적용됐는지 확인하는 게 좋아요
