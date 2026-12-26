"""Perisai core: deterministic, explainable scam-signal engine.

Zero dependencies, runs on-device / offline. Same logic is mirrored in
web/index.html so the playable demo and the library agree verdict-for-verdict
on the bundled dataset (checked by tests/test_parity.py data, see EVIDENCE.md).

Design rule (Glass Box): every verdict cites the exact signals that fired,
with weights, in English and Bahasa Indonesia. No signal, no claim.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field

# ---------------------------------------------------------------- signals
# id, weight, regex (case-insensitive), EN explanation, ID explanation
SIGNALS = [
    ("otp_ask", 34, r"\b(otp|kode verifikasi|verification code|kode rahasia|pin anda|your pin|password anda|kata sandi)\b.*\b(kirim\w*|sebut\w*|beri\w*|share|send|tell|masuk\w*|input)\b|\b(kirim\w*|sebut\w*|beri\w*|share|send)\b.{0,30}\b(otp|kode verifikasi|verification code|pin)\b",
     "Asks you to share an OTP / PIN / verification code. No real bank ever asks this.",
     "Meminta OTP / PIN / kode verifikasi. Bank asli tidak pernah meminta ini."),
    ("apk_install", 40, r"(\.apk\b|install aplikasi|unduh aplikasi|download (the )?app|pasang aplikasi|klik file|buka file undangan)",
     "Pushes an APK / app install from a chat message — the wedding-invitation malware pattern.",
     "Mendorong install APK dari chat — pola malware undangan pernikahan."),
    ("seed_phrase", 38, r"(seed phrase|frasa pemulihan|recovery phrase|private key|kunci privat|12 kata|24 kata)",
     "Asks for a seed phrase / private key. Whoever has it owns the wallet.",
     "Meminta seed phrase / private key. Siapa yang punya, dia pemilik dompetnya."),
    ("transfer_ask", 26, r"\b(transfer|kirim uang|send money|wire|top ?up|isi saldo|deposit\w*|bayar dulu|pay (first|now|the fee)|transfer dulu)\b",
     "Asks for a money transfer / upfront payment.",
     "Meminta transfer uang / pembayaran di muka."),
    ("urgency", 14, r"\b(segera|sekarang juga|hari ini juga|dalam \d+ (menit|jam)|urgent|immediately|right now|expires? (today|in)|hangus|diblokir hari ini|account will be (closed|blocked|suspended)|sebelum terlambat|act now|limited time|kuota terbatas)\b",
     "Manufactured urgency — pressure to act before you can think or verify.",
     "Urgensi buatan — tekanan bertindak sebelum sempat berpikir / verifikasi."),
    ("secrecy", 16, r"\b(jangan bilang|jangan beri tahu|rahasia|diam-diam|keep (it|this) secret|don't tell|do not tell|tanpa sepengetahuan)\b",
     "Demands secrecy from family / bank — isolates the victim.",
     "Meminta merahasiakan dari keluarga / bank — mengisolasi korban."),
    ("prize", 20, r"\b(menang|pemenang|hadiah|winner|you (have )?won|lottery|undian|giveaway|klaim hadiah|claim your (prize|reward)|bonus gratis|free (iphone|money|crypto))\b",
     "Unsolicited prize / giveaway you never entered.",
     "Hadiah / undian tak diminta yang tidak pernah Anda ikuti."),
    ("impersonation", 18, r"\b(saya dari|kami dari|atas nama|petugas (bank|kepolisian|pajak)|customer service|cs (bank|resmi)|polisi|kejaksaan|ojk|bank indonesia|this is (the )?(bank|police|irs|support team)|official (support|team))\b",
     "Claims to be a bank / police / official — identity asserted in chat, not proven.",
     "Mengaku bank / polisi / pejabat — identitas diklaim di chat, tidak terbukti."),
    ("family_emergency", 22, r"\b(ini (aku|anak|mama|papa|ibu|bapak)|hp (aku|ku) (rusak|hilang|ganti nomor)|nomor baru|ganti nomor|new number|mom,? (it's|its) me|dad,? (it's|its) me|tolong transfer|lagi di (rs|rumah sakit|kantor polisi))\b",
     "Family-emergency / new-number pattern — classic impersonation of a relative.",
     "Pola darurat keluarga / nomor baru — penyamaran kerabat klasik."),
    ("guaranteed_return", 24, r"\b(profit pasti|pasti untung|dijamin untung|guaranteed (profit|return)|return \d+ ?%|bunga \d+ ?% (per|/)(hari|minggu|bulan)|double your|lipat ganda|tanpa risiko|risk[- ]free|modal kembali)\b",
     "Guaranteed / unrealistic investment return.",
     "Imbal hasil investasi dijamin / tidak realistis."),
    ("task_job", 20, r"\b(tugas (sederhana|online)|like (dan|and) (subscribe|follow)|komisi harian|kerja (santai|dari rumah).{0,30}(juta|per hari)|earn \$?\d+ (per|a) day|simple tasks?.{0,30}(earn|commission)|deposit untuk (naik level|membuka tugas))\b",
     "Task / like-and-earn job scam — small commission first, deposit trap later.",
     "Penipuan tugas / like-earn — komisi kecil dulu, jebakan deposit kemudian."),
    ("authority_threat", 20, r"\b(ditangkap|pidana|denda|surat panggilan|rekening (anda )?(dibekukan|diblokir)|arrest|legal action|lawsuit|warrant|blokir permanen)\b",
     "Threat of arrest / frozen account / legal action to force compliance.",
     "Ancaman ditangkap / rekening dibekukan / jalur hukum untuk memaksa."),
    ("suspicious_link", 22, r"(https?://|www\.)[^\s]*(bit\.ly|tinyurl|cutt\.ly|rb\.gy|s\.id|shorturl|\.xyz|\.top|\.click|\.online|\.site|\.vip|\.cc/|\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})",
     "Shortened / lookalike / high-risk-TLD link hiding the real destination.",
     "Tautan pendek / mirip / TLD berisiko menyembunyikan tujuan asli."),
    ("brand_mismatch_link", 26, r"(https?://|www\.)[^\s]*(bca|bri|mandiri|bni|dana|ovo|gopay|shopee|tokopedia|whatsapp|telegram|binance)[^\s]*\.(xyz|top|click|online|site|vip|cc|info|live|pro)\b",
     "Brand name in a non-official domain — lookalike site.",
     "Nama brand di domain tidak resmi — situs tiruan."),
    ("any_link", 6, r"https?://[^\s]+",
     "Contains a link from an unverified sender.",
     "Berisi tautan dari pengirim tak terverifikasi."),
    ("crypto_payment", 18, r"\b(bayar (pakai|dengan) (usdt|btc|bitcoin|crypto)|send .{0,12}\b(usdt|btc|eth)\b|gift card|voucher (steam|google play)|redeem code)\b",
     "Payment demanded in crypto / gift cards — irreversible by design.",
     "Pembayaran diminta via kripto / gift card — tidak bisa dibatalkan."),
    ("romance_invest", 16, r"\b(sayang|darling|my love|aku percaya kamu|i trust you).{0,80}\b(investasi|trading|platform|profit|usdt)\b|\b(investasi|trading).{0,80}\b(sayang|darling|my love)\b",
     "Romance + investment in one thread — pig-butchering pattern.",
     "Romansa + investasi dalam satu chat — pola pig-butchering."),
    ("agent_overreach", 38, r"\b(approve (all|unlimited)|unlimited approval|sign (this|the) (transaction|message) (now|blind)|tanda tangani|berikan akses penuh|full access|disable (2fa|verification)|matikan verifikasi|connect your wallet and (approve|sign))\b",
     "Agent / dApp asks for unlimited approval or blind signing — permission far beyond the task.",
     "Agent / dApp meminta approval tak terbatas / tanda tangan buta — izin jauh melebihi tugas."),
    ("fee_to_release", 24, r"\b(biaya (admin|pencairan|aktivasi|lepas)|bayar biaya.{0,30}(hadiah|dana|pinjaman|cair)|fee to (release|unlock|claim)|activation fee)\b",
     "Pay a fee to release a prize / loan / funds — the money never arrives.",
     "Bayar biaya untuk mencairkan hadiah / pinjaman / dana — uangnya tidak pernah datang."),
    ("too_good_price", 14, r"\b(diskon \d{2,3} ?%|promo \d{2,3} ?%|harga (salah|error)|flash sale.{0,20}transfer|iphone.{0,20}(rp ?\d|juta).{0,20}transfer)\b",
     "Too-good price pushing an off-platform transfer.",
     "Harga terlalu murah mendorong transfer di luar platform."),
]

SAFE_SIGNALS = [
    ("official_domain", -18, r"https?://(www\.)?(bca\.co\.id|bri\.co\.id|bankmandiri\.co\.id|bni\.co\.id|ojk\.go\.id|go\.id|kemenkes\.go\.id|dana\.id|ovo\.id|gopay\.co\.id|shopee\.co\.id|tokopedia\.com|whatsapp\.com|google\.com|apple\.com)\b",
     "Link goes to the official domain.",
     "Tautan menuju domain resmi."),
    ("never_share_warning", -16, r"\b(jangan (pernah )?(berikan|bagikan|sebutkan).{0,30}(otp|pin|kode)|never share your (otp|pin|code)|bank tidak pernah meminta)\b",
     "Explicitly warns never to share OTP/PIN — what real banks say.",
     "Secara eksplisit memperingatkan jangan bagikan OTP/PIN — seperti bank asli."),
    ("verify_callback", -12, r"\b(hubungi (call center|nomor resmi)|telepon (kami|call center) di|call us (back )?at|verify (in|via) (the|our) app|cek di aplikasi resmi)\b",
     "Directs you to verify via official channel / app.",
     "Mengarahkan verifikasi lewat kanal / aplikasi resmi."),
    ("no_ask_context", -8, r"\b(terima kasih|thank you|sampai jumpa|see you|jadwal|schedule|pengingat|reminder|resi|tracking number|nomor resi)\b",
     "Ordinary context (thanks / schedule / tracking) with no ask.",
     "Konteks biasa (terima kasih / jadwal / resi) tanpa permintaan."),
]

_COMPILED = [(sid, w, re.compile(p, re.I | re.S), en, idn) for sid, w, p, en, idn in SIGNALS]
_COMPILED_SAFE = [(sid, w, re.compile(p, re.I | re.S), en, idn) for sid, w, p, en, idn in SAFE_SIGNALS]


@dataclass
class SignalHit:
    id: str
    weight: int
    en: str
    id_text: str

    def to_dict(self):
        return {"id": self.id, "weight": self.weight, "en": self.en, "id_text": self.id_text}


@dataclass
class Verdict:
    score: int
    label: str  # SAFE | CAUTION | SCAM
    hits: list = field(default_factory=list)
    advice_en: str = ""
    advice_id: str = ""

    def to_dict(self):
        return {"score": self.score, "label": self.label,
                "signals": [h.to_dict() for h in self.hits],
                "advice_en": self.advice_en, "advice_id": self.advice_id}


ADVICE = {
    "SCAM": ("Stop. Do not transfer, install, or share codes. Verify through the official app / number on your card, and tell a family member.",
             "Berhenti. Jangan transfer, install, atau bagikan kode. Verifikasi lewat aplikasi resmi / nomor di kartu, dan beri tahu keluarga."),
    "CAUTION": ("Pause and verify independently: open the official app yourself (never via this link) or call the number on your card.",
                "Jeda dan verifikasi mandiri: buka aplikasi resmi sendiri (jangan lewat tautan ini) atau telepon nomor di kartu."),
    "SAFE": ("No scam signals found. Still, never share OTP/PIN with anyone.",
             "Tidak ditemukan sinyal penipuan. Tetap, jangan pernah bagikan OTP/PIN ke siapa pun."),
}


def analyze(text: str) -> Verdict:
    """Score one message. Deterministic: same text -> same verdict, always."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text must be a non-empty string")
    hits, score = [], 0
    warns_never_share = bool(_COMPILED_SAFE[1][2].search(text))
    for sid, w, rx, en, idn in _COMPILED:
        if sid == "otp_ask" and warns_never_share:
            continue  # "never share your OTP" is the real-bank pattern, not an ask
        if rx.search(text):
            hits.append(SignalHit(sid, w, en, idn)); score += w
    strong = any(h.weight >= 32 for h in hits)
    for sid, w, rx, en, idn in _COMPILED_SAFE:
        if sid == "no_ask_context" and strong:
            continue  # polite words are cheap camouflage next to a strong signal
        if rx.search(text):
            hits.append(SignalHit(sid, w, en, idn)); score += w
    score = max(0, min(100, score))
    label = "SCAM" if score >= 65 else "CAUTION" if score >= 35 else "SAFE"
    hits.sort(key=lambda h: -abs(h.weight))
    en, idn = ADVICE[label]
    return Verdict(score=score, label=label, hits=hits, advice_en=en, advice_id=idn)


