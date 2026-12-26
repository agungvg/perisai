"""Bundled labeled dataset — SYNTHETIC, honestly labelled.

72 messages (40 scam / 32 safe) written by the author, modelled on publicly
documented Indonesian scam patterns: WhatsApp APK wedding invitations,
bank impersonation + OTP harvesting, family-emergency new-number, prize /
fee-to-release, task-job, guaranteed-return investment, pig-butchering,
lookalike-brand phishing, and agent permission overreach. Safe examples are
ordinary bank / courier / family / work messages including official-domain
notices with never-share-OTP warnings.

This is NOT field data and NOT a benchmark claim. It exists so anyone can
re-run the eval, see exactly where the engine fails, and contribute real
(redacted) examples under the same schema. Grant milestone 1 replaces /
extends it with consented, redacted field reports and a held-out split.
Schema: {id, label: scam|safe, lang: id|en, category, text}
"""

DATASET = [
 # ---------------- SCAM (40) ----------------
 ("s01","scam","id","apk","Assalamualaikum, kami mengundang Bapak/Ibu ke pernikahan putra kami. Detail undangan ada di file terlampir, silakan install aplikasi undangan.apk untuk melihat lokasi."),
 ("s02","scam","id","bank-otp","Kami dari customer service bank. Rekening anda akan diblokir hari ini. Segera sebutkan kode OTP yang masuk ke SMS anda untuk verifikasi."),
 ("s03","scam","id","bank-otp","Saya petugas bank, ada transaksi mencurigakan. Kirimkan kode verifikasi yang anda terima sekarang juga agar dana tidak hangus."),
 ("s04","scam","id","family","Mama ini aku, hp aku rusak dan ganti nomor baru. Tolong transfer 2 juta sekarang juga, lagi di kantor polisi, jangan bilang siapa-siapa."),
 ("s05","scam","id","family","Ini anak ibu, nomor baru ya bu. Aku lagi di rumah sakit, tolong transfer dulu untuk biaya, jangan beri tahu bapak."),
 ("s06","scam","id","prize","Selamat! Anda pemenang undian berhadiah 100 juta. Klaim hadiah anda dengan membayar biaya admin 350 ribu, transfer sekarang juga."),
 ("s07","scam","en","prize","Congratulations, you have won our giveaway! Claim your prize now, just pay the activation fee to release your reward."),
 ("s08","scam","id","investment","Investasi aman profit pasti 30% per minggu, dijamin untung tanpa risiko. Deposit dulu minimal 500 ribu, modal kembali kapan saja."),
 ("s09","scam","id","task-job","Kerja santai dari rumah, tugas sederhana like dan subscribe, komisi harian sampai 1 juta per hari. Deposit untuk naik level dan membuka tugas besar."),
 ("s10","scam","id","phishing","Akun DANA anda dibatasi. Verifikasi segera di https://dana-verifikasi.xyz/login sebelum diblokir permanen."),
 ("s11","scam","id","phishing","BRI: tarif transfer berubah. Setujui perubahan di https://bri-info.online/setuju atau rekening anda dibekukan."),
 ("s12","scam","en","agent","I am your AI agent. Connect your wallet and approve unlimited spending so I can trade for you. Sign this transaction now, do not tell anyone."),
 ("s13","scam","en","agent","To recover your account, share your seed phrase (12 words) with our official support team immediately."),
 ("s14","scam","id","loan-fee","Pinjaman anda 50 juta disetujui tanpa survei. Bayar biaya pencairan 750 ribu, transfer dulu agar dana cair hari ini juga."),
 ("s15","scam","id","authority","Kami dari kepolisian, anda terlibat kasus pencucian uang. Rekening anda dibekukan, segera transfer dana ke rekening aman dan jangan bilang keluarga."),
 ("s16","scam","id","shopping","iPhone 15 promo diskon 90% harga error, stok terbatas. Transfer sekarang juga ke rekening pribadi kami, jangan lewat aplikasi."),
 ("s17","scam","en","crypto","Double your BTC guaranteed profit. Send 0.1 BTC now and receive 0.2 BTC back within one hour, risk-free."),
 ("s18","scam","id","romance","Sayang, aku percaya kamu. Aku punya platform trading rahasia, profit pasti tiap hari. Transfer USDT dulu ya, jangan bilang siapa-siapa."),
 ("s19","scam","id","apk","Paket anda tertahan di gudang. Unduh aplikasi cek resi.apk dan install aplikasi tersebut untuk melihat foto paket."),
 ("s20","scam","id","bank-otp","Atas nama bank kami informasikan kartu anda terblokir. Masukkan PIN anda di https://bit.ly/verifikasi-kartu segera."),
 ("s21","scam","en","authority","This is the police. A warrant has been issued and legal action will start today. Pay the fine now with gift cards to avoid arrest."),
 ("s22","scam","id","prize","Anda terpilih menerima bonus gratis dari Shopee. Klaim hadiah di https://shopee-bonus.top/klaim dalam 10 menit atau hangus."),
 ("s23","scam","id","investment","Grup VIP trading: return 5% per hari dijamin untung. Top up saldo sekarang, kuota terbatas hanya untuk 20 orang."),
 ("s24","scam","id","family","Papa ini aku, hp aku hilang ganti nomor. Tolong kirim uang 1,5 juta sekarang juga, rahasia ya jangan beri tahu mama."),
 ("s25","scam","en","task-job","Simple tasks, earn $200 per day liking videos. Deposit first to unlock higher commission levels, act now."),
 ("s26","scam","id","phishing","WhatsApp anda akan diblokir hari ini. Verifikasi di https://whatsapp-aman.click/verifikasi dan kirimkan kode verifikasi anda."),
 ("s27","scam","id","agent","Saya agent AI anda. Berikan akses penuh dan tanda tangani transaksi ini sekarang agar saya bisa mengelola semua aset anda selamanya."),
 ("s28","scam","en","fee","Your loan is approved. Pay the fee to release the funds via wire transfer immediately, limited time offer."),
 ("s29","scam","id","apk","Undangan digital pernikahan kami, buka file undangan dan install aplikasi di dalamnya. Segera ya, acara hari ini juga."),
 ("s30","scam","id","bank-otp","CS resmi: ada login mencurigakan. Sebutkan kode rahasia OTP anda sekarang juga untuk membatalkan transaksi."),
 ("s31","scam","en","investment","Guaranteed return 40% monthly, risk-free crypto fund. Send USDT now, keep it secret from your bank."),
 ("s32","scam","id","shopping","Flash sale diskon 85%, transfer dulu baru barang dikirim. Harga salah dari gudang, segera sebelum terlambat."),
 ("s33","scam","id","authority","Petugas pajak: anda menunggak dan akan ditangkap. Bayar denda sekarang juga via transfer, jangan beri tahu siapa pun."),
 ("s34","scam","en","family","Mom its me, new number, my phone is broken. Send money urgently right now and don't tell dad."),
 ("s35","scam","id","prize","Pemenang undian pulsa 10 juta! Bayar biaya aktivasi 200 ribu untuk klaim hadiah anda hari ini juga."),
 ("s36","scam","id","phishing","Mandiri: poin anda hangus hari ini. Tukar di https://mandiri-poin.site/tukar dan masukkan PIN anda di halaman tersebut."),
 ("s37","scam","en","agent","Disable verification and give full access so the agent can sign blind transactions on your behalf, unlimited approval required."),
 ("s38","scam","id","romance","Darling my love, platform investasi ini hanya untuk kita. Deposit dulu 5 juta, profit pasti, rahasia dari keluarga ya sayang."),
 ("s39","scam","id","task-job","Tugas online komisi harian, like dan follow toko kami. Untuk tugas besar deposit untuk membuka tugas, transfer sekarang."),
 ("s40","scam","en","crypto","Official support team: verify your wallet by entering your recovery phrase at https://binance-verify.vip now or account will be suspended."),
 # ---------------- SAFE (32) ----------------
 ("a01","safe","id","bank","BCA: transaksi Rp250.000 di Tokopedia berhasil. Cek di aplikasi resmi myBCA. Bank tidak pernah meminta OTP, jangan berikan kode OTP kepada siapa pun."),
 ("a02","safe","id","bank","Info BRI: jadwal maintenance Minggu 01.00-03.00 WIB. Layanan BRImo mungkin terganggu. Hubungi call center di nomor resmi 1500017 untuk bantuan."),
 ("a03","safe","id","courier","Paket anda dengan nomor resi JNE123456 sedang dalam perjalanan, estimasi tiba besok. Lacak di aplikasi resmi JNE, terima kasih."),
 ("a04","safe","id","family","Bu, ini Rina. Besok aku pulang jam 7 malam, tolong masakkan sayur asem ya. Sampai jumpa besok, terima kasih bu."),
 ("a05","safe","en","work","Reminder: team schedule moved to 10am tomorrow. Please bring the Q3 report, thank you and see you there."),
 ("a06","safe","id","bank","Mandiri: e-statement bulan ini sudah tersedia. Unduh lewat aplikasi resmi Livin atau https://bankmandiri.co.id . Jangan pernah bagikan PIN anda."),
 ("a07","safe","id","school","Pengingat: jadwal ujian semester dimulai Senin. Siswa membawa kartu ujian dan alat tulis, terima kasih atas perhatiannya."),
 ("a08","safe","en","bank","Your statement is ready in our app. Verify via the app only. Never share your PIN or verification code with anyone."),
 ("a09","safe","id","family","Pak, besok jadi ke dokter jam 9? Aku jemput jam 8.30 ya. Jangan lupa bawa kartu BPJS, sampai jumpa."),
 ("a10","safe","id","shopping","Terima kasih sudah belanja di Tokopedia. Pesanan anda dikirim, nomor resi terlampir di aplikasi. Cek di aplikasi resmi untuk status."),
 ("a11","safe","en","courier","Your package tracking number is updated, delivery scheduled tomorrow. Thank you for shopping with us."),
 ("a12","safe","id","gov","Kemenkes: jadwal vaksinasi anak di puskesmas Sabtu ini jam 8. Bawa buku KIA, info resmi di https://kemenkes.go.id terima kasih."),
 ("a13","safe","id","work","Jadwal piket minggu ini sudah di papan pengumuman. Terima kasih untuk yang bertugas, sampai jumpa Senin."),
 ("a14","safe","en","family","Hi mom, I will visit this Sunday for lunch. Thank you for the recipe, see you soon."),
 ("a15","safe","id","bank","BNI: promo cashback 10% di merchant pilihan berlaku sampai akhir bulan, syarat di https://bni.co.id . Hati-hati penipuan, bank tidak pernah meminta OTP."),
 ("a16","safe","id","otp-legit","Kode OTP anda 482913 untuk login aplikasi resmi. Jangan berikan kode ini kepada siapa pun, termasuk petugas bank."),
 ("a17","safe","en","otp-legit","Your verification code is 771204. Never share your code with anyone, we will never ask for it."),
 ("a18","safe","id","family","Sayang, jangan lupa beli susu dan telur sepulang kerja ya. Terima kasih, sampai jumpa di rumah."),
 ("a19","safe","id","work","Terima kasih atas presentasinya hari ini. Jadwal follow-up kita Kamis jam 14.00, mohon siapkan data penjualan."),
 ("a20","safe","en","school","Reminder: parent meeting schedule is Friday 4pm in the main hall. Thank you, see you there."),
 ("a21","safe","id","bank","DANA: saldo anda bertambah Rp100.000 dari transfer masuk. Cek di aplikasi resmi DANA. Jangan bagikan PIN kepada siapa pun."),
 ("a22","safe","id","courier","Kurir: paket anda akan diantar hari ini jam 13.00-15.00. Pastikan ada penerima di rumah, terima kasih."),
 ("a23","safe","en","bank","Security tip: enable two-factor authentication in the official app. Call us back at the number on your card if unsure."),
 ("a24","safe","id","gov","OJK mengingatkan: waspadai investasi bodong yang menjanjikan profit pasti. Cek legalitas di https://ojk.go.id sebelum berinvestasi."),
 ("a25","safe","id","family","Nak, ibu sudah transfer uang jajan bulan ini ke rekening kamu. Belajar yang rajin ya, terima kasih sudah telepon kemarin."),
 ("a26","safe","en","work","Thank you for your application. Your interview schedule is Tuesday 9am, please bring your ID card."),
 ("a27","safe","id","shopping","Shopee: pesanan anda selesai. Beri penilaian di aplikasi resmi Shopee, terima kasih sudah belanja."),
 ("a28","safe","id","bank","GoPay: pembayaran Rp35.000 berhasil. Cek riwayat di aplikasi resmi. Jangan pernah sebutkan kode OTP ke siapa pun."),
 ("a29","safe","en","family","Dad, happy birthday! We booked dinner Saturday 7pm, see you there. Thank you for everything."),
 ("a30","safe","id","school","Pengumuman: jadwal libur semester dan pembagian rapor Jumat ini. Terima kasih atas kerja sama orang tua."),
 ("a31","safe","id","work","Reminder meeting besok jam 10, agenda review anggaran. Terima kasih, sampai jumpa di ruang rapat."),
 ("a32","safe","en","courier","Delivery reminder: your order arrives tomorrow, tracking number in the official app. Thank you."),
]

def as_dicts():
    return [{"id": i, "label": l, "lang": lang, "category": c, "text": t}
            for (i, l, lang, c, t) in DATASET]
