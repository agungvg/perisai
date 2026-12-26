# Sentient Foundation — Open Source AGI Grants
## Application draft: Perisai (grant track, $25,000 request)

Status: DRAFT — not submitted. Submit only on Lyso's tap at
https://sentient.foundation/grants (Typeform). Fields below are written as
copy-ready blocks; exact form wording may differ — map by meaning, do not
invent answers for fields not covered here. Applicant fills email / payout
details himself; none are stored in this repo.

---

### Project name
```
Perisai — swipe the scam away
```

### One-liner
```
An open-source scam guardian for WhatsApp-era Indonesia (Bahasa + English) that stops the scam before the savings are gone, plus an identity + capped-permission gate so AI agents prove who they are before they act for you.
```

### Track
```
Grant track — public good, no equity. Everything MIT: code, dataset schema, evals.
```

### Amount requested
```
$25,000 (the $25k tier), over 6 months, in 3 milestone tranches: $8,000 / $10,000 / $7,000.
```

### Which request-for-products items does this answer?
```
Both halves. (1) People the market forgot: "a guardian that stops a scam before an elder loses their savings" — scam protection for underserved, multilingual users on the cheapest phones. (2) Trustworthy infrastructure: "identity and safe hands for the agents about to act on our behalf" and "proof that a model is what it claims and did what it says" — agent permission gate + hash-chained verdict receipts.
```

### Problem
```
In Indonesia, 70% of adults faced a scam attempt in 12 months and 73% of attempts arrived on WhatsApp (GASA/Mastercard/Indosat, State of Scams in Indonesia 2026, survey n=1,160). Reported losses to the Indonesia Anti-Scam Centre (IASC, coordinated by OJK) reached Rp9.1 trillion from Nov 2024 to Dec 2025, with under 5% blocked or returned. Signature patterns are local and linguistic: WhatsApp APK wedding invitations that drain accounts, bank impersonation harvesting OTPs, family-emergency "new number" messages, task-job deposit traps. Global English-first filters do not speak this language — literally. The market skipped these users because they are poor, prepaid, and non-English. That is exactly who open AI should serve first.
```

### What exists today (working, verifiable)
```
A working public good, built before asking: (1) playable web demo — swipe trainer "Scam or safe?", paste-any-message checker, agent permission gate, single file, offline logic, nothing pasted leaves the page; (2) zero-dependency Python library + CLI + MCP server (perisai_check / perisai_permission / perisai_eval); (3) 20-signal explainable engine, every verdict cited in Bahasa + English; (4) hash-chained receipts, message stored only as SHA-256; (5) 72-message labelled open dataset; (6) 24 unit tests + browser/Python parity 72/72. Repo, demo and video links below. Honest limit, published in the repo: on a 20-message paraphrase probe written after the engine froze, recall is 0/10 with 0 false alarms. Rules catch known scripts; scammers paraphrase. The grant funds closing that gap in the open.
```

### Links
```
Demo: https://agungvg.github.io/perisai
Repo: https://github.com/agungvg/perisai
Evidence: https://github.com/agungvg/perisai/blob/main/EVIDENCE.md
Video: in repo at video/perisai-demo.mp4
```

### What is open, exactly?
```
Everything essential: engine code (MIT), signal library, dataset + schema, paraphrase probe, eval harness and raw results, web demo source, MCP server. Milestone outputs stay open: field-data schema and redaction pipeline (data itself shared only as consented, redacted, aggregated evals), model weights + training/eval code, agent-gate library. Anyone can run, inspect and build on it; open weights, once released, cannot be taken back.
```

### The six principles
```
Open — MIT code, data schema, evals, weights. Yours to keep — runs offline on the user's own phone, no account, no meter, cannot be revoked. Accessible — zero-dependency core, single-file web demo (~56 KB), designed for cheap Android and prepaid data. Good for humanity — targets the exact population losing savings to WhatsApp scams in Indonesia first, schema reusable for other languages. Private by default — messages never leave the device; receipts store SHA-256 hashes only; field reports consented + redacted. Empowering, not extractive — teaches by swiping real patterns, cites reasons in the user's language, hands people a capability instead of harvesting their messages.
```

### Milestones & tranches
```
M1 — Field data (months 1–2, $8,000). Consented, redacted scam-report pipeline with Indonesian community channels; labelling guide in Bahasa; held-out eval split the rules/model never train on; monthly published probe recall. Acceptance: ≥1,000 consented redacted reports labelled, held-out set frozen and published as eval, redaction pipeline open-source with tests.
M2 — Open model layer (months 3–4, $10,000). Small open-weights classifier for paraphrase/generalisation, distilled to run offline on cheap Android; cited-signal layer kept on top so verdicts still show their work; Bahasa + English. Acceptance: weights + training/eval code public (MIT/Apache), held-out recall/precision published against M1 set and the frozen paraphrase probe, on-device latency/size measured on a low-end Android profile.
M3 — Agent gate (months 5–6, $7,000). Agent identity + capped-permission receipts as a reusable open library + MCP tools; public receipt verifier; reference integration showing an agent denied for unbounded scope and approved for capped, expiring, identity-proven scope. Acceptance: library + verifier public with tests, integration demo live, docs for other builders.
```

### Budget
```
$25,000 total: builder time 6 months part-time-to-full-time focus $16,500; community data collection + labelling honoraria $4,000; low-end Android test devices + data $1,000; compute for model training/evals $2,000; hosting, domain, misc $500; contingency $1,000. No equity, no token, no paywall — the output is a public good.
```

### Why this builder
```
Independent Indonesian builder (agungvg on GitHub) shipping open-source AI/public-goods tools in the open: deterministic engines, MCP servers for agents, playable demos, honest evals with published failures. Perisai was built end-to-end — engine, dataset, probe, tests, parity, web, video — before this application, so the panel can verify the work instead of trusting a deck. Local language and local scam patterns are the home-field advantage no imported filter has.
```

### Risks & mitigations
```
Field data may be slow or sensitive → consent + redaction by design, community channels first, synthetic set remains as regression suite. Model may not beat rules on held-out data → publish the result either way; cited-signal layer ships regardless. False alarms could erode trust → precision reported alongside recall every month; CAUTION ("pause and verify") preferred over hard blocks. Solo builder → milestones are independently useful; everything open from day one so others can continue it.
```

### What success looks like in 6 months
```
A Bahasa-first scam guardian anyone can run offline, trained/evaluated on consented field data with public held-out numbers, paraphrase recall measurably above the 0/10 baseline, and an agent-permission gate other open-AI builders can drop in. If it works in Indonesia, the schema ports to every WhatsApp-first market the closed labs skipped.
```

---

## Pre-submit checklist (Lyso tap only)
- [ ] Open https://sentient.foundation/grants → application form (Typeform)
- [ ] Confirm grant track + $25k tier selected
- [ ] Paste blocks above; fill name/email/payout himself
- [ ] Verify demo + repo links open logged-out
- [ ] Submit once; screenshot confirmation; record date/ID here
