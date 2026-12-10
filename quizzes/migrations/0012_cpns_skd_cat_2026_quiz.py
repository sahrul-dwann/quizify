from django.db import migrations


QUIZ_TITLE = 'CPNS SKD CAT 2026'
QUIZ_DESCRIPTION = (
    'Simulasi mandiri 100 soal CPNS SKD CAT 2026: TWK, TIU, dan TKP '
    'dalam durasi 60 menit.'
)
QUESTIONS = [
    ('Nilai dasar Pancasila yang bersifat tetap dan berlaku sepanjang masa disebut ...', ['Nilai dasar', 'Nilai instrumental', 'Nilai praksis', 'Nilai normatif'], 0),
    ('Pasal 1 ayat (1) UUD 1945 menyatakan negara Indonesia adalah negara ...', ['Republik yang berbentuk kesatuan', 'Kesatuan yang berbentuk republik', 'Federal yang berbentuk republik', 'Kesatuan yang berbentuk parlementer'], 1),
    ('Bentuk pemerintahan Indonesia menurut UUD 1945 adalah ...', ['Monarki', 'Federasi', 'Republik', 'Konfederasi'], 2),
    ('Sistem pemerintahan Indonesia adalah ...', ['Parlementer', 'Presidensial', 'Semipresidensial', 'Otoriter'], 1),
    ('Kedaulatan berada di tangan rakyat dan dilaksanakan menurut ...', ['Keputusan presiden', 'UUD', 'Peraturan daerah', 'Musyawarah menteri'], 1),
    ('Fungsi utama MPR setelah perubahan UUD 1945 adalah ...', ['Mengawasi presiden secara operasional', 'Mengubah dan menetapkan UUD', 'Menjalankan pemerintahan', 'Mengangkat kepala daerah'], 1),
    ('Hubungan kewajiban dan hak warga negara yang paling tepat adalah ...', ['Hak selalu lebih utama', 'Kewajiban diabaikan jika hak belum terpenuhi', 'Hak dan kewajiban berjalan seimbang', 'Kewajiban hanya berlaku bagi pejabat'], 2),
    ('Bhinneka Tunggal Ika merupakan semboyan yang menegaskan ...', ['Keseragaman seluruh daerah', 'Persatuan dalam keberagaman', 'Dominasi budaya tertentu', 'Pemisahan antarwilayah'], 1),
    ('NKRI adalah bentuk negara yang sesuai dengan Pancasila karena ...', ['Memusatkan kekuasaan', 'Mengutamakan satu golongan', 'Menjaga persatuan dengan prinsip keadilan', 'Menghapus identitas daerah'], 2),
    ('Contoh perilaku bela negara bagi ASN adalah ...', ['Mengutamakan kepentingan pribadi', 'Menjaga integritas dan melayani publik', 'Mengabaikan peraturan', 'Menolak penugasan lintas daerah'], 1),
    ('Semangat nasionalisme paling tepat ditunjukkan dengan ...', ['Menganggap daerah sendiri paling unggul', 'Memahami dan menghargai perbedaan untuk kepentingan bersama', 'Menolak kerja sama internasional', 'Mengutamakan konflik'], 1),
    ('Tujuan negara dalam Pembukaan UUD 1945 meliputi melindungi segenap bangsa dan ...', ['Memajukan kekayaan pejabat', 'Memajukan kesejahteraan umum', 'Menghapus adat', 'Memusatkan perdagangan'], 1),
    ('Alat pemersatu bangsa yang bersifat konstitusional adalah ...', ['UUD 1945', 'Peraturan keluarga', 'Undang-undang perusahaan', 'Keputusan pribadi'], 0),
    ('Identitas nasional Indonesia salah satunya adalah ...', ['Lambang Garuda Pancasila', 'Lambang kota tertentu', 'Mata uang daerah', 'Seragam sekolah'], 0),
    ('Warga negara berhak memperoleh pendidikan sebagaimana dijamin Pasal ...', ['27 ayat (1)', '30 ayat (1)', '31 ayat (1)', '33 ayat (3)'], 2),
    ('Sikap integritas paling tepat ditunjukkan dengan ...', ['Berperilaku jujur meski tidak diawasi', 'Memilih aman bagi kepentingan sendiri', 'Menutupi kesalahan rekan', 'Mengutamakan hubungan keluarga'], 0),
    ('Netralitas ASN berarti ASN harus ...', ['Aktif mendukung salah satu peserta pemilu', 'Tidak dipengaruhi kepentingan politik praktis', 'Mengikuti instruksi pribadi', 'Menolak melayani warga'], 1),
    ('Tindakan korupsi bertentangan dengan ...', ['Integritas dan kepentingan publik', 'Hak teknologi', 'Kebebasan pribadi', 'Otonomi daerah'], 0),
    ('Pelayanan publik yang baik harus memenuhi asas ...', ['Cepat, mudah, adil, transparan, dan akuntabel', 'Tertutup dan rahasia', 'Berat bagi kelompok tertentu', 'Berbasis hubungan pribadi'], 0),
    ('Penguatan sistem merit dalam ASN bertujuan memastikan ...', ['Penempatan berdasarkan kompetensi dan prestasi', 'Penempatan berdasarkan kedekatan', 'Pergantian jabatan setiap hari', 'Pemilihan tanpa proses'], 0),
    ('Pelanggaran kode etik ASN dapat berakibat ...', ['Sanksi sesuai ketentuan', 'Penghargaan otomatis', 'Pemulihan jabatan', 'Tidak ada konsekuensi'], 0),
    ('Hubungan pusat dan daerah dalam NKRI diatur melalui prinsip ...', ['Sentralisasi mutlak', 'Desentralisasi dan otonomi daerah', 'Penghapusan pemerintahan daerah', 'Pembagian negara'], 1),
    ('Sejarah Kebangkitan Nasional ditandai oleh lahirnya organisasi ...', ['Budi Utomo', 'ASEAN', 'PBB', 'NATO'], 0),
    ('Sumpah Pemuda menegaskan satu tanah air, satu bangsa, dan ...', ['Satu bahasa', 'Satu agama', 'Satu daerah', 'Satu suku'], 0),
    ('Makna proklamasi bagi bangsa Indonesia adalah ...', ['Awal berdirinya negara yang merdeka', 'Pengakhiran hubungan internasional', 'Pindah ibu kota', 'Penghapusan Pancasila'], 0),
    ('Demokrasi Pancasila mengutamakan ...', ['Suara mayoritas tanpa musyawarah', 'Musyawarah dan mufakat berlandaskan Pancasila', 'Pemaksaan kehendak minoritas', 'Dominasi kekuasaan'], 1),
    ('Negara hukum Indonesia berarti ...', ['Semua warga tunduk pada hukum secara adil', 'Hukum hanya untuk masyarakat biasa', 'Pejabat bebas dari hukum', 'Hukum dapat diabaikan'], 0),
    ('Pengelolaan kekayaan alam harus didasarkan pada Pasal ...', ['33 UUD 1945', '1 UUD 1945', '4 UUD 1945', '20 UUD 1945'], 0),
    ('Hak asasi manusia pada dasarnya bersifat ...', ['Universal dan melekat', 'Berbeda antarindividu', 'Diberikan hanya pejabat', 'Dapat dicabut sewaktu-waktu'], 0),
    ('Tujuan utama diplomasi Indonesia adalah ...', ['Mengejar kepentingan nasional melalui hubungan damai', 'Memprovokasi konflik', 'Mengisolasi negara lain', 'Menghapus kerja sama'], 0),
    ('Persatuan dan kesatuan dapat diperkuat melalui ...', ['Gotong royong lintas daerah', 'Eksesivisme daerah', 'Diskriminasi', 'Konflik sosial'], 0),
    ('Perilaku intoleransi dapat dicegah dengan ...', ['Menghormati hak dan keragaman', 'Melarang semua perbedaan', 'Mengutamakan satu agama', 'Membatasi komunikasi'], 0),
    ('Tindakan yang mencerminkan cinta tanah air adalah ...', ['Mencintai produk dalam negeri secara bijak', 'Menghina budaya daerah lain', 'Merusak fasilitas publik', 'Mengabaikan lingkungan'], 0),
    ('Peran generasi muda dalam menjaga NKRI adalah ...', ['Berprestasi sekaligus menjaga persatuan', 'Mengabaikan sejarah', 'Menebarkan hoaks', 'Menolak perbedaan'], 0),
    ('Ketahanan nasional dapat ditopang oleh ...', ['Solidaritas sosial dan kepatuhan hukum', 'Pembiaran korupsi', 'Polarisasi', 'Ketidakpedulian'], 0),
    ('Konsep bela negara tidak hanya militer, tetapi juga ...', ['Kontribusi positif dalam bidang profesi', 'Menolak kewajiban pajak', 'Menghindari kerja sama', 'Melanggar hukum'], 0),
    ('Pancasila sebagai ideologi terbuka berarti ...', ['Nilai dasarnya tetap dan penerapannya dinamis', 'Segala nilai dapat diubah', 'Tidak memiliki nilai dasar', 'Hanya berlaku untuk satu masa'], 0),
    ('Sumber dari segala sumber hukum di Indonesia adalah ...', ['Pancasila', 'Peraturan desa', 'Surat keputusan', 'Keputusan perusahaan'], 0),
    ('Keutuhan NKRI harus dijaga dari ancaman berupa ...', ['Radikalisme dan separatisme', 'Kerja sama internasional', 'Budaya daerah', 'Perdagangan'], 0),
    ('ASN berorientasi pada pelayanan memiliki prinsip ...', ['Mengutamakan kepentingan publik', 'Mengutamakan kepentingan atasan', 'Mengutamakan hubungan pribadi', 'Mengutamakan keuntungan pribadi'], 0),

    ('Sinonim kata "adaptif" adalah ...', ['Mampu menyesuaikan diri', 'Sulit berubah', 'Bersifat keras', 'Tidak responsif'], 0),
    ('Antonim kata "akurat" adalah ...', ['Tepat', 'Benar', 'Melenceng', 'Cermat'], 2),
    ('1, 3, 6, 10, 15, ...', ['20', '21', '18', '25'], 1),
    ('2, 6, 12, 20, 30, ...', ['40', '42', '36', '44'], 1),
    ('A, C, F, J, O, ...', ['U', 'T', 'V', 'S'], 0),
    ('Jika semua ASN harus jujur dan Budi ASN, maka ...', ['Budi harus jujur', 'Budi boleh korupsi', 'Budi bukan pejabat', 'Semua jujur adalah Budi'], 0),
    ('Jika Rina lebih tinggi dari Sari dan Sari lebih tinggi dari Tata, maka ...', ['Rina paling rendah', 'Rina lebih tinggi dari Tata', 'Tata lebih tinggi dari Rina', 'Sari paling tinggi'], 1),
    ('Dari 40 siswa, 24 mengikuti debat dan 18 mengikuti teater. Jika 10 mengikuti keduanya, siswa yang tidak mengikuti keduanya adalah ...', ['8', '6', '10', '12'], 0),
    ('Nilai 25% dari 320 adalah ...', ['80', '64', '75', '90'], 0),
    ('Hasil dari 18 × 5 − 30 adalah ...', ['60', '70', '80', '90'], 0),
    ('Jika sebuah barang Rp800.000 didiskon 15%, harga bayar adalah ...', ['Rp680.000', 'Rp700.000', 'Rp720.000', 'Rp740.000'], 0),
    ('Perbandingan laki-laki dan perempuan 3 : 5. Jika jumlah 40, jumlah laki-laki adalah ...', ['15', '16', '20', '24'], 0),
    ('Rata-rata 70, 80, dan 90 adalah ...', ['75', '80', '85', '90'], 1),
    ('Kecepatan 60 km/jam selama 2,5 jam menempuh jarak ...', ['120 km', '150 km', '180 km', '200 km'], 1),
    ('Untuk pekerjaan 12 hari oleh 8 orang, jika pekerja menjadi 16 orang selesai dalam ...', ['4 hari', '6 hari', '8 hari', '10 hari'], 1),
    ('Harga satuan 5 buku Rp75.000. Harga 8 buku adalah ...', ['Rp100.000', 'Rp120.000', 'Rp125.000', 'Rp150.000'], 1),
    ('Urutan pecahan terkecil ke terbesar adalah ...', ['1/2, 2/3, 3/4', '3/4, 2/3, 1/2', '2/3, 1/2, 3/4', '1/2, 3/4, 2/3'], 0),
    ('Akar kuadrat dari 1.225 adalah ...', ['35', '45', '25', '55'], 0),
    ('Jika 3a + 2 = 17, maka a adalah ...', ['5', '6', '4', '7'], 0),
    ('Jika x = 4 dan y = 3, nilai 2x + 3y adalah ...', ['17', '15', '16', '18'], 0),
    ('Selisih umur ayah dan anak 28 tahun. Jika ayah 40 tahun, anak berumur ...', ['12 tahun', '14 tahun', '16 tahun', '18 tahun'], 0),
    ('Keliling persegi dengan sisi 9 cm adalah ...', ['36 cm', '18 cm', '81 cm', '27 cm'], 0),
    ('Luas segitiga dengan alas 12 cm dan tinggi 8 cm adalah ...', ['48 cm²', '96 cm²', '20 cm²', '40 cm²'], 0),
    ('Jika hari ini Jumat, 10 hari lagi adalah hari ...', ['Sabtu', 'Senin', 'Selasa', 'Minggu'], 1),
    ('Pola 81, 27, 9, 3, ...', ['1', '0', '1/3', '6'], 0),
    ('Pola 4, 7, 12, 19, 28, ...', ['39', '38', '40', '41'], 0),
    ('Semua buku di rak bersampul merah. Buku ini ada di rak. Maka ...', ['Buku ini bersampul merah', 'Buku ini tanpa sampul', 'Buku ini bukan milik rak', 'Semua buku hijau'], 0),
    ('Sebagian pegawai pandai berenang. Semua yang pandai berenang sehat. Kesimpulan yang mungkin benar adalah ...', ['Sebagian pegawai sehat', 'Semua pegawai sehat', 'Tidak ada pegawai sehat', 'Semua sehat adalah pegawai'], 0),
    ('Seorang pekerja menyelesaikan 3/4 tugas dalam 6 jam. Waktu untuk seluruh tugas adalah ...', ['8 jam', '6 jam', '9 jam', '12 jam'], 0),
    ('Jika sebuah tabung mengalirkan 12 liter dalam 4 menit, debitnya adalah ...', ['3 liter/menit', '4 liter/menit', '12 liter/menit', '48 liter/menit'], 0),
    ('Kata baku yang tepat adalah ...', ['Aktivitas', 'Aktifitas', 'Aktipitas', 'Aktivytas'], 0),
    ('Kalimat efektif adalah ...', ['Demi untuk kepentingan bersama', 'Untuk kepentingan bersama', 'Biar supaya aman', 'Hendaknya agar tetap aman'], 1),
    ('Kesimpulan induktif sebaiknya didasarkan pada ...', ['Bukti dan pola yang cukup relevan', 'Asumsi tanpa bukti', 'Pendapat pribadi', 'Rumor'], 0),
    ('Dalam penalaran logis, premis yang bertentangan dengan kesimpulan menunjukkan ...', ['Kesimpulan tidak konsisten', 'Kesimpulan pasti benar', 'Tidak ada premis', 'Premis tidak relevan'], 0),
    ('Kalimat yang paling tepat adalah ...', ['Para peserta sudah tiba di tempat.', 'Peserta-peserta sudah tiba di tempat.', 'Peserta-peserta sudah sudah tiba.', 'Peserta sudah-sudah tiba.'], 0),
    ('Padanan makna "kontribusi" adalah ...', ['Sumbangan', 'Halangan', 'Keuntungan', 'Larangan'], 0),
    ('Antonim "efisien" adalah ...', ['Boros', 'Efektif', 'Cepat', 'Tepat'], 0),
    ('Pola 2, 5, 10, 17, 26, ...', ['37', '35', '34', '38'], 0),
    ('Jika semua A adalah B dan semua B adalah C, maka ...', ['Semua A adalah C', 'Semua C adalah A', 'Sebagian C bukan B', 'A tidak berhubungan C'], 0),
    ('Dalam sebuah keluarga, Andi adalah ayah Budi. Budi adalah saudara Citra. Maka Andi adalah ...', ['Ayah Citra', 'Anak Citra', 'Saudara Citra', 'Kakek Citra'], 0),

    ('Atasan memberikan tugas mendadak saat Anda sedang menyelesaikan pekerjaan penting. Tindakan terbaik adalah ...', ['Segera berhenti dan menolak tugas lama', 'Menyusun prioritas, berkomunikasi, dan menyelesaikan keduanya sesuai risiko', 'Mengabaikan tugas atasan', 'Menunda semua pekerjaan'], 1),
    ('Anda menemukan rekan melakukan pelanggaran kecil berulang. Sikap yang paling profesional adalah ...', ['Mengingatkan secara baik dan melaporkan sesuai mekanisme jika perlu', 'Membalas pelanggaran', 'Menyebarkan isu', 'Diam tanpa memeriksa fakta'], 0),
    ('Di kantor terjadi antrean panjang. Yang paling sesuai dengan pelayanan publik adalah ...', ['Melayani dengan prosedur adil dan memberi informasi jelas', 'Memilih teman terlebih dahulu', 'Menutup loket', 'Mengabaikan antrean'], 0),
    ('Anda diberi informasi rahasia oleh atasan. Tindakan tepat adalah ...', ['Menggunakan sesuai kewenangan dan menjaga kerahasiaannya', 'Menyebarkan kepada semua rekan', 'Memposting di media sosial', 'Menjual informasinya'], 0),
    ('Tim Anda gagal mencapai target. Langkah paling baik adalah ...', ['Menilai penyebab, belajar, dan memperbaiki rencana', 'Menyalahkan anggota', 'Menyembunyikan kegagalan', 'Mengundurkan diri tanpa evaluasi'], 0),
    ('Anda menerima kritik keras dari pengguna layanan. Sikap paling baik adalah ...', ['Mendengar, meminta klarifikasi, dan menawarkan solusi', 'Membalas emosi', 'Mengabaikannya', 'Melapor untuk menghukum pengguna'], 0),
    ('Ada dua rekan berselisih dalam tim. Peran Anda sebagai anggota adalah ...', ['Memfasilitasi dialog dan mencari solusi bersama', 'Memihak yang lebih dekat', 'Menyebarkan konflik', 'Mengancam salah satu pihak'], 0),
    ('Anda diminta menyelesaikan tugas baru di luar kemampuan. Pilihan terbaik adalah ...', ['Meminta arahan dan mencari dukungan untuk menyelesaikannya', 'Menolak tanpa mencoba', 'Berpura-pura mampu', 'Menyerahkan pada orang lain'], 0),
    ('Sistem digital kantor mengalami gangguan. Tindakan tepat adalah ...', ['Mengikuti prosedur darurat dan menginformasikan gangguan', 'Menggunakan sistem tanpa izin', 'Menghapus seluruh data', 'Diam tanpa laporan'], 0),
    ('Anda melihat sarana kantor rusak dan berisiko. Langkah terbaik adalah ...', ['Melaporkan dan memasang tindakan pengamanan sementara', 'Mengabaikan', 'Memperbaiki sendiri tanpa kompetensi', 'Menunggu kecelakaan terjadi'], 0),
    ('Ada tetangga yang membutuhkan bantuan administrasi saat jam kerja. Sikap profesional adalah ...', ['Melayani sesuai aturan setelah menata kewajiban kerja', 'Mengabaikan semua aturan', 'Menggunakan jabatan untuk kepentingan pribadi', 'Menggunakan waktu dinas tanpa izin'], 0),
    ('Anda mendapatkan tawaran hadiah dari mitra untuk mempercepat proses. Yang benar adalah ...', ['Menolak dan mengikuti aturan integritas', 'Menerima lalu diam', 'Meminta hadiah lebih besar', 'Menyalahi prosedur'], 0),
    ('Rekan tim menyarankan cara yang melanggar kebijakan untuk mengejar target. Sikap Anda ...', ['Menolak dan mencari alternatif yang sesuai aturan', 'Mengikuti demi target', 'Diam dan membiarkan', 'Melaporkan tanpa bukti'], 0),
    ('Anda akan melakukan perubahan proses kerja. Langkah terbaik adalah ...', ['Melakukan analisis, konsultasi, uji coba, dan evaluasi', 'Mengubah semua tanpa pemberitahuan', 'Membiarkan semua orang menebak', 'Tidak melakukan perubahan'], 0),
    ('Banyak keluhan muncul karena instruksi organisasi tidak jelas. Tindakan tepat adalah ...', ['Meminta klarifikasi tertulis dan menyusun pedoman bersama', 'Mengabaikan keluhan', 'Menyalahkan pimpinan', 'Berhenti bekerja'], 0),
    ('Anda ditugaskan memimpin rapat lintas unit. Cara paling efektif adalah ...', ['Menetapkan tujuan, agenda, pembagian peran, dan tindak lanjut', 'Membiarkan rapat berlarut tanpa hasil', 'Berbicara sepanjang waktu', 'Tidak mengundang unit terkait'], 0),
    ('Ada data hasil kerja yang tampak tidak lengkap. Langkah terbaik adalah ...', ['Memverifikasi sumber dan memperbaiki sebelum disampaikan', 'Menggunakan data tanpa cek', 'Mengarang data', 'Menyembunyikan kekurangan'], 0),
    ('Anda diberi kesempatan mengikuti pelatihan digital. Sikap paling adaptif adalah ...', ['Mengikuti dan menerapkan hasil belajar dalam pekerjaan', 'Mengabaikannya', 'Mengikuti lalu tidak praktik', 'Menolak perkembangan teknologi'], 0),
    ('Pimpinan meminta pendapat yang berbeda. Sikap profesional adalah ...', ['Memberikan pendapat jujur, relevan, dan disertai dasar', 'Selalu setuju', 'Diam meski ada risiko', 'Mengkritik secara pribadi'], 0),
    ('Anda menyadari kesalahan yang dapat berdampak pada pengguna. Tindakan paling tepat adalah ...', ['Segera memperbaiki, memberi informasi, dan memperkuat pengendalian', 'Menutupi kesalahan', 'Menunggu pengguna mengeluh', 'Menyesalkan fakta tanpa tindak lanjut'], 0),
]


