# Tender Eligibility Rule Linter

**GOVIND AI LABS — Govind Singh Kushwah**

Validate fictional tender eligibility rule identifiers, dependency references and cyclic prerequisite chains.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Validates rule structure only; never determines legal eligibility or evaluates applicants. Rule dependencies are explicit and bounded.

## Research Context and Attribution

- [webtruffle/government-tenders-rfps](https://github.com/webtruffle/government-tenders-rfps) — previously reported license metadata: unknown; research reference only.
- [Janu-Chaudhary/chardi-contracts](https://github.com/Janu-Chaudhary/chardi-contracts) — previously reported license metadata: unknown; research reference only.
- [d4d0h/tenderradar](https://github.com/d4d0h/tenderradar) — previously reported license metadata: unknown; research reference only.

Independently written with AI assistance. No upstream code, datasets, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
