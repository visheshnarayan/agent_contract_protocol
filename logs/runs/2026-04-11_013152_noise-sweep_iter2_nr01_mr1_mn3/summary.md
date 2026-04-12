# Benchmark Run: 2026-04-11_013152_noise-sweep_iter2_nr01_mr1_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_013152_noise-sweep_iter2_nr01_mr1_mn3` |
| Date / Time | 2026-04-11 01:31:52 |
| Label | noise-sweep_iter2_nr01_mr1_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.1 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 1 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 1 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.90 | 0.10 | +0.80 | **ACP** |
| `user_profile_fetch` | 0.00 | 0.00 | +0.00 | Tied |
| `data_transform` | 0.00 | 0.00 | +0.00 | Tied |
| **Mean** | **0.30** | **0.03** | **+0.27** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 10 | 3 | 7 | 0.67 | 1.00 |
| `product_order_json` | MCP | 10 | 0 | 10 | — | 1.00 |
| `user_profile_fetch` | ACP | 10 | 0 | 10 | — | 0.00 |
| `user_profile_fetch` | MCP | 10 | 0 | 10 | — | — |
| `data_transform` | ACP | 10 | 0 | 10 | — | 0.00 |
| `data_transform` | MCP | 10 | 0 | 10 | — | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.90 | 11.8 | 0.8 | 0.8 | 1777 | 15.0 |
| `product_order_json` | MCP | 0.10 | 2.0 | 0.0 | — | 341 | 3.1 |
| `user_profile_fetch` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `user_profile_fetch` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `data_transform` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `data_transform` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1777 | 341 | 0.2× |
| `user_profile_fetch` | 0 | 0 | nan× |
| `data_transform` | 0 | 0 | nan× |
| **Mean** | **592** | **114** | **0.2×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 2326 | 17.8 |
| 2 | FAIL | ×1 | 13 | 2 | 2028 | 12.5 |
| 3 | PASS | — | 9 | 0 | 893 | 11.0 |
| 4 | PASS | — | 13 | 1 | 2196 | 16.8 |
| 5 | PASS | — | 9 | 0 | 887 | 9.9 |
| 6 | PASS | — | 13 | 1 | 2190 | 18.1 |
| 7 | PASS | — | 13 | 1 | 2169 | 18.3 |
| 8 | PASS | ×1 | 13 | 1 | 1992 | 15.3 |
| 9 | PASS | — | 9 | 0 | 884 | 10.5 |
| 10 | PASS | — | 13 | 1 | 2202 | 19.3 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 3.1 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.2 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

## Failures

**product_order_json / ACP**
- trial 2: ABORTED [noise×1]

**product_order_json / MCP**
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSSu2DtuDhadEwDDfjC'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSSvNpxa9YDRybJhe1F'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSSvznesY6JjoJo27Yj'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSSwaWY3oSwPRppvR2X'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSSxAjaLDZ2qgfFYuB1'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSSxvsLBmzT7mPshg4C'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSSyf2X9GHbunVPmxUb'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSSzKDTdAM777pmQtqd'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwST1D3SHKKYDGJjQwRD'}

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwST9GE9DUY3Y7KAmgu1'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwST9vR4VxYT5wrZ5afm'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTAdqAkL6fkjbGganY'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTBDoFH8sSmbykBbr6'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTCSir8AvCjXykbVP6'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTENJnVLGtYDZTBsVN'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTEy2gP12mo5pkLwDP'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTFggaZeryaU6oDAuy'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTGQM4oDhxC9KrwGqc'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTH7kxLwHAqa74gJNk'}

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTQQoc6Y1TVUZc62W8'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTR7xyzfBiRQKTYgPT'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTRqNi4MJCzVcTnWN1'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTSTaqiWNxPMYEodck'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTT3oPQ67JNXTpMUG4'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTTdmygE1wqkyR7L2x'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTU9HJDVhi4kD7zLq9'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTUmEjvsei6q2LAFZD'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTVY8M1kB8KLRrQrSH'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSTWJGP9Z5BUoKvzfNB'}

