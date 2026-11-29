# 리뷰 리포트 — frontier-llm-price-cuts-2026

- 초안: `_posts/2026-11-29-frontier-llm-price-cuts-2026.md`
- 데이터: `_data/2026-11-29-frontier-llm-price-cuts-2026.json`
- 포맷 / 카테고리 / 클러스터: A / CAT1 (ai-models-intelligence) / CLUSTER_LLM
- 데이터 기준일: 2026-11-26 (공급사 페이지 재확인일). 스냅샷은 2026-11-23까지 사용
- 슬롯: 금요일 분석형 (무인 예약 실행으로 작성)

## 1. 핵심 주장 요약 (3줄)

1. Anthropic(Fable 5.2, 11-09)과 OpenAI(GPT-6.2 Astra, 11-17 주)가 8일 간격으로 플래그십 정가를 똑같이 $8/$40로 내렸어요. 둘 다 $10/$50에서 20% 인하예요.
2. 9월 7일 스냅샷에서도 두 회사의 직전 플래그십(Fable 5.1, GPT-6 Astra)이 똑같이 $10/$50으로 처음 등장했어요. 우리는 이것을 "가격 맞추기"로 해석했고, 본문에서 해석이라고 밝혔어요.
3. 정가가 같아지자 경쟁은 캐시 읽기 가격(Anthropic $0.20 vs OpenAI $0.40)과 작업당 토큰 수로 옮겨 갔어요. 반대로 Google은 12-01부터 Gemini 4 Carbon·Argon을 $4/$20로 2배 올리지만 그래도 두 회사의 절반이에요.

## 2. 인용된 수치/벤치마크 출처 목록

| 수치 | 출처 | 확인일 |
|---|---|---|
| Fable 5.2 $8/$40, 캐시 $0.20, Fable 5.1 $10/$50 | Anthropic Fable 제품 페이지 | 2026-11-26 |
| Fable 5.2 발표일 11-09, 출력 최대 30% 빠름 | Anthropic Fable·Mythos 5.2 발표 | 2026-11-26 |
| GPT-6.2 Astra $8/$40/$0.40, 입출력 20%·캐시 60% 인하 | OpenAI 발표 | 2026-11-26 |
| GDPval v2 +6.2점, 출력 토큰 22% 감소 | OpenAI 발표 (자체 벤치마크, 공급사 주장) | 2026-11-26 |
| Carbon·Argon $2/$10 → 12-01부터 $4/$20 | Google Gemini API 가격 페이지 | 2026-11-26 |
| Neon $3/$15, Carbon 대비 작업당 32% 저렴 | Google Neon 발표 (공급사 주장) | 2026-11-26 |
| Fable 5.1·GPT-6 Astra 첫 등장 9-07 $10/$50, 11-23에도 그대로 | jsonhouse 주간 스냅샷 | 2026-09-07, 2026-11-23 |
| GPT-6.2 Astra 11-17 스냅샷엔 없고 11-23엔 있음 | jsonhouse 주간 스냅샷 | 2026-11-23 |
| Anthropic 신형 토크나이저 약 30% 토큰 증가 | Anthropic 가격 페이지 (11-23 스냅샷 노트) | 2026-11-23 |
| 턴당 비용 표 (100K 캐시 + 5K 입력 + 2K 출력) | jsonhouse 계산 (가정 워크로드) | 2026-11-26 |

가격 데이터는 모두 7일 이내예요(가장 오래된 것이 11-23 스냅샷, 금요일 기준 4일).

## 3. 적용된 스타일 + 적용 근거

- **스타일:** jsonhouse DNA
- **근거:** 주제가 모델 가격 비교라서 CAT1(AI Models & Intelligence)에 해당하고, 스타일 가이드 ④의 "CAT1~2 → 합성 스타일"을 따랐어요. 산업 분석(CAT7 Deep Dive) 쪽으로 보면 박종훈 구조도 가능했지만, 독자가 개발자이고 결론이 "어느 모델로 옮길까"라는 실용 판단이라 CAT1로 분류했어요.
- **5단계:** 훅+TL;DR → 가격표(팩트+데이터) → "Why Did Two Labs Land on the Same Price?" 이면 분석 3개 + 캐시 계산표 + Google 반대 행보 → 큰 그림(가격 전쟁 대차대조표·작업당 비용 글 연결) → 실용 결론 3개 + FAQ
- **1차 출처 요소 (Format A):** Methodology·Limitations, 기준일, Raw data 링크, 표 헤더 출처 표기, Changelog를 넣었어요. 갱신 약속은 지킬 수 없는 약속을 피하려고 "정기 갱신 없음, 최신가는 주간 가격표 참조"로 적었어요.

## 4. 이면 분석 핵심

최상위 모델 시장은 사실상 두 회사가 서로를 기준으로 가격을 매기는 구조라서, 한쪽이 가격을 정하면 다른 쪽은 그대로 맞추는 것이 가격 전쟁을 피하는 가장 싼 선택이라는 것이 우리의 해석이에요. 인하는 새 모델 ID에만 적용되어 기존 고객 매출은 옛 가격으로 지켜지고, 실제 경쟁은 캐시 단가와 작업당 토큰 수처럼 정가 밑의 변수로 옮겨 갔어요. Google은 도입가를 끝내 마진을 회복하면서도 두 회사의 절반 가격을 유지하는 다른 게임을 하고 있어요.

