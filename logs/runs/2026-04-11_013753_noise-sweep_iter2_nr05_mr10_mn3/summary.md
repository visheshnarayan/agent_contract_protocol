# Benchmark Run: 2026-04-11_013753_noise-sweep_iter2_nr05_mr10_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_013753_noise-sweep_iter2_nr05_mr10_mn3` |
| Date / Time | 2026-04-11 01:37:53 |
| Label | noise-sweep_iter2_nr05_mr10_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.5 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 10 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 10 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.00 | 0.00 | +0.00 | Tied |
| `user_profile_fetch` | 0.00 | 0.00 | +0.00 | Tied |
| `data_transform` | 0.00 | 0.00 | +0.00 | Tied |
| **Mean** | **0.00** | **0.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 10 | 0 | 10 | — | 0.00 |
| `product_order_json` | MCP | 10 | 0 | 10 | — | — |
| `user_profile_fetch` | ACP | 10 | 0 | 10 | — | 0.00 |
| `user_profile_fetch` | MCP | 10 | 0 | 10 | — | — |
| `data_transform` | ACP | 10 | 0 | 10 | — | 0.00 |
| `data_transform` | MCP | 10 | 0 | 10 | — | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `product_order_json` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `user_profile_fetch` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `user_profile_fetch` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `data_transform` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.2 |
| `data_transform` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 0 | 0 | nan× |
| `user_profile_fetch` | 0 | 0 | nan× |
| `data_transform` | 0 | 0 | nan× |
| **Mean** | **0** | **0** | **nan×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.2 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.2 |

## Failures

**product_order_json / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]
- trial 4: ABORTED [no noise]
- trial 5: ABORTED [no noise]
- trial 6: ABORTED [no noise]
- trial 7: ABORTED [no noise]
- trial 8: ABORTED [no noise]
- trial 9: ABORTED [no noise]
- trial 10: ABORTED [no noise]

**product_order_json / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiGro6hxTMasoqLk3b'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiHZxtEwX7EAD1oy25'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiJF8zkcATmHypwWZq'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiJsM2LU8BGdnQgxnG'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiKT58b1xoEUjX396S'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiLDxKiZg26qus4tjf'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiMZKqbAYdmP1ASvvq'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiNLCf5jETNEs3iW71'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiNyu1mMVEmtoCXwvt'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiPc6pd4vP33wTavMv'}

**user_profile_fetch / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]
- trial 4: ABORTED [no noise]
- trial 5: ABORTED [no noise]
- trial 6: ABORTED [no noise]
- trial 7: ABORTED [no noise]
- trial 8: ABORTED [no noise]
- trial 9: ABORTED [no noise]
- trial 10: ABORTED [no noise]

**user_profile_fetch / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiXVccRq5gA48oMxRN'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiYHVew1uoJDDuVrif'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiaK2v2uEbG8FfpDXJ'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiawVAFNiHtaAbWrjU'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSibZgzRC7kp6L4V2xE'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSicCt6AN35wgkFfiaj'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSicxn6nE8gNUqM3P8z'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSidm9W6a6JzSB3Sbna'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiebkWUvVk1fJjnDHB'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSifQNMwvPaP6YfCd1m'}

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]
- trial 4: ABORTED [no noise]
- trial 5: ABORTED [no noise]
- trial 6: ABORTED [no noise]
- trial 7: ABORTED [no noise]
- trial 8: ABORTED [no noise]
- trial 9: ABORTED [no noise]
- trial 10: ABORTED [no noise]

**data_transform / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSipxbVbehC6iUnd1Tj'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiqttvhRgnwLc5qkzB'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSirwQHAFpcU4fjEYnR'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSit2PmSndfGPiKQrKD'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiuYREAPtMypf6M68C'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSivx1FKtxj3ayqXCnQ'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiwhQPQ1QNsGd2SJhu'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSixajHfksbtvgLq5kv'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSiyaWaQVxwKKjd3YXY'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSizeFn8PPSRxtv3YKw'}

