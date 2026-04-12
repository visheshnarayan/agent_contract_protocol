# Benchmark Run: 2026-04-11_013434_noise-sweep_iter2_nr01_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_013434_noise-sweep_iter2_nr01_mr3_mn3` |
| Date / Time | 2026-04-11 01:34:34 |
| Label | noise-sweep_iter2_nr01_mr3_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.1 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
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
| `user_profile_fetch` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.2 |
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
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.4 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.2 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.2 |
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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTgqXF1AzGWMFPRjJo'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSThWTVi1xKVCTzhURm'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTikcoBZ4NRVRZCkoF'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTk4zLeFBZscDgN6ce'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTkn9z1Ve76TfzLW8N'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTmZ3772kz1yg7U2ZU'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTn9FnaMC73trLHvdc'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTniyonXqnvLEzKkTC'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSToHiijQ1V67GPNpss'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTpTujfpQtZbqEaLfY'}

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTyfYkYUw5bLiGSDgg'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTzJkUMEspLQvJ2ank'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSU11v1orGq3drEYE6S'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSU1k4fLRGZunryHste'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSU2NGtqVJBpqEk7ECz'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSU31Tt8Qhnu5dKnUmM'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSU3dv97mmTL6yfprKJ'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSU4FszGHmtPJba85dE'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSU4votBXr96rUuuYfw'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSU5XXC2TrW386XTYzU'}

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUEcib2XCqRZk5NXNj'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUFJ9aQACo9DQuFvJw'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUG1JtTNBCzbh9MTaT'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUGoSPyGx3qqor1Y9T'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUHQ9YUth8NNACmm2B'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUJ2cBnfUQ9zh8hy82'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUJg3tAeQzBBJrGFYH'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUKNDpXF7Jv2oT7uP5'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSUL68AYoXaxatCMGJL'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSULonTci61VpLsfBi9'}