## 5. 의심스러운 사실 관계 항목

- **GPT-6.2 출시일:** OpenAI 발표 페이지에 날짜가 없어요. 언론 보도는 11-17이라고 하고, 우리 스냅샷은 11-17엔 없고 11-23엔 있어요. 본문은 "week of November 17"로 적었어요.
- **"가격 맞추기" 해석은 추론이에요.** 두 회사 모두 이유를 밝히지 않았어요. 본문 소제목에 "Our reading"을 붙여 구분했어요.
- **공급사 주장 수치(22%, 30%, 32%, 50~80%)는 우리가 재현하지 않았어요.** 언론에서는 Artificial Analysis Coding Agent Index에서 GPT-6.2 Astra 점수가 GPT-6 Astra와 같다는 보도도 있었어요(2차 출처라 본문에는 쓰지 않음).
- **Gemini 4 Carbon 출시일:** 우리 스냅샷 첫 등장은 11-17, 11-23 스냅샷 노트에는 deprecations 페이지 기준 11-10 출시로 적혀 있어요. 본문은 둘 다 밝혔어요.
- **Carbon을 Google 최상위 티어로 본 것:** Neon 발표문이 Carbon을 "가장 어려운 장기 작업용"으로 설명한 것에 근거해요. Google이 "플래그십"이라는 단어를 쓰지는 않았어요.
- **캐시 쓰기 비용 제외:** 턴당 비용 표는 캐시 쓰기를 뺐어요. 실제 비용은 쓰기 빈도에 따라 달라져요.

## 6. 내부 링크 목록 + 검증 결과

| 링크 | `_posts/` 존재 |
|---|---|
| `/posts/llm-price-changes-2026/` | 있음 (2026-11-23) |
| `/posts/llm-price-war-balance-sheet-2026/` | 있음 (2026-08-21) |
| `/posts/llm-cost-per-task-2026/` | 있음 (2026-09-05) |
| `/posts/llm-api-pricing-2026/` | 있음 (2026-07-17) |

외부 1차 출처 링크 4개를 본문 해당 주장 옆에 넣었어요(Anthropic Fable 페이지, OpenAI 발표, Google 가격 페이지, Google Neon 발표).

## 7. 커버 이미지 프롬프트 전문

기존 LLM 커버(막대, 판유리, 수면, 렌즈, 프리즘, 블록, 돔, 쐐기, 유리 구)와 겹치지 않게 **강철 소리굽쇠 하나**를 골랐어요. 두 갈래가 같은 진동수로 울린다는 것이 "같은 가격"과 은근히 통하지만, 눈금·숫자가 없어서 값으로 읽히지 않아요.

- 가로세로비: 16:9
- 저장 경로: `assets/img/posts/frontier-llm-price-cuts-2026-cover-raw.png`
- 이미지 생성 모델로 만들 것. 코드로 그리면 안 돼요.

```
PURPOSE: Editorial cover art for a technical blog post. Decorative only.
It must not depict data, and it does not need to relate to the article topic.

SUBJECT: A single polished steel tuning fork, standing upright on its stem,
plain and unmarked, with no engravings, stamps or numbers anywhere on it.

SCENE: The fork stands on a slab of dark matte slate. Fine mist hangs in the
air behind it, catching the light. Nothing else is on the surface.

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
thumbnails, borders, frames, vignette, sound-wave graphics, multiple forks.

ASPECT RATIO: 2048x1152

MUST KEEP: Exactly one subject. Consistent light direction across the whole
frame. Large areas of unbroken dark background. Nothing that could be read as
a measurement.
```

## 8. 검증 결과

- 제목 56자, description 159자, 본문 약 2,070단어(표 제외), 최장 문단 120단어 미만(TL;DR 목록 제외)
- post-validation 훅: ERROR 0, WARN 0 (커버 파일 존재, Section C·D 포함)
- geo_validation: `[ok] draft 2026-11-27-frontier-llm-price-cuts-2026`
- taxonomy_validation: 이 초안 관련 항목 없음 (출력된 WARN 5건은 기존 deprecated 클러스터 글)
- 깨진 내부 링크 없음
- 품질 자가 점수 **8.0** (정확성 8.0 / 구조 8.5 / 실용 8.0 / 데이터 7.5). 해석 부분은 추론이라 정확성을 8.0으로, 1차 시계열이 보조 역할이라 데이터를 7.5로 잡았어요.
- 참고: Windows에서 훅의 `python3`가 Store 스텁이라 빈 출력이 나올 수 있어요. 이번에는 `bash -x`로 각 검사가 실제로 돌았는지 확인했어요.

## 9. 다음 단계

1. 기웅 검토 후 승인 또는 수정 지시
2. 12-01 Google 가격 변경이 예정대로 적용됐는지 발행 직전 확인 (발행이 12-01 이후면 본문 시제 조정 필요)
3. `publish-post` 스킬로 발행
