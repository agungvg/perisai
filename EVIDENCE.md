# Perisai — Evidence

Everything below was run on 2026-12-26 from this repo. Reproduce with the
commands shown. Numbers that are estimates say so; numbers that are ours say
exactly what they were measured on.

## 1. Problem evidence (external, cited)

| Claim | Source | Caveat |
|---|---|---|
| 70% of Indonesian adults faced a scam attempt in the previous 12 months; average 63 attempts/person/year; 10% lost money/data | GASA + Mastercard + Indosat Ooredoo Hutchison, *State of Scams in Indonesia 2026* (launched Jakarta 17 Nov 2026), survey n=1,160 adults, 16 Mar–13 Apr 2026 | Survey estimate, not police/regulator records |
| 73% of those who faced an attempt encountered it on WhatsApp (Facebook 32%, Instagram 28%) | Same GASA 2026 report via Katadata | Survey self-report |
| Estimated losses Rp104.3 trillion/year; average loss Rp4.89M, median ~Rp1.2M | Same report (average × ~21.3M estimated affected adults) | Modelled estimate; roughly double the 2025 edition (Rp49T) |
| Rp9.1 trillion losses **reported** to IASC, 22 Nov 2024–14 Jan 2026 (432,637 reports); <5% of losses blocked/returned | Indonesia Anti-Scam Centre (IASC, Satgas PASTI coordinated by OJK), via detikFinance | Reported cases only — a floor, not the total |
| 3,924 malicious-APK-via-WhatsApp reports through Nov 2025; phishing incl. fake invitations/APKs 15,800 reports | OJK briefing via IASC data | Report counts, not incidence |

Programme fit source: Sentient Foundation grants page (read 2026-12-26):
$42M committed, grant track "no equity, no lockups, no claim on your work",
rolling review, request-for-products halves = (1) people the market forgot —
explicitly "a guardian that stops a scam before an elder loses their
savings"; (2) trustworthy infrastructure — "identity and safe hands for the
agents about to act on our behalf" and "proof that a model is what it claims
and did what it says". https://sentient.foundation/grants

## 2. Engine eval (ours, synthetic — regression suite)

```
$ PYTHONPATH=src python3 -m perisai.cli eval
Perisai eval — 72 synthetic messages (40 scam / 32 safe)
Flagged (CAUTION+): recall 100.0%  precision 100.0%  accuracy 100.0%
SCAM-label-only recall: 47.5%
Misses: 0  False alarms: 0
```

- Dataset: author-written, modelled on documented Indonesian patterns
  (APK invitations, OTP harvesting, family-emergency, prize/fee-to-release,
  task-job, guaranteed-return, pig-butchering, lookalike phishing, agent
  overreach) + ordinary safe messages incl. legit OTP notices.
- The rules were tuned against this set (three principled fixes during
  development: Indonesian verb morphology `kirimkan/sebutkan`, never-share
  warning suppresses OTP-ask, polite context cannot cancel a strong signal).
  **Therefore 100% is a regression result, not a field-performance claim.**
- SCAM-label-only recall is 47.5%: many real-pattern scams land at CAUTION
  ("pause and verify") rather than SCAM. That is the intended product
  behaviour for a guardian — interruption before transfer — and it is
  reported, not hidden. Raw rows: `evidence/eval.json`.

## 3. Paraphrase probe (ours, adversarial — the honest gap)

20 messages (10 scam / 10 safe) written **after** the engine was frozen,
deliberately avoiding the dataset's obvious keywords (QRIS overcharge,
voice-note family emergency, "wrong refund" return scam, customs fee, …).
Not tuned against. Result, published as-is (`evidence/probe.json`):

```
probe flagged recall 0/10 · false alarms 0/10
```

Interpretation: a keyword/signal engine catches known scripts and stays
quiet on ordinary messages, but paraphrased social engineering walks past
it. Closing that gap needs (a) consented, redacted field reports and
(b) a small open-weights model layer that generalises — grant milestones
M1–M2. Any future tuning against this probe must retire it and write a new
one; the probe file says so.

## 4. Tests & parity

```
$ PYTHONPATH=src python3 -m unittest discover -s tests
Ran 24 tests in ~1s — OK

$ node tests/parity.mjs
parity: 72/72 identical verdicts; permission demo=SCAM/82
```

Covered: OTP scam vs legit OTP notice, APK invitation, seed phrase,
lookalike vs official domain, cited-signals invariant, determinism, score
bounds, bilingual advice, dataset shape, published metrics, permission gate
(unlimited+no-proof = SCAM, capped+proof = SAFE, no-proof floor = CAUTION),
receipt chain verify + tamper-breaks-chain + message-not-stored, CLI JSON,
MCP initialize/tools-list/tools-call.

## 5. Worked examples (real output)

Bank OTP harvesting → SCAM 86/100 (otp_ask +34, authority_threat +20,
impersonation +18, urgency +14), receipt hash issued, message stored only
as SHA-256.

Agent `TradeBot`, scope `unlimited`, no expiry, no identity proof →
SCAM 82/100 (unbounded_scope +34, no_identity_proof +30, no_expiry +18).
Agent `ReceiptReader`, scope `read-only, cap 0`, 60-min expiry, registry
proof → SAFE 0/100.

## 6. Web demo verification

- Single file `web/index.html` (~56 KB), generated from Python source of
  truth by `scripts/build_web.py`; engine parity-tested (above).
- Screenshots: `evidence/web-desktop.png` (1280×900),
  `evidence/web-mobile.png` (390×844), headless Chrome, 2026-12-26.
  Hero is the playable swipe deck; count-up stats; paste checker and
  permission gate run the same engine client-side.
- Live deploy verified after publish (URL + byte/marker check recorded in
  the delivery report; if you are reading this in the repo, the README
  links the live page).

## 7. What is NOT claimed

No users, no traction, no field accuracy, no Android app, no community
partners signed, no model trained. Dataset is synthetic. Probe recall is
0/10 and stays published until a held-out field eval replaces it.
