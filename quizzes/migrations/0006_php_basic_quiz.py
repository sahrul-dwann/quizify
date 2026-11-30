from django.db import migrations


QUIZ_TITLE = 'PHP Dasar'
QUIZ_DESCRIPTION = (
    '20 soal dasar PHP tentang sintaks, variabel, tipe data, operator, '
    'percabangan, perulangan, fungsi, array, dan superglobal.'
)
QUESTIONS = [
    (
        'Apa kepanjangan PHP yang digunakan saat ini?',
        [
            'Personal Home Page',
            'PHP: Hypertext Preprocessor',
            'Program Hypertext Processor',
            'Private Hosting Platform',
        ],
        1,
    ),
    (
        'Tag pembuka yang umum digunakan untuk menulis kode PHP adalah ...',
        ['<?php', '<script php>', '<php>', '<?'],
        0,
    ),
    (
        'Perintah mana yang dapat digunakan untuk menampilkan teks di PHP?',
        ['echo', 'printText', 'console.log', 'display'],
        0,
    ),
    (
        'Karakter apa yang harus mengawali nama variabel PHP?',
        ['#', '$', '@', '&'],
        1,
    ),
    (
        'Manakah penulisan variabel PHP yang benar?',
        ['nama = "Ayu";', '$nama = "Ayu";', 'var nama = "Ayu";', '$ nama = "Ayu";'],
        1,
    ),
    (
        'Operator mana yang digunakan untuk menggabungkan dua string di PHP?',
        ['+', '.', '&', '::'],
        1,
    ),
    (
        'Apa tanda akhir pernyataan PHP yang umum digunakan?',
        ['Titik koma (;)', 'Koma (,)', 'Titik dua (:)', 'Garis miring (/)'],
        0,
    ),
    (
        'Manakah contoh komentar satu baris yang valid di PHP?',
        ['// Ini komentar', '<!-- Ini komentar -->', '** Ini komentar', '## Ini komentar ##'],
        0,
    ),
    (
        'Apa tipe data dari nilai `true` di PHP?',
        ['String', 'Boolean', 'Integer', 'Array'],
        1,
    ),
    (
        'Manakah contoh nilai integer di PHP?',
        ['"25"', '25', '25.5', 'true'],
        1,
    ),
    (
        'Manakah cara yang benar membuat array berisi "merah" dan "biru" di PHP?',
        ['["merah", "biru"]', '("merah", "biru")', '{"merah", "biru"}', '<"merah", "biru">'],
        0,
    ),
    (
        'Fungsi apa yang digunakan untuk menghitung jumlah elemen array?',
        ['length($array)', 'count($array)', 'size($array)', 'total($array)'],
        1,
    ),
    (
        'Jika `$user = ["nama" => "Ayu"];`, bagaimana mengambil nilai `nama`?',
        ['$user->nama', '$user["nama"]', '$user(nama)', 'nama[$user]'],
        1,
    ),
    (
        'Kata kunci apa yang digunakan untuk mendefinisikan fungsi di PHP?',
        ['func', 'function', 'def', 'method'],
        1,
    ),
    (
        'Apa kegunaan kata kunci `return` dalam fungsi?',
        [
            'Mengembalikan nilai dari fungsi',
            'Menampilkan nilai ke browser secara otomatis',
            'Mengulang fungsi dari awal',
            'Mendeklarasikan variabel',
        ],
        0,
    ),
    (
        'Struktur mana yang digunakan untuk menjalankan kode berdasarkan kondisi?',
        ['if', 'foreach', 'include', 'echo'],
        0,
    ),
    (
        'Perulangan mana yang umum digunakan untuk membaca setiap nilai dalam array?',
        ['foreach', 'switch', 'return', 'require'],
        0,
    ),
    (
        'Apa hasil perbandingan `5 === "5"` di PHP?',
        ['true', 'false', '5', 'Terjadi kesalahan sintaks'],
        1,
    ),
    (
        'Operator mana yang berarti "tidak sama dengan" di PHP?',
        ['==', '!=', '=>', '='],
        1,
    ),
    (
        'Superglobal PHP mana yang umum digunakan untuk membaca parameter URL metode GET?',
        ['$_POST', '$_GET', '$GET', '$URL'],
        1,
    ),
]


def seed_php_basic_quiz(apps, schema_editor):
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
    for order, (question_text, option_texts, correct_index) in enumerate(QUESTIONS, 1):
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
        ('quizzes', '0005_javascript_basic_quiz'),
    ]

    operations = [
        migrations.RunPython(
            seed_php_basic_quiz,
            migrations.RunPython.noop,
        ),
    ]
