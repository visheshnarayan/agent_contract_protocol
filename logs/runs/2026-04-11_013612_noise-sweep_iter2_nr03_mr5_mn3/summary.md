# Benchmark Run: 2026-04-11_013612_noise-sweep_iter2_nr03_mr5_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_013612_noise-sweep_iter2_nr03_mr5_mn3` |
| Date / Time | 2026-04-11 01:36:12 |
| Label | noise-sweep_iter2_nr03_mr5_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.3 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 5 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 5 |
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
| 2 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.5 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.3 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.2 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.6 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.6 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.2 |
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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSatuW3F98gXwqKUUfB'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSauXD287s8Ehz3dziP'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSav8B6msN3zF2XxmVw'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSaw6TjDVuoBHwK9cjD'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSax4FosajU9gn6i678'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSaxdjfhKHmjryxidCV'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSayZo2X4bM29ytgxcu'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSazTNZYVKiWRsafrir'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSb1dp18oqVceSzJUgw'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSb2aNHq3TboWbkjaqf'}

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbC2e2pbaixPfei2FX'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbCdMrBVxMfjxksCme'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbDFK9ARMyjLxxkFTt'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbDsWngsDwvBPT1Yhw'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbEavuLDxeBFcr6tFh'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbFJ6HV6t27DQkGDMc'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbFt4gwpiEfpZy5JU9'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbGcDkDNBKF75KeS9H'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbHATKMnHLBDpRMjL8'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbJCiUyUbEXESnmyXt'}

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
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbWTAHycEYXyCr9fU2'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbXAKvfaaF2unkiHHK'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbXiZWvRsqycjPhbB7'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbYJnSZW5k8XwgBLaw'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbYukNQJbTYNCKNh4j'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbZSkUicgccBynKHRf'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSba5hEwyzegCRMtp24'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbafRFcEqtMsW9EMt3'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbbJcrVNLVokiyXUFE'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CZwSbcDS4xXaraHdXxUrL'}