def seed_cpns_skd_cat_2026(apps, schema_editor):
    database = schema_editor.connection.alias
    Quiz = apps.get_model('quizzes', 'Quiz')
    Question = apps.get_model('quizzes', 'Question')
    AnswerOption = apps.get_model('quizzes', 'AnswerOption')

    quizzes = Quiz.objects.using(database)
    quiz = quizzes.filter(title=QUIZ_TITLE).first()
    if quiz is None:
        quiz = quizzes.create(
            title=QUIZ_TITLE,
            description=QUIZ_DESCRIPTION,
            duration_minutes=60,
            is_published=True,
        )
    else:
        quiz.description = QUIZ_DESCRIPTION
        quiz.duration_minutes = 60
        quiz.is_published = True
        quiz.save(update_fields=('description', 'duration_minutes', 'is_published'))

    if Question.objects.using(database).filter(quiz_id=quiz.pk).exists():
        return

    for order, (question_text, option_texts, correct_index) in enumerate(
        QUESTIONS,
        1,
    ):
        question = Question.objects.using(database).create(
            quiz_id=quiz.pk,
            text=question_text,
            order=order,
        )
        AnswerOption.objects.using(database).bulk_create(
            [
                AnswerOption(
                    question_id=question.pk,
                    text=option_text,
                    is_correct=index == correct_index,
                )
                for index, option_text in enumerate(option_texts)
            ]
        )


class Migration(migrations.Migration):

    dependencies = [
        ('quizzes', '0011_javascript_lanjutan_quiz'),
    ]

    operations = [
        migrations.RunPython(
            seed_cpns_skd_cat_2026,
            migrations.RunPython.noop,
        ),
    ]