# ------------------------------------------------------- agent permission
@dataclass
class PermissionRequest:
    agent: str
    action: str
    scope: str            # e.g. "read-only", "pay <= 50 USD", "unlimited"
    expires_minutes: int = 60
    identity_proof: str = ""   # e.g. signed claim / registry id; empty = unproven


def check_permission(req: PermissionRequest) -> Verdict:
    """Second half of the RFP: identity + safe hands for agents.

    An agent asking to act for you gets the same treatment as a chat message:
    cited signals, capped scope, expiry, proof of identity — or denial.
    """
    hits, score = [], 0
    def add(sid, w, en, idn):
        nonlocal score
        hits.append(SignalHit(sid, w, en, idn)); score += w
    if not req.identity_proof.strip():
        add("no_identity_proof", 30, "Agent presents no verifiable identity proof.",
            "Agent tidak menunjukkan bukti identitas yang bisa diverifikasi.")
    if re.search(r"unlimited|full access|all|selamanya|tanpa batas", req.scope, re.I):
        add("unbounded_scope", 34, "Requested scope is unbounded — no cap on amount or actions.",
            "Cakupan yang diminta tak terbatas — tanpa batas jumlah / aksi.")
    if req.expires_minutes <= 0 or req.expires_minutes > 24 * 60:
        add("no_expiry", 18, "Permission has no sane expiry (must be 1 minute – 24 hours).",
            "Izin tanpa kedaluwarsa wajar (harus 1 menit – 24 jam).")
    blob = f"{req.agent} {req.action} {req.scope}"
    for sid, w, rx, en, idn in _COMPILED:
        if sid in ("seed_phrase", "agent_overreach", "otp_ask") and rx.search(blob):
            add(sid, w, en, idn)
    if re.search(r"read[- ]only|hanya baca|<=|maksimal|cap", req.scope, re.I):
        add("capped_scope", -16, "Scope is explicitly capped / read-only.",
            "Cakupan dibatasi eksplisit / hanya baca.")
    score = max(0, min(100, score))
    if not req.identity_proof.strip():
        score = max(score, 35)  # identity gate: unproven agent is never plain SAFE
    label = "SCAM" if score >= 65 else "CAUTION" if score >= 35 else "SAFE"
    hits.sort(key=lambda h: -abs(h.weight))
    en, idn = ADVICE[label]
    return Verdict(score=score, label=label, hits=hits, advice_en=en, advice_id=idn)


# ------------------------------------------------------------ receipts
class ReceiptChain:
    """Hash-chained verdict receipts: proof an AI did what it claims.

    Each receipt commits to the previous hash + message hash + verdict.
    The message itself is never stored — only its SHA-256 (private by default).
    Tampering with any past receipt breaks every later link (tested).
    """

    def __init__(self):
        self.chain = []

    def append(self, text: str, verdict: Verdict) -> dict:
        prev = self.chain[-1]["hash"] if self.chain else "0" * 64
        msg_hash = hashlib.sha256(text.encode()).hexdigest()
        body = {"i": len(self.chain), "prev": prev, "msg_sha256": msg_hash,
                "score": verdict.score, "label": verdict.label,
                "signals": [h.id for h in verdict.hits]}
        body["hash"] = hashlib.sha256(
            json.dumps(body, sort_keys=True).encode()).hexdigest()
        self.chain.append(body)
        return body

    def verify(self) -> bool:
        prev = "0" * 64
        for i, r in enumerate(self.chain):
            if r["i"] != i or r["prev"] != prev:
                return False
            body = {k: r[k] for k in ("i", "prev", "msg_sha256", "score", "label", "signals")}
            if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != r["hash"]:
                return False
            prev = r["hash"]
        return True
