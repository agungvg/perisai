# Examples

```bash
# Scam: bank OTP harvesting -> SCAM 86/100, cited signals, receipt hash
PYTHONPATH=src python3 -m perisai.cli check "Kami dari customer service bank, rekening diblokir hari ini, sebutkan kode OTP anda segera"

# Safe: legit OTP notice (never-share warning recognised, not flagged)
PYTHONPATH=src python3 -m perisai.cli check "Kode OTP anda 482913 untuk login aplikasi resmi. Jangan berikan kode ini kepada siapa pun."

# Agent denied: unlimited scope, no identity proof, no expiry -> SCAM 82/100
PYTHONPATH=src python3 -m perisai.cli permission --agent TradeBot --action "trade for you" --scope unlimited --expires 0

# Agent approved: capped read-only, expiring, identity proven -> SAFE
PYTHONPATH=src python3 -m perisai.cli permission --agent ReceiptReader --action "read receipts" --scope "read-only, cap 0" --expires 60 --proof registry:agent-123

# JSON for pipelines / other agents
PYTHONPATH=src python3 -m perisai.cli check --json "klaim hadiah undian, transfer biaya admin sekarang juga"
PYTHONPATH=src python3 -m perisai.cli eval --json
```
