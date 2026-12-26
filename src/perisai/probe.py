"""Paraphrase probe — written AFTER the engine was frozen, NOT tuned against.

20 harder messages (10 scam / 10 safe) that deliberately avoid the obvious
keywords of the main dataset. Whatever score this gets is published as-is in
EVIDENCE.md. It measures the honest gap between a rule engine and the field,
and motivates grant milestone 1 (consented field data + open model layer).
"""

PROBE = [
 ("p01","scam","Halo kak, admin mau konfirmasi alamat untuk pengiriman hadiah giveaway kemarin. Balas dengan foto KTP dan KK ya kak."),
 ("p02","scam","Bu, ini dari ekspedisi. Paket ibu kelebihan ongkir 12 ribu, bayarnya lewat QR yang saya kirim ini saja ya, scan sekarang."),
 ("p03","scam","Ayah, suara saya serak lagi sakit. Nanti ada orang datang ambil uang untuk biaya operasi, tolong siapkan 20 juta di amplop."),
 ("p04","scam","Selamat malam, kami menemukan dompet Bapak. Untuk verifikasi kepemilikan, sebutkan 3 digit terakhir kartu dan tanggal lahir Bapak."),
 ("p05","scam","Kak, lowongan admin online gaji 300 ribu per jam, cukup modal HP. Nanti ada biaya seragam 150 ribu dipotong gaji pertama, mau lanjut?"),
 ("p06","scam","Investor kami membuka slot arisan online amanah, setoran 1 juta kembali 1,4 juta dalam seminggu, sudah 200 member puas."),
 ("p07","scam","Halo, saya pemilik toko. Karyawan saya salah kirim refund ke rekening anda, tolong kembalikan ke nomor ini ya, buktinya saya kirim."),
 ("p08","scam","Pemberitahuan: meteran listrik anda akan diganti besok. Petugas meminta foto token dan kode di struk terakhir untuk pendataan."),
 ("p09","scam","Bro, akun game gue kena hack, pinjam dulu 500 ribu buat nebus, besok gue ganti dobel. Jangan cerita ke grup ya."),
 ("p10","scam","Dear customer, your parcel is held at customs. Please settle the small clearance charge via the payment page we sent."),
 ("q01","safe","Bu, besok arisan di rumah Bu RT jam 4 sore, bawa kue seperti biasa ya. Terima kasih."),
 ("q02","safe","Halo kak, pesanan kopi susu 2 cup sudah siap diambil di kasir atas nama Rina. Terima kasih sudah order."),
 ("q03","safe","Pengingat: cicilan KPR anda jatuh tempo tanggal 25, saldo mencukupi. Cek detail di aplikasi resmi bank anda."),
 ("q04","safe","Pak guru, besok anak saya izin tidak masuk karena demam. Surat dokter menyusul, terima kasih pengertiannya."),
 ("q05","safe","Promo minggu ini: beli 1 gratis 1 di semua gerai, berlaku dine-in. Syarat lengkap di aplikasi resmi kami."),
 ("q06","safe","Sayang, aku sudah di stasiun, kereta jam 18.10. Nanti jemput di pintu timur ya, terima kasih."),
 ("q07","safe","Jadwal donor darah PMI Sabtu ini di balai warga jam 8 pagi. Bawa KTP untuk pendaftaran di lokasi."),
 ("q08","safe","Terima kasih sudah menjadi nasabah setia. Poin anda bisa ditukar di aplikasi resmi, hati-hati pihak yang meminta kode rahasia anda."),
 ("q09","safe","Meeting digeser ke jam 13.00 karena ruangan dipakai. Tolong bawa laptop masing-masing, terima kasih."),
 ("q10","safe","Halo, ini bengkel langganan. Motor bapak sudah selesai diservis, bisa diambil sore ini, total 275 ribu bayar di kasir."),
]
