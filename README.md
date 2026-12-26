# Perisai — swipe the scam away

![Perisai logo](assets/logo-256.png)

**A guardian that stops the scam before the savings are gone — and makes AI agents prove who they are before they act for you.**

Perisai (*shield* in Bahasa Indonesia) is an open-source AI public good for
WhatsApp-era Indonesia, built for the Sentient Foundation Open Source AGI
Grant programme. It answers both halves of Sentient's request for products:

1. **For the people the market forgot** — scam protection in Bahasa + English:
   a playable swipe trainer ("Scam or safe?") whose engine is the real
   detector, plus a paste-any-message checker that cites every signal.
2. **The infrastructure that makes it trustworthy** — agent identity +
   capped-permission gate, and hash-chained verdict receipts: proof an AI
   did what it claims, with the message stored only as SHA-256.

## Why Indonesia, why now

- 70% of Indonesian adults faced a scam attempt in 12 months; 73% of attempts
  arrived on WhatsApp (GASA / Mastercard / Indosat, *State of Scams in
  Indonesia 2026*, survey of 1,160 adults — estimate, see EVIDENCE.md).
- Reported losses to the Indonesia Anti-Scam Centre (IASC, coordinated by
  OJK): Rp9.1 trillion, Nov 2024–Dec 2025.
- Signature local patterns: WhatsApp APK wedding invitations, bank
  impersonation + OTP harvesting, family-emergency "new number", task-job
  deposit traps, lookalike-brand phishing. Perisai's signal library is built
  around exactly these, in the language victims actually receive them.

## Play / use

- **Web demo:** https://agungvg.github.io/perisai — swipe deck, paste-a-message
  checker, agent permission gate. Single file, works offline, nothing you
  paste leaves the page.
- **Repo:** https://github.com/agungvg/perisai
- **Video:** `video/perisai-demo.mp4`

```bash
git clone https://github.com/agungvg/perisai && cd perisai

# Check a message (cited signals, EN + ID advice, receipt hash)
PYTHONPATH=src python3 -m perisai.cli check "Kami dari customer service bank, rekening diblokir hari ini, sebutkan kode OTP anda segera"

# Re-run the open eval
PYTHONPATH=src python3 -m perisai.cli eval

# Gate an agent permission request
PYTHONPATH=src python3 -m perisai.cli permission --agent TradeBot --action "trade for you" --scope unlimited --expires 0
PYTHONPATH=src python3 -m perisai.cli permission --agent ReceiptReader --action "read receipts" --scope "read-only, cap 0" --expires 60 --proof registry:agent-123

# Tests (24) + browser/Python parity (72/72)
PYTHONPATH=src python3 -m unittest discover -s tests -v
node tests/parity.mjs
```

## MCP (for agents)

```bash
PYTHONPATH=src python3 -m perisai.mcp_server
```

Tools: `perisai_check`, `perisai_permission`, `perisai_eval`
(JSON-RPC 2.0 over stdio, zero dependencies). Any agent can ask "is this
message / this permission request safe?" before it acts.

## How it works

- **20 scam signals + 4 safe signals**, weighted, deterministic, explainable:
  OTP ask, APK install, seed phrase, transfer ask, urgency, secrecy, prize,
  impersonation, family emergency, guaranteed return, task-job, authority
  threat, suspicious / lookalike links, crypto payment, romance-investment,
  agent overreach, fee-to-release, too-good price. Safe side: official
  domain, never-share-OTP warning, verify-via-official-channel, ordinary
  context. Every verdict cites what fired, in English and Bahasa.
- **Identity gate:** an agent with no verifiable identity proof can never be
  plain SAFE; unbounded scope and missing expiry are cited denials.
- **Receipts:** each verdict hash-chains to the previous one. Tamper with a
  past receipt and verification fails (tested). Messages are never stored —
  only their SHA-256. Private by default, runs on the cheapest phone.
- **One engine, two surfaces:** the browser engine is *generated* from the
  Python source (`scripts/build_web.py`) and parity-tested in Node:
  72/72 identical verdicts.

## Honest evidence (read this before believing the demo)

| Set | Result | What it means |
|---|---|---|
| Bundled dataset, 72 synthetic messages (40 scam / 32 safe) | 40/40 scams flagged CAUTION+, 0 false alarms | Author-written, modelled on documented patterns, and used to tune the rules. A regression suite, **not** a field claim. |
| Paraphrase probe, 20 messages written after the engine froze | **0/10 scams flagged, 0 false alarms** | Rules catch yesterday's script; scammers paraphrase. Published as-is in `evidence/probe.json`. |

That gap is the grant case: consented field data + an open on-device model
layer, with cited signals kept. See [EVIDENCE.md](EVIDENCE.md).

## The ask

**$25,000 grant track, 6 months, 3 milestones** ($8k field data → $10k open
model layer → $7k agent gate library). Full draft, budget and milestone
acceptance criteria in [GRANT-APPLICATION-DRAFT.md](GRANT-APPLICATION-DRAFT.md).
Everything MIT: code, dataset schema, evals.

## Layout

| Path | What |
|---|---|
| `src/perisai/core.py` | Signal engine, permission gate, receipt chain |
| `src/perisai/dataset.py` | 72 labelled synthetic messages + honesty note |
| `src/perisai/probe.py` | 20-message paraphrase probe (not tuned against) |
| `src/perisai/cli.py` / `mcp_server.py` | CLI + MCP server |
| `web/index.html` | Playable single-file demo (generated) |
| `tests/` | 24 unit tests + Node parity test |
| `evidence/` | eval.json, probe.json, web screenshots (PNG) |
| `video/` | Demo video |
| `PITCH.md`, `GRANT-APPLICATION-DRAFT.md`, `DEMO-SCRIPT.md` | Grant package |

## Status & honesty box

Working today: engine, CLI, MCP, playable web demo, tests, parity, receipts.
**Not yet done:** field data (dataset is synthetic), model layer (rules only —
probe shows the limit), Android app, community partners. No users, no
traction, and no deployment beyond the demo page are claimed anywhere.
