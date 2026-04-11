# Benchmark Run: 2026-04-10_221025_retries-sweep_iter1_nr00_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_221025_retries-sweep_iter1_nr00_mr3_mn3` |
| Date / Time | 2026-04-10 22:10:25 |
| Label | retries-sweep_iter1_nr00_mr3_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.0 |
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
| `product_order_json` | ACP | 3 | 0 | 3 | — | 0.00 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | — |
| `user_profile_fetch` | ACP | 3 | 0 | 3 | — | 0.00 |
| `user_profile_fetch` | MCP | 3 | 0 | 3 | — | — |
| `data_transform` | ACP | 3 | 0 | 3 | — | 0.00 |
| `data_transform` | MCP | 3 | 0 | 3 | — | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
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
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |

## Failures

**product_order_json / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

**product_order_json / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAtbojbxxxprjHe7jme'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAtcpWanMJNvjV8RWb1'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAtdPVSHKjkctubjGKE'}

**user_profile_fetch / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

**user_profile_fetch / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAtg9w4AWcNnULx8B2T'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAtggvmVRZJhLDszjCo'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAthCw5FwNqkBtj7dC7'}

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

**data_transform / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAtjZZxDXuWZViNyJh8'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAtkDWTpgPCKFz9s7NX'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwAtmHzrGiCdatBz2TWN'}

