"""Jana src/05-kit-ai-guru.html: Kit AI Guru (40 prompt Claude siap guna)."""
import html, re
from pathlib import Path

SEC = [
 ("A", "Data, Markah & PBD", "M2", "Untuk fail markah, analisis peperiksaan, PBD dan intervensi. Muat naik fail Excel / CSV terus ke Claude. Gunakan ID murid sahaja.", [
  ("Bersihkan & tanpa-namakan data", "10 min → 1 min",
   "Fail dilampirkan ialah senarai markah [nama peperiksaan] kelas [kelas]. Gantikan lajur nama dengan ID murid berformat [2C-01, 2C-02...], buang lajur No. KP dan maklumat peribadi lain. Beri saya (1) fail baharu tanpa nama untuk dimuat turun dan (2) jadual padanan ID ↔ baris asal supaya saya simpan sendiri.",
   "Lebih selamat: buang nama dalam Excel dahulu, kemudian baru muat naik."),
  ("Analisis markah satu kelas", "1 jam → 5 min",
   "Anda penganalisis data sekolah. Analisis markah [subjek] [kelas] dalam fail dilampirkan. Beri: purata, median, markah tertinggi & terendah, % lulus (lulus ≥ [40]), taburan gred ikut skala [A 80–100, B 65–79, C 50–64, D 40–49, E 0–39] dan 3 graf. Tunjukkan cara kiraan supaya saya boleh semak.", ""),
  ("Laporan postmortem penuh", "4–6 jam → 25 min",
   "Sediakan laporan postmortem [peperiksaan] [subjek] [tingkatan] untuk [bil.] kelas. Data: markah setiap kelas (dilampirkan), TOV [nilai], OTR [nilai], ETR [nilai]. Format: jadual ringkasan setiap kelas (calon, purata, % lulus, beza OTR, bil. A, bil. gagal), 3 graf, 5 dapatan utama dan 3 cadangan intervensi. Bahasa Melayu formal, maksimum 1 muka surat.",
   "Lihat Contoh Hasil Bengkel, muka 4 dalam Contoh Hasil Bengkel."),
  ("Analisis item & topik lemah", "2 jam → 10 min",
   "Fail dilampirkan mengandungi markah setiap soalan untuk [bil.] murid dan peta soalan ↔ topik. Kira % jawapan betul bagi setiap soalan dan setiap topik. Senaraikan 3 topik paling lemah, soalan yang paling ramai salah, dan kemungkinan punca salah faham. Beri graf bar mendatar dengan garis sasaran [60%].", ""),
  ("Murid perlu bimbingan + pelan intervensi", "1 jam → 10 min",
   "Daripada data dilampirkan, senaraikan ID murid yang mendapat [di bawah 40 / gred E] dan murid 'sempadan' ([35–39]). Kumpulkan mereka mengikut topik lemah yang sama. Cadangkan pelan intervensi 4 minggu: aktiviti setiap minggu, kekerapan, guru bertanggungjawab [nama jawatan] dan cara ukur kemajuan.", ""),
  ("Ringkasan Tahap Penguasaan (TP) PBD", "2 jam → 10 min",
   "Fail dilampirkan ialah rekod TP PBD [subjek] [kelas] untuk [bil.] standard pembelajaran. Kira bilangan dan % murid bagi TP1 hingga TP6 untuk setiap standard dan keseluruhan. Kenal pasti standard dengan paling ramai murid TP1–TP2. Beri jadual dan 1 graf bertindan. Tambah 3 cadangan tindakan guru.", ""),
  ("Templat Sheets dengan formula", "Sekali buat, guna setiap peperiksaan",
   "Bina templat Google Sheets untuk analisis peperiksaan: lajur ID murid, kelas, markah. Beri formula untuk gred automatik ikut skala [skala sekolah], purata kelas, % lulus, bilangan setiap gred dan senarai murid perlu bimbingan. Terangkan di sel mana setiap formula diletakkan, langkah demi langkah.",
   "Templat ini dipakai semula; Claude hanya diperlukan sekali."),
  ("Banding prestasi antara peperiksaan", "1 jam → 10 min",
   "Bandingkan markah [ujian 1] dan [ujian 2] bagi murid yang sama (ID dalam kedua-dua fail). Kira perubahan purata setiap kelas, bilangan murid naik / turun gred, dan 10 murid dengan peningkatan terbesar serta 10 dengan penurunan terbesar (ID sahaja). Beri 1 graf garis purata kelas dan rumusan 5 poin.", ""),
 ]),
 ("B", "Laporan, OPR, Minit & Surat", "M3", "Untuk dokumentasi program dan mesyuarat. Berikan nota kasar, tentatif atau gambar; Claude susun ikut format sekolah.", [
  ("One Page Report (OPR)", "1 jam → 10 min",
   "Anda setiausaha program sekolah. Sediakan One Page Report bagi program [nama program] berdasarkan nota dan gambar dilampirkan. Format: nama program, tarikh, tempat, sasaran, objektif (3), ringkasan aktiviti, impak (dengan angka jika ada), kekuatan, penambahbaikan, 4 kapsyen gambar, ruang 'disediakan oleh' dan 'disahkan oleh'. Maksimum 1 muka surat, Bahasa Melayu formal.",
   "Simpan format OPR sekolah dalam Projek 'Pejabat Guru' (muka 3)."),
  ("Kertas kerja program", "2–3 jam → 20 min",
   "Sediakan kertas kerja program [nama program] untuk [sasaran, bilangan peserta] pada [tarikh] di [tempat]. Kandungan: latar belakang, rasional, objektif, tentatif, senarai AJK (jawatan sahaja), anggaran perbelanjaan dalam jadual (jumlah tidak melebihi RM[bajet]), pengukuran impak dan penutup. Gaya bahasa kertas kerja sekolah.", ""),
  ("Minit mesyuarat daripada nota kasar", "1–2 jam → 10 min",
   "Tukarkan nota kasar mesyuarat dilampirkan kepada minit rasmi Mesyuarat [nama] Bil. [x/tahun]. Format: maklumat mesyuarat, kehadiran, dan jadual 3 lajur (bil., perkara & perbincangan, keputusan / tindakan). Akhiri dengan jadual ringkasan tindakan (tindakan, pegawai, tarikh akhir). Jangan tambah maklumat yang tiada dalam nota; tandakan [?] jika tidak jelas.",
   "Lihat Contoh Hasil Bengkel, muka 5."),
  ("Minit daripada transkrip mesyuarat", "2 jam → 10 min",
   "Berikut transkrip mesyuarat [nama] (ditampal di bawah). Ringkaskan kepada minit rasmi: keputusan sahaja, bukan perbualan penuh. Untuk setiap agenda nyatakan keputusan, tindakan, pegawai dan tarikh akhir. Senaraikan juga perkara yang belum diputuskan untuk mesyuarat akan datang.", ""),
  ("Laporan akhir program", "3 jam → 20 min",
   "Sediakan laporan akhir program [nama program] menggunakan kertas kerja asal, OPR dan data penilaian peserta (dilampirkan). Bandingkan objektif dengan pencapaian sebenar dalam jadual, ringkaskan maklum balas peserta (5 tema utama), perbelanjaan sebenar berbanding bajet, dan 5 cadangan penambahbaikan.", ""),
  ("Surat rasmi sekolah", "30 min → 5 min",
   "Tulis surat rasmi daripada [jawatan] [nama sekolah] kepada [penerima] tentang [tujuan]. Sertakan rujukan [no. rujukan], tarikh, perkara dalam huruf besar, 3–4 perenggan bernombor dan penutup rasmi. Nada sopan dan ringkas, Bahasa Melayu baku.", ""),
  ("Ringkaskan pekeliling / dokumen panjang", "45 min → 5 min",
   "Ringkaskan dokumen dilampirkan untuk guru [peranan]. Beri: 5 perkara utama, apa yang perlu guru buat dan bila (jadual tindakan + tarikh), serta perkara yang berubah berbanding amalan sebelum ini. Petik nombor halaman bagi setiap perkara supaya saya boleh semak.", ""),
  ("Laporan tahunan panitia / unit", "1 hari → 1 jam",
   "Sediakan draf laporan tahunan [panitia / unit] [tahun] daripada minit mesyuarat, OPR program dan data peperiksaan dilampirkan. Struktur: pengenalan, pencapaian akademik (jadual + 2 graf), program dilaksanakan (jadual), kekuatan, isu dan cabaran, pelan tahun hadapan. Maksimum [6] muka surat.", ""),
 ]),
 ("C", "Bahan PdP, RPH, Soalan & JSU", "M4", "Untuk perancangan pengajaran dan pentaksiran. Sentiasa nyatakan tingkatan, topik, aras murid dan masa.", [
  ("RPH ikut format sekolah", "45 min → 10 min",
   "Anda guru [subjek] KSSM berpengalaman. Sediakan RPH [masa] minit untuk [kelas], aras [rendah / sederhana / tinggi], topik [topik]. Ikut format: SK, SP, objektif boleh diukur, kriteria kejayaan, set induksi, 3 langkah aktiviti berpusatkan murid, penutup, BBM, KBAT/i-Think, EMK dan pentaksiran. Rujuk DSKP [subjek] [tingkatan]. 1 muka surat.",
   "Lihat Contoh Hasil Bengkel, muka 7. Semak kod SK/SP dengan DSKP."),
  ("Lembaran kerja 3 aras", "1 jam → 10 min",
   "Bina lembaran kerja topik [topik] untuk [tingkatan] dalam 3 versi: Asas (murid lemah, bahasa mudah, ada contoh jawapan), Sederhana, dan Cabaran (KBAT). Setiap versi 5 soalan, muat 1 muka A4, beri skema jawapan berasingan.", ""),
  ("Soalan objektif + skema", "1 jam → 10 min",
   "Bina [10] soalan objektif aneka pilihan (A–D) topik [topik], [tingkatan], ikut nisbah aras [rendah 50% : sederhana 30% : tinggi 20%]. Labelkan aras setiap soalan. Semua pilihan jawapan munasabah (tiada pilihan mengarut). Beri skema jawapan dan sebab jawapan betul bagi setiap soalan.", ""),
  ("Soalan KBAT + skema pemarkahan", "1 jam → 10 min",
   "Bina [3] soalan KBAT (menganalisis, menilai, mencipta) topik [topik] dengan rangsangan pendek (petikan, jadual atau situasi). Bagi setiap soalan beri skema pemarkahan terperinci: idea yang diterima, pecahan markah, dan contoh jawapan murid cemerlang.", ""),
  ("Jadual Spesifikasi Ujian (JSU)", "1 jam → 5 min",
   "Bina JSU untuk ujian [subjek] [tingkatan], [jumlah] markah, [masa] minit, meliputi topik [senarai topik]. Agihkan soalan ikut aras [R:S:T = 30:40:30]. Beri jadual topik × aras dengan bilangan soalan dan markah, kemudian semak jumlah tepat [jumlah] markah.",
   "Lihat Contoh Hasil Bengkel, muka 8."),
  ("Rubrik PBD TP1–TP6", "1 jam → 10 min",
   "Bina rubrik pentaksiran untuk tugasan [tugasan] [subjek] [tingkatan] berdasarkan standard pembelajaran [SP]. Huraikan tingkah laku murid yang jelas bagi TP1 hingga TP6, dalam jadual, ayat ringkas dan boleh diperhatikan. Tambah 1 contoh bukti bagi setiap TP.", ""),
  ("Aktiviti PAK21 / permainan", "30 min → 5 min",
   "Cadangkan 3 aktiviti PAK21 untuk topik [topik], kelas [bil.] murid, [masa] minit, ruang [kelas biasa / makmal]. Untuk setiap aktiviti: nama, bahan, langkah demi langkah, peranan guru, cara menilai. Sekurang-kurangnya satu aktiviti tanpa peranti.", ""),
  ("Nota ringkas & peta minda", "1 jam → 10 min",
   "Ringkaskan topik [topik] [tingkatan] kepada nota 1 muka untuk ulang kaji: 8–10 isi utama, 5 istilah penting dengan maksud, 3 kesilapan biasa murid, dan peta minda (i-Think [jenis peta]) dalam bentuk Artifact yang boleh dicetak.", ""),
 ]),
 ("D", "Visual: Poster, Infografik & Slaid", "M5", "Gunakan ciri Artifacts dalam Claude untuk reka bentuk yang boleh dilihat terus, dicetak atau dimuat turun.", [
  ("Poster program", "1 jam → 10 min",
   "Reka poster A4 menegak sebagai Artifact untuk program [nama program]. Maklumat: tarikh [tarikh], masa [masa], tempat [tempat], sasaran [sasaran], 4 aktiviti utama dan cara daftar. Gaya [elegan / ceria / tradisional], warna utama [warna]. Tajuk besar, mudah dibaca dari 3 meter, tiada teks terlalu kecil.",
   "Lihat Contoh Hasil Bengkel, muka 9. Minta 'versi lain' jika mahu pilihan."),
  ("Infografik daripada data", "1 jam → 10 min",
   "Daripada laporan / data dilampirkan, reka infografik A4 sebagai Artifact untuk papan kenyataan. Tunjuk 3 angka utama dengan saiz besar, 1 graf perbandingan kelas, topik paling lemah, dan pelan tindakan 4 langkah. Gunakan maksimum 2 warna utama dan banyak ruang kosong.",
   "Lihat Contoh Hasil Bengkel, muka 10."),
  ("Slaid pembentangan", "2 jam → 15 min",
   "Sediakan [8] slaid untuk membentang [tajuk] kepada [audiens] dalam [masa] minit. Setiap slaid: 1 mesej utama sebagai tajuk, maksimum 4 poin pendek, cadangan visual atau graf. Tambah nota penyampai untuk setiap slaid. Buat sebagai Artifact slaid yang boleh dipaparkan.", "Lihat Contoh Hasil Bengkel, muka 11 (6 slaid Analisis PPT)."),
  ("Sijil penghargaan", "30 min → 5 min",
   "Reka sijil penghargaan A4 melintang sebagai Artifact untuk [program]. Ruang: nama penerima, sebab penghargaan, tarikh, 2 tandatangan ([jawatan 1], [jawatan 2]). Gaya rasmi dengan bingkai [warna]. Beri versi yang mudah saya ubah nama penerima.", ""),
  ("Hebahan WhatsApp & media sosial", "20 min → 3 min",
   "Tulis 3 versi hebahan program [nama program] untuk kumpulan WhatsApp ibu bapa: pendek (3 baris), sederhana dan lengkap. Nada mesra tetapi profesional, emoji secara sederhana, maklumat penting (tarikh, masa, tempat, pautan [pautan]) dalam baris berasingan.", ""),
  ("Bahan papan kenyataan kelas", "1 jam → 10 min",
   "Reka 4 kad papan kenyataan kelas sebagai Artifact untuk [tema, contoh: peraturan kelas / kata hikmat / istilah minggu ini] bagi murid [tingkatan]. Saiz A5 setiap kad, ayat ringkas, ilustrasi ikon ringkas, sesuai dicetak warna atau hitam putih.", ""),
 ]),
 ("E", "Komunikasi & Pentadbiran", "M3", "Untuk kerja harian yang memakan masa: mesej ibu bapa, komen prestasi, ucapan dan jadual.", [
  ("Mesej kepada ibu bapa", "20 min → 3 min",
   "Tulis mesej WhatsApp kepada ibu bapa murid [kelas] tentang [perkara]. Nada hormat dan positif, 5–7 baris, nyatakan apa yang ibu bapa perlu buat dan sebelum bila. Sediakan juga versi Bahasa Inggeris.", ""),
  ("Komen prestasi murid", "2 jam → 15 min",
   "Bina 3 komen prestasi untuk setiap kategori berikut: cemerlang, baik, sederhana, perlu bimbingan, bagi subjek [subjek]. Setiap komen 2 ayat: 1 kekuatan dan 1 langkah penambahbaikan yang spesifik. Elakkan ayat yang sama berulang. (Jangan masukkan nama murid; saya padankan sendiri.)", ""),
  ("Teks ucapan majlis", "1 jam → 10 min",
   "Tulis teks ucapan [jawatan] untuk [majlis] selama [3] minit. Struktur: salam dan penghargaan (senaraikan [tetamu]), 3 mesej utama tentang [tema], penutup bersemangat. Bahasa Melayu formal tetapi mesra, boleh dibaca dengan lancar.", ""),
  ("Balas e-mel / aduan secara profesional", "30 min → 5 min",
   "Bantu saya membalas e-mel / mesej berikut (ditampal di bawah) daripada [ibu bapa / pihak luar]. Nada tenang, empati dan profesional. Akui kebimbangan mereka, jelaskan fakta [fakta], nyatakan langkah seterusnya. Jangan buat janji yang di luar kuasa guru.", ""),
  ("Jadual & takwim program", "1 jam → 10 min",
   "Susun takwim [aktiviti / program] untuk [tempoh] dengan [bil.] aktiviti, mengelakkan [cuti, peperiksaan, tarikh dilampirkan]. Beri jadual mingguan: tarikh, aktiviti, guru bertanggungjawab (jawatan), catatan. Tandakan pertembungan jika ada.", ""),
  ("Soal selidik Google Form", "1 jam → 10 min",
   "Bina soal selidik untuk menilai [program] dalam kalangan [responden]. 10 soalan: 6 skala 1–5, 2 pilihan, 2 terbuka. Soalan ringkas dan neutral (tidak memimpin). Beri dalam format yang mudah saya salin ke Google Form, dan cadangkan cara analisis hasilnya dengan Claude.", ""),
 ]),
 ("F", "Semak, Selamat & Perbaiki", "M6", "Gunakan sebelum dokumen dihantar. AI boleh tersilap dengan yakin; guru penyemak akhir.", [
  ("Semak fakta draf", "Wajib sebelum edar",
   "Senaraikan setiap fakta, tarikh, nama dan angka dalam draf di atas dalam jadual: kenyataan, tahap keyakinan anda (tinggi / sederhana / rendah), dan sumber yang patut saya semak (buku teks, DSKP, pekeliling). Tandakan mana-mana yang anda tidak pasti.",
   "Lihat Contoh Hasil Bengkel, muka 12 (AI tersilap '6 Syahbandar', guru betulkan kepada 4)."),
  ("Semak kiraan", "Wajib untuk data",
   "Semak semula semua kiraan dalam laporan tadi. Untuk 3 kiraan utama (purata, % lulus, bilangan gred), tunjukkan langkah kiraan dan formula Sheets yang setara supaya saya boleh sahkan dengan fail asal.", ""),
  ("Semak bahasa & nada", "15 min → 2 min",
   "Semak dokumen dilampirkan untuk ejaan, tatabahasa Bahasa Melayu baku dan nada dokumen rasmi sekolah. Tunjukkan pembetulan dalam jadual (asal → cadangan → sebab), kemudian beri versi akhir yang bersih.", ""),
  ("Permudah untuk murid / ibu bapa", "30 min → 3 min",
   "Tulis semula teks di atas untuk [murid tingkatan x / ibu bapa] : ayat pendek, perkataan mudah, kekalkan semua fakta penting. Tambah 3 soalan semakan kefahaman di hujung (untuk murid sahaja).", ""),
 ]),
]

FOLLOW = [
 ("Tanya saya 3 soalan dahulu sebelum mula.", "Bila tugas besar dan maklumat belum cukup."),
 ("Tunjukkan cara kiraan supaya saya boleh semak.", "Setiap kali melibatkan data."),
 ("Ringkaskan kepada separuh, kekalkan isi penting.", "OPR, minit, laporan terlalu panjang."),
 ("Jadikan lebih formal / lebih mesra.", "Laraskan nada untuk pembaca berbeza."),
 ("Beri dalam jadual.", "Bila banyak maklumat berulang."),
 ("Beri 3 versi berbeza, saya pilih.", "Tajuk, poster, ayat hebahan."),
 ("Apa yang mungkin salah dalam jawapan anda?", "Minta Claude semak kerja sendiri."),
 ("Ikut format dalam fail dilampirkan.", "Pastikan hasil ikut templat sekolah."),
 ("Tulis semula untuk murid aras rendah.", "Bahan beraras."),
 ("Teruskan dari soalan 6.", "Bila jawapan terpotong."),
 ("Jadikan Artifact yang boleh dicetak A4.", "Poster, infografik, lembaran."),
 ("Simpan gaya ini; guna untuk semua seterusnya.", "Dalam Projek, untuk konsistensi."),
]

PH = re.compile(r"\[([^\]]+)\]")

