# LogicStack Developer Toolkit

A free collection of practical developer examples, browser-based tools, and business automation resources maintained by [LogicStack Software](https://www.logicstacksoftware.com/).

## Resources

| Resource | What it does |
| --- | --- |
| [API idempotency example](examples/api-idempotency/api_idempotency_example.py) | Demonstrates scoped request keys, payload conflicts, and replay behavior. |
| [API contract tests](examples/api-idempotency/test_api_idempotency_example.py) | Five standard-library unit tests for the illustrative API store. |
| [Website scope calculator](tools/website-scope-calculator.html) | Estimates a project's effort range from editable assumptions. |
| [Mobile landing page readiness checklist](tools/mobile-landing-page-readiness.html) | A manual 12-item acceptance checklist with downloadable results. |
| [Lead dashboard template](templates/lead-dashboard-template.tsv) | A blank, tab-separated template for tracking opportunities and their evidence. |
| [AI chatbot evaluation worksheet](guides/chatbot-evaluation-worksheet.md) | Ten test scenarios for grounding, handoff, privacy, and operational failures. |

## Quick start

### Python example

Requires Python 3; no external dependencies.

```sh
cd examples/api-idempotency
python -m unittest -v
```

The five tests cover replay, identical-key payload conflicts, isolation of keys between tenants, invalid inputs, and immutability of returned results. The example assumes that a trusted application layer has already authenticated and authorized the tenant. It is **an in-memory, single-process educational example**, not production code. A production implementation needs atomic persistence, concurrency control, authorization, expiry, retention, error handling and an explicit replay contract.

### Browser tools

Download the HTML files and open them in a modern browser. They run locally and do not send entered information to a server. The scope calculator is an illustrative effort estimator, not a quotation. The mobile checklist is a manual acceptance review, not an automated auditor, accessibility certification or ranking guarantee.

### Templates and guides

The lead template deliberately contains no sample customer information. Use synthetic data in tests and follow your organization's data handling procedures. The chatbot worksheet is an evaluation instrument, not an audited benchmark.

## Contributions

Useful bug reports, accessibility improvements and reproducible test cases are welcome. Please avoid posting secrets, customer data or unrelated promotional links. Explain the issue, testing environment and expected behavior.

## License

MIT — see [LICENSE](LICENSE).
