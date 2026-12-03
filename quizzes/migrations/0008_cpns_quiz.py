from django.db import migrations


QUIZ_TITLE = 'CPNS'
QUIZ_DESCRIPTION = (
    '20 soal CPNS SKD tentang Pancasila, UUD 1945, sejarah, nasionalisme, '
    'bahasa Indonesia, penalaran, logika, dan numerik.'
)
QUESTIONS = [
    (
        'Sila kedua Pancasila berbunyi ...',
        [
            'Ketuhanan Yang Maha Esa',
            'Kemanusiaan yang adil dan beradab',
            'Persatuan Indonesia',
            'Keadilan sosial bagi seluruh rakyat Indonesia',
        ],
        1,
    ),
    (
        'Lembaga negara yang berwenang mengubah dan menetapkan UUD 1945 adalah ...',
        ['Presiden', 'Mahkamah Konstitusi', 'Majelis Permusyawaratan Rakyat', 'Dewan Perwakilan Rakyat'],
        2,
    ),
    (
        'Dalam tata negara Indonesia, kepala pemerintahan dijabat oleh ...',
        ['Presiden', 'Ketua DPR', 'Ketua MPR', 'Wakil Ketua DPR'],
        0,
    ),
    (
        'Undang-Undang Dasar 1945 mulai berlaku kembali melalui Dekrit Presiden pada tanggal ...',
        ['17 Agustus 1945', '5 Juli 1959', '18 Agustus 1945', '11 Maret 1966'],
        1,
    ),
    (
        'Peristiwa sejarah yang menjadi dasar lahirnya Gerakan Non-Blok adalah Konferensi ...',
        ['Asia-Afrika di Bandung', 'Meja Bundar di Den Haag', 'Malino di Sulawesi', 'Bogor 1954'],
        0,
    ),
    (
        'Makna utama semboyan Bhinneka Tunggal Ika adalah ...',
        [
            'Kekuasaan harus bersatu',
            'Berbeda-beda tetapi tetap satu',
            'Setiap daerah harus mandiri',
            'Semua suku harus disamakan',
        ],
        1,
    ),
    (
        'Di bawah ini yang merupakan pengamalan sila ketiga Pancasila adalah ...',
        [
            'Memilih agama yang diyakini',
            'Mengutamakan kepentingan pribadi',
            'Menjaga persatuan dan kesatuan bangsa',
            'Menjunjung hukum internasional',
        ],
        2,
    ),
    (
        'Hari Lahir Pancasila diperingati setiap tanggal ...',
        ['17 Agustus', '1 Juni', '28 Oktober', '10 November'],
        1,
    ),
    (
        'Pilih kata yang memiliki arti paling dekat dengan kata "adaptasi".',
        ['Penolakan', 'Penyesuaian', 'Pembiasaan', 'Perbedaan'],
        1,
    ),
    (
        'Antonim dari kata "progresif" adalah ...',
        ['Maju', 'Dinamis', 'Stagnan', 'Produktif'],
        2,
    ),
    (
        'Lengkapilah pola: 2, 4, 8, 16, ...',
        ['18', '24', '32', '64'],
        2,
    ),
    (
        'Lengkapilah pola: 3, 6, 12, 24, ...',
        ['30', '36', '48', '72'],
        2,
    ),
    (
        'Jika semua dokter adalah tenaga kesehatan dan beberapa tenaga kesehatan adalah peneliti, maka kesimpulan yang pasti benar adalah ...',
        [
            'Semua dokter adalah peneliti',
            'Beberapa dokter bisa menjadi peneliti',
            'Tidak ada dokter yang peneliti',
            'Semua peneliti adalah dokter',
        ],
        1,
    ),
    (
        'Ibu membeli 5 kg beras dengan harga Rp12.000 per kg. Berapa total yang harus dibayar?',
        ['Rp48.000', 'Rp60.000', 'Rp72.000', 'Rp75.000'],
        1,
    ),
    (
        'Nilai dari 25% dari 240 adalah ...',
        ['40', '50', '60', '80'],
        2,
    ),
    (
        'Sebuah proyek diselesaikan oleh 8 pekerja dalam 12 hari. Jika hanya 6 pekerja, pekerjaan diperkirakan selesai dalam ...',
        ['9 hari', '12 hari', '16 hari', '18 hari'],
        2,
    ),
    (
        'A berlari lebih cepat daripada B, tetapi lebih lambat daripada C. Urutan dari yang tercepat adalah ...',
        ['A, B, C', 'C, A, B', 'B, A, C', 'C, B, A'],
        1,
    ),
    (
        'Pilih bentuk kata baku yang benar.',
        ['Aktipitas', 'Aktivitas', 'Aktifitas', 'Acktivitas'],
        1,
    ),
    (
        'Kalimat berikut yang menggunakan ejaan yang tepat adalah ...',
        [
            'Dia pergi ke Jakarta minggu kemarin.',
            'Dia pergi ke jakarta minggu kemarin.',
            'Dia pergi ke Jakarta Minggu Kemarin.',
            'Dia pergi ke Jakarta minggu kemarin',
        ],
        0,
    ),
    (
        'Setiap warga negara berhak mendapatkan pendidikan. Salah satu kewajiban negara terkait hal tersebut adalah ...',
        [
            'Membatasi akses pendidikan',
            'Menyelenggarakan pendidikan yang layak',
            'Menyerahkan seluruh biaya pendidikan kepada warga',
            'Menghapus lembaga pendidikan',
        ],
        1,
    ),
]


def seed_cpns_quiz(apps, schema_editor):
    database = schema_editor.connection.alias
    Quiz = apps.get_model('quizzes', 'Quiz')
    Question = apps.get_model('quizzes', 'Question')
    AnswerOption = apps.get_model('quizzes', 'AnswerOption')

    quizzes = Quiz.objects.using(database)
    if quizzes.filter(title=QUIZ_TITLE).exists():
        return

    quiz = quizzes.create(
        title=QUIZ_TITLE,
        description=QUIZ_DESCRIPTION,
        duration_minutes=15,
        is_published=True,
    )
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
        ('quizzes', '0007_python_basic_quiz'),
    ]

    operations = [
        migrations.RunPython(
            seed_cpns_quiz,
            migrations.RunPython.noop,
        ),
    ]