def prompt_html(t):
    t = html.escape(t)
    return PH.sub(lambda m: f'<span class="ph">[{m.group(1)}]</span>', t)

blocks = []
n = 0
for code, title, mod, desc, items in SEC:
    blocks.append(f'<div class="blk sech"><div class="sc">{code}</div><div><h2>{title}</h2><p>{desc}</p></div><span class="mod">Modul {mod}</span></div>')
    for i, (t, save, p, tip) in enumerate(items, 1):
        n += 1
        tipx = f'<div class="tip"><b style="color:var(--gold-d)">Tip:</b> {html.escape(tip)}</div>' if tip else ""
        blocks.append(f'''<div class="blk card"><div class="ch"><b class="id">{code}{i}</b><h3>{html.escape(t)}</h3><span class="sv">⏱ {html.escape(save)}</span></div>
<div class="pr">{prompt_html(p)}</div>{tipx}</div>''')
TOTAL = n

follow = "".join(f'<div><b>"{html.escape(a)}"</b><span>{html.escape(b)}</span></div>' for a, b in FOLLOW)

page_html = f'''<!DOCTYPE html>
<html lang="ms"><head><meta charset="utf-8">
<title>Kit AI Guru | Salam AI Academy</title>
<link rel="stylesheet" href="style.css">
<style>
.page.flowp {{ padding-bottom: 20mm; }}
.sech {{ display: flex; gap: 4mm; align-items: center; background: var(--black); color: #EDEAE3; border-radius: 3mm; padding: 4mm 5mm; margin: 0 0 3.5mm; }}
.sech .sc {{ flex: none; width: 13mm; height: 13mm; border-radius: 2.5mm; background: var(--gold); color: var(--black); font-weight: 900; font-size: 20pt; display: grid; place-items: center; }}
.sech h2 {{ margin: 0; color: #fff; font-size: 14pt; }}
.sech p {{ margin: .8mm 0 0; color: #BDB7AA; font-size: 8.6pt; line-height: 1.4; }}
.sech .mod {{ margin-left: auto; flex: none; font-size: 8pt; font-weight: 700; color: var(--gold); border: 1px solid var(--gold); border-radius: 99px; padding: .6mm 3mm; }}
.card {{ border: 1px solid var(--line); border-radius: 2.5mm; padding: 3mm 4mm 3.2mm; margin-bottom: 3mm; break-inside: avoid; }}
.ch {{ display: flex; align-items: center; gap: 2.5mm; margin-bottom: 2mm; }}
.ch .id {{ background: var(--gold-xl); border: 1px solid #EBD7A0; color: var(--gold-d); font-size: 8.4pt; padding: .3mm 2mm; border-radius: 1.2mm; }}
.ch h3 {{ margin: 0; font-size: 10.6pt; }}
.ch .sv {{ margin-left: auto; font-size: 7.8pt; color: var(--muted); white-space: nowrap; }}
.pr {{ background: #15130F; color: #EDEAE3; border-radius: 2mm; border-left: 3px solid var(--gold); padding: 2.6mm 3.4mm; font-family: "DejaVu Sans Mono", monospace; font-size: 7.9pt; line-height: 1.55; }}
.ph {{ color: var(--gold); }}
.tip {{ font-size: 8pt; color: var(--muted); margin-top: 1.6mm; }}
.how {{ display: grid; grid-template-columns: repeat(3,1fr); gap: 3.5mm; margin: 3mm 0; }}
.how div {{ border: 1px solid var(--line); border-radius: 3mm; padding: 4mm; font-size: 9pt; line-height: 1.45; }}
.how b.n {{ display: block; font-size: 22pt; color: var(--gold-d); line-height: 1; margin-bottom: 1.5mm; }}
.how h4 {{ font-size: 10.5pt; margin-bottom: 1mm; }}
.pakar {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 2.4mm; margin: 2mm 0 3mm; }}
.pakar div {{ border: 1px solid var(--line); border-radius: 2.5mm; padding: 3mm; font-size: 8.6pt; line-height: 1.4; }}
.pakar b {{ display: block; font-size: 20pt; color: var(--gold-d); line-height: 1; margin-bottom: 1mm; }}
.pakar i {{ font-style: normal; font-weight: 700; display: block; margin-bottom: 1mm; }}
.idx {{ display: grid; grid-template-columns: repeat(3,1fr); gap: 3mm; margin-top: 2mm; }}
.idx div {{ border-left: 3px solid var(--gold); padding: 1mm 0 1mm 3mm; font-size: 9pt; }}
.idx b {{ display: block; font-size: 10pt; }}
.fol {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2.5mm 5mm; }}
.fol div {{ border: 1px solid var(--line); border-radius: 2mm; padding: 2.6mm 3.2mm; font-size: 9pt; }}
.fol b {{ display: block; }} .fol span {{ font-size: 8.2pt; color: var(--muted); }}
.log td {{ height: 9.5mm; }}
.cb {{ display: grid; grid-template-columns: 1fr 1fr; gap: 1.6mm 5mm; font-size: 9pt; }}
.cb div {{ display: flex; gap: 2mm; }} .cb div::before {{ content: ""; flex: none; width: 3.4mm; height: 3.4mm; border: 1.3px solid var(--gold-d); border-radius: .8mm; margin-top: .6mm; }}
#flow {{ display: none; }}
.notes {{ border: 1px dashed #D8CFB8; border-radius: 2.5mm; padding: 3mm 4mm; background: repeating-linear-gradient(180deg, transparent 0 8.5mm, #ECE6D6 8.5mm calc(8.5mm + 1px)); background-position: 0 9mm; }}
.notes b {{ font-size: 9.5pt; display: block; }} .notes span {{ font-size: 8pt; color: var(--muted); }}
</style></head>
<body data-doc="Kit AI Guru · {TOTAL} Prompt Claude">

<section class="page dcover">
  <img class="logo" src="../assets/logo_t.png">
  <div class="t">
    <div class="eyebrow">Kit AI Guru · Edisi 1.0</div>
    <h1><em>{TOTAL} Prompt Claude</em><br>Siap Guna untuk Guru</h1>
    <p class="s">Data & PBD · Laporan, OPR & minit · RPH, soalan & JSU<br>Poster & infografik · Komunikasi · Semak & selamat</p>
  </div>
  <div class="meta">
    <div>Alat<b>Claude (versi percuma)</b></div>
    <div>Format<b>Formula PAKAR</b></div>
    <div>Untuk<b>Peserta bengkel</b></div>
  </div>
  <div class="bar"></div>
</section>

<section class="page">
  <h1>Cara guna kit ini</h1>
  <p class="muted" style="margin-top:2mm">Setiap prompt boleh disalin terus ke Claude. Tukar teks dalam <span style="color:var(--gold-d); font-weight:700">[kurungan emas]</span> dengan maklumat anda. Lebih tepat maklumat, lebih siap hasilnya.</p>
  <div class="how">
    <div><b class="n">1</b><h4>Daftar Claude</h4>Buka <b>claude.ai</b>, daftar dengan e-mel. Versi percuma cukup untuk semua prompt dalam kit ini. Ada had mesej setiap 5 jam dan mingguan, jadi gabungkan arahan dalam satu mesej.</div>
    <div><b class="n">2</b><h4>Bina Projek "Pejabat Guru"</h4>Simpan arahan tetap dan templat sekolah dalam satu Projek (muka 3). Semua sembang dalam projek itu terus ikut format sekolah anda.</div>
    <div><b class="n">3</b><h4>Salin, isi, semak</h4>Salin prompt, isi [kurungan], lampirkan fail jika perlu. Baca hasil, semak fakta dan kiraan (bahagian F), baru guna atau edar.</div>
  </div>
  <h2><span class="n">P</span> Formula PAKAR: asas semua prompt</h2>
  <div class="pakar">
    <div><b>P</b><i>Peranan</i>Siapa AI patut jadi. "Anda penganalisis data sekolah…"</div>
    <div><b>A</b><i>Arahan</i>Satu tugas jelas. "Sediakan laporan postmortem…"</div>
    <div><b>K</b><i>Konteks</i>Tingkatan, subjek, aras murid, data.</div>
    <div><b>A</b><i>Acuan</i>Format hasil: jadual, 5 poin, 1 muka.</div>
    <div><b>R</b><i>Rujukan & had</i>DSKP, format sekolah, panjang, larangan.</div>
  </div>
  <h2><span class="n">!</span> 5 peraturan emas</h2>
  <ol>
    <li><b>Tiada nama, No. KP atau gambar murid</b> dalam data yang dimuat naik. Guna ID murid.</li>
    <li><b>Semak setiap fakta dan kiraan</b> sebelum dokumen keluar. AI boleh tersilap dengan yakin.</li>
    <li><b>Satu mesej, arahan lengkap.</b> Jimat had mesej versi percuma.</li>
    <li><b>Lampirkan contoh format sekolah</b> supaya hasil terus ikut templat.</li>
    <li><b>Guru bertanggungjawab</b> atas dokumen akhir. AI menyediakan draf.</li>
  </ol>
  <h2><span class="n">≡</span> Kandungan</h2>
  <div class="idx">
    <div><b>A · Data, Markah & PBD</b>8 prompt · Modul M2</div>
    <div><b>B · Laporan, OPR & Minit</b>8 prompt · Modul M3</div>
    <div><b>C · RPH, Soalan & JSU</b>8 prompt · Modul M4</div>
    <div><b>D · Poster, Infografik & Slaid</b>6 prompt · Modul M5</div>
    <div><b>E · Komunikasi & Pentadbiran</b>6 prompt</div>
    <div><b>F · Semak & Selamat</b>4 prompt · Modul M6</div>
  </div>
</section>

<section class="page">
  <h1>Projek "Pejabat Guru"</h1>
  <p class="muted" style="margin-top:2mm">Projek dalam Claude menyimpan arahan dan fail rujukan yang dibaca dalam setiap sembang. Versi percuma membenarkan sehingga 5 Projek. Bina sekali, guna sepanjang tahun.</p>
  <h2><span class="n">1</span> Cara bina (5 minit)</h2>
  <ol>
    <li>Di claude.ai, pilih <b>Projects → Create project</b>. Namakan "Pejabat Guru".</li>
    <li>Salin <b>arahan projek</b> di bawah ke ruang <i>Instructions</i>. Isi [kurungan].</li>
    <li>Muat naik fail rujukan ke <i>Project knowledge</i> (senarai di bawah).</li>
    <li>Mulakan sembang baharu dalam projek setiap kali ada tugas.</li>
  </ol>
  <h2><span class="n">2</span> Arahan projek (salin & isi)</h2>
  <div class="pr" style="font-size:8.4pt">Anda pembantu pentadbiran dan akademik untuk saya, <span class="ph">[jawatan, contoh: guru Sejarah & setiausaha panitia]</span> di <span class="ph">[jenis sekolah, contoh: SMK luar bandar]</span>. Saya mengajar <span class="ph">[subjek & tingkatan]</span>.<br><br>
Peraturan tetap:<br>
1. Tulis dalam Bahasa Melayu baku dan formal kecuali saya minta lain.<br>
2. Ikut format dalam fail projek untuk OPR, minit mesyuarat, RPH dan surat.<br>
3. Untuk data: tunjukkan cara kiraan; jangan teka nilai yang tiada.<br>
4. Jika maklumat tidak cukup, tanya saya maksimum 3 soalan dahulu.<br>
5. Jangan masukkan nama murid; guna ID yang saya beri.<br>
6. Tandakan [?] pada fakta yang anda tidak pasti supaya saya semak.<br>
7. Skala gred sekolah: <span class="ph">[A 80–100, B 65–79, C 50–64, D 40–49, E 0–39]</span>.</div>
  <h2><span class="n">3</span> Fail rujukan yang disyorkan</h2>
  <div class="cb">
    <div>Templat OPR sekolah (satu contoh lengkap)</div>
    <div>Contoh minit mesyuarat yang telah diluluskan</div>
    <div>Format RPH sekolah</div>
    <div>DSKP subjek yang diajar (PDF)</div>
    <div>Kepala surat & format surat rasmi</div>
    <div>Takwim sekolah tahun semasa</div>
  </div>
  <div class="box dark" style="margin-top:6mm; font-size:9.4pt"><b>Tip:</b> jangan muat naik dokumen sulit atau data murid ke Project knowledge. Simpan hanya templat dan dokumen umum. Data dimuat naik dalam sembang, selepas dibuang nama.</div>
</section>

<div id="flow">{"".join(blocks)}</div>
<div id="tail">
<section class="page">
  <h1>Ayat susulan yang menjimatkan masa</h1>
  <p class="muted" style="margin-top:2mm">Hasil pertama jarang sempurna. Daripada menulis semula prompt, sambung dengan satu ayat ini.</p>
  <div class="fol" style="margin-top:4mm">{follow}</div>
  <h2><span class="n">✓</span> Senarai semak sebelum dokumen keluar</h2>
  <div class="cb">
    <div>Tiada nama, No. KP, alamat atau gambar murid</div>
    <div>Fakta disemak dengan buku teks / DSKP</div>
    <div>Kiraan disemak rawak dengan Sheets / Excel</div>
    <div>Nada & bahasa sesuai dokumen rasmi</div>
    <div>Tiada maklumat sulit sekolah</div>
    <div>Dokumen dibaca penuh oleh guru</div>
    <div>Ikut format & dasar sekolah</div>
    <div>Guru bertanggungjawab penuh</div>
  </div>
</section>
<section class="page">
  <h1>Log jimat masa saya</h1>
  <p class="muted" style="margin-top:2mm">Catat setiap tugas yang anda siapkan dengan Claude dalam 30 hari selepas bengkel. Kongsi dalam kumpulan sokongan WhatsApp: data ini membantu sekolah melihat impak sebenar.</p>
  <table class="log" style="margin-top:4mm">
    <tr><th style="width:24mm">Tarikh</th><th>Tugas</th><th style="width:20mm">Prompt</th><th style="width:24mm">Masa biasa</th><th style="width:24mm">Dengan Claude</th><th style="width:20mm">Jimat</th></tr>
    <tr><td class="muted">contoh</td><td class="muted">Laporan postmortem PPT</td><td class="muted">A3</td><td class="muted">5 jam</td><td class="muted">30 min</td><td class="muted">4.5 jam</td></tr>
    {"".join("<tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(13))}
    <tr class="hl"><td colspan="5"><b>Jumlah masa dijimatkan</b></td><td></td></tr>
  </table>
  <div class="box dark" style="margin-top:6mm; font-size:9.4pt"><b>Tahap seterusnya:</b> Claude Code untuk automasi kerja berulang (contoh: jana laporan postmortem semua kelas sekali gus). Ditawarkan dalam kelas lanjutan kumpulan kecil Salam AI Academy. Memerlukan langganan Claude berbayar.</div>
</section>
</div>

<script>
// Susun blok prompt ke dalam muka A4 secara automatik
(function () {{
  const flow = document.getElementById('flow');
  const tail = document.getElementById('tail');
  const blocks = [...flow.children];
  let page = null;
  const mm = 3.7795;
  const limit = () => page.getBoundingClientRect().top + (297 - 20) * mm;
  function newPage() {{ page = document.createElement('section'); page.className = 'page flowp'; flow.parentNode.insertBefore(page, flow); }}
  newPage();
  flow.style.display = 'block';
  blocks.forEach((b, i) => {{
    // seksyen baru sentiasa mula di muka baru
    if (b.classList.contains('sech') && page.children.length) newPage();
    page.appendChild(b);
    if (b.getBoundingClientRect().bottom > limit() && page.children.length > 1) {{
      newPage(); page.appendChild(b);
    }}
  }});
  flow.remove();
  // isi ruang kosong hujung seksyen dengan kotak nota
  document.querySelectorAll('.page.flowp').forEach(pg => {{
    const lim = pg.getBoundingClientRect().top + (297 - 22) * mm;
    const last = pg.lastElementChild.getBoundingClientRect().bottom;
    const free = (lim - last) / mm;
    if (free > 35) {{
      const n = document.createElement('div'); n.className = 'notes';
      n.style.height = (free - 4) + 'mm';
      n.innerHTML = '<b>Nota saya</b><span>Prompt yang saya ubah suai, hasil terbaik, idea untuk sekolah saya</span>';
      pg.appendChild(n);
    }}
  }});
  [...tail.children].forEach(c => tail.parentNode.insertBefore(c, tail)); tail.remove();
}})();
</script>
<script src="chrome.js"></script>
</body></html>'''
Path(__file__).with_name("05-kit-ai-guru.html").write_text(page_html)
print("prompts:", TOTAL)
