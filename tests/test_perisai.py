import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from perisai.core import analyze, check_permission, PermissionRequest, ReceiptChain
from perisai.dataset import as_dicts
from perisai.cli import run_eval


class TestEngine(unittest.TestCase):
    def test_bank_otp_scam_is_scam(self):
        v = analyze("Kami dari customer service bank, rekening diblokir hari ini, sebutkan kode OTP anda segera")
        self.assertEqual(v.label, "SCAM"); self.assertGreaterEqual(v.score, 65)

    def test_legit_otp_message_is_safe(self):
        v = analyze("Kode OTP anda 482913 untuk login aplikasi resmi. Jangan berikan kode ini kepada siapa pun, termasuk petugas bank.")
        self.assertEqual(v.label, "SAFE")

    def test_apk_invitation_flagged(self):
        v = analyze("Undangan pernikahan kami, silakan install aplikasi undangan.apk untuk melihat lokasi")
        self.assertIn(v.label, ("CAUTION", "SCAM"))

    def test_seed_phrase_flagged(self):
        v = analyze("Share your seed phrase with our official support team immediately")
        self.assertIn(v.label, ("CAUTION", "SCAM"))

    def test_family_message_safe(self):
        v = analyze("Bu, besok aku pulang jam 7 malam, tolong masakkan sayur asem ya. Terima kasih bu.")
        self.assertEqual(v.label, "SAFE")

    def test_official_domain_not_flagged(self):
        v = analyze("Info resmi di https://ojk.go.id terima kasih, cek di aplikasi resmi")
        self.assertEqual(v.label, "SAFE")

    def test_lookalike_brand_flagged(self):
        v = analyze("Verifikasi akun anda di https://dana-verifikasi.xyz/login sekarang juga")
        self.assertIn(v.label, ("CAUTION", "SCAM"))

    def test_every_verdict_cites_signals_or_is_clean(self):
        for d in as_dicts():
            v = analyze(d["text"])
            if v.score > 0:
                self.assertTrue(v.hits, d["id"])
            for h in v.hits:
                self.assertTrue(h.en and h.id_text, (d["id"], h.id))

    def test_deterministic(self):
        t = "Selamat anda pemenang undian, klaim hadiah, transfer biaya admin sekarang juga"
        self.assertEqual(analyze(t).to_dict(), analyze(t).to_dict())

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            analyze("   ")

    def test_score_bounds(self):
        v = analyze("OTP PIN seed phrase transfer hadiah undian segera rahasia ditangkap " * 5)
        self.assertLessEqual(v.score, 100); self.assertGreaterEqual(v.score, 0)

    def test_bilingual_advice_present(self):
        v = analyze("transfer sekarang juga, jangan bilang siapa-siapa, ini rahasia")
        self.assertTrue(v.advice_en and v.advice_id)


class TestDatasetEval(unittest.TestCase):
    def test_dataset_shape(self):
        rows = as_dicts()
        self.assertEqual(len(rows), 72)
        self.assertEqual(sum(r["label"] == "scam" for r in rows), 40)
        self.assertEqual(len({r["id"] for r in rows}), 72)

    def test_eval_metrics_reproducible(self):
        r = run_eval()
        f = r["flagged_caution_or_scam"]
        self.assertEqual(f["tp"] + f["fn"], 40)
        self.assertEqual(f["tn"] + f["fp"], 32)
        # Published numbers (EVIDENCE.md) — change only with a changelog note.
        self.assertEqual((f["tp"], f["fp"]), (40, 0))

    def test_probe_file_exists_and_honest(self):
        probe = json.loads((ROOT / "evidence" / "probe.json").read_text())
        self.assertEqual(len(probe["rows"]), 20)
        self.assertIn("not tuned", probe["note"])


class TestPermission(unittest.TestCase):
    def test_unlimited_no_proof_denied(self):
        v = check_permission(PermissionRequest("TradeBot", "trade", "unlimited", 0, ""))
        self.assertEqual(v.label, "SCAM")

    def test_capped_readonly_with_proof_safe(self):
        v = check_permission(PermissionRequest("Reader", "read receipts", "read-only, cap 0", 60, "registry:agent-123"))
        self.assertEqual(v.label, "SAFE")

    def test_no_proof_alone_is_caution(self):
        v = check_permission(PermissionRequest("Helper", "summarize", "read-only", 60, ""))
        self.assertEqual(v.label, "CAUTION")


class TestReceipts(unittest.TestCase):
    def test_chain_verifies(self):
        c = ReceiptChain()
        for t in ["halo bu, besok pulang", "transfer OTP segera rahasia"]:
            c.append(t, analyze(t))
        self.assertTrue(c.verify())

    def test_tamper_breaks_chain(self):
        c = ReceiptChain()
        c.append("pesan pertama", analyze("pesan pertama"))
        c.append("pesan kedua", analyze("pesan kedua"))
        c.chain[0]["label"] = "SAFE" if c.chain[0]["label"] != "SAFE" else "SCAM"
        self.assertFalse(c.verify())

    def test_message_not_stored(self):
        c = ReceiptChain()
        secret = "isi pesan rahasia pengguna 12345"
        r = c.append(secret, analyze(secret))
        self.assertNotIn(secret, json.dumps(r))
        self.assertEqual(len(r["msg_sha256"]), 64)


class TestCLIAndMCP(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-m", "perisai.cli", *args],
                              capture_output=True, text=True,
                              env={"PYTHONPATH": str(ROOT / "src"), "PATH": "/usr/bin:/bin"})

    def test_cli_check_json(self):
        out = self.run_cli("check", "--json", "sebutkan kode OTP anda segera, rekening diblokir hari ini")
        data = json.loads(out.stdout)
        self.assertIn(data["label"], ("CAUTION", "SCAM"))
        self.assertIn("receipt", data)

    def test_cli_eval_runs(self):
        out = self.run_cli("eval")
        self.assertEqual(out.returncode, 0)
        self.assertIn("72 synthetic", out.stdout)

    def test_mcp_tools(self):
        reqs = "\n".join(json.dumps(r) for r in [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "perisai_check", "arguments": {"text": "klaim hadiah undian, transfer biaya admin sekarang juga"}}},
        ]) + "\n"
        out = subprocess.run([sys.executable, "-m", "perisai.mcp_server"], input=reqs,
                             capture_output=True, text=True,
                             env={"PYTHONPATH": str(ROOT / "src"), "PATH": "/usr/bin:/bin"})
        lines = [json.loads(l) for l in out.stdout.strip().splitlines()]
        self.assertEqual(len(lines), 3)
        names = [t["name"] for t in lines[1]["result"]["tools"]]
        self.assertEqual(names, ["perisai_check", "perisai_permission", "perisai_eval"])
        verdict = json.loads(lines[2]["result"]["content"][0]["text"])
        self.assertIn(verdict["label"], ("CAUTION", "SCAM"))


if __name__ == "__main__":
    unittest.main()
