# Benchmark Run: 2026-04-11_013508_noise-sweep_iter2_nr02_mr1_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_013508_noise-sweep_iter2_nr02_mr1_mn3` |
| Date / Time | 2026-04-11 01:35:08 |
| Label | noise-sweep_iter2_nr02_mr1_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.2 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 1 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 1 |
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
| `product_order_json` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.2 |
| `product_order_json` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `user_profile_fetch` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `user_profile_fetch` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `data_transform` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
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
| 1 | FAIL | — | 1 | 0 | 0 | 0.3 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSW8TwXuD4JA8LDLVSq'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSW97NyZ9KZMMxQqEWF'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSW9k5x1FNZQoFxZG3k'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWAUjViBwNZ3o8pZvA'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWBBtvjz1FGc6DRDTS'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWBmsWdFgGnwf8Em3E'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWCQKceA86XK8UoZYp'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWD7jgJo4K3UUYj6W7'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWDpuAX8wfJ6VzZaFK'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWERcdtApXNtByq5Lf'}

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWP4GwAJca9pWErM7t'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWPekPadcurtB3gXNJ'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWQGxGpPh86YqZXAB4'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWQueXk5jEbSzgCpLq'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWRnVFVzd6GMBFiRCA'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWSTfR43hXSgXYrFvt'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWTPEHpWfZ5h3vLjjM'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWUaAbYPCoeRSarNXC'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWVEbuFiqdYZqVKRGu'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWVx1rQMDesMtiaWWX'}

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWhtrKeXuC1Wqk2F7t'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWiy6Q3ZgMUZVVQRG6'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWjbYp8sfits3TgdLM'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWkCmGpQjVx4ciUhvE'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWmZNCp7ApuqrtEsP2'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWnvUcz53wspCngdMK'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWojqMeQ8QTuWxVFPg'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWpSWBrrMTMmL2H93n'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWq2yLmVssmbYkrXT9'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSWqbxDXUkDs9FefSRP'}

