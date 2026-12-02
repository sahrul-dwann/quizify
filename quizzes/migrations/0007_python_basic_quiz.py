from django.db import migrations


QUIZ_TITLE = 'Python Dasar'
QUIZ_DESCRIPTION = (
    '20 soal dasar Python tentang sintaks, tipe data, operator, '
    'percabangan, perulangan, fungsi, dan struktur data.'
)
QUESTIONS = [
    (
        'Ekstensi file sumber Python yang umum digunakan adalah ...',
        ['.py', '.pyt', '.python', '.pt'],
        0,
    ),
    (
        'Manakah penulisan variabel yang valid di Python?',
        ['2nama = "Ayu"', 'nama-lengkap = "Ayu"', 'nama_lengkap = "Ayu"', 'nama lengkap = "Ayu"'],
        2,
    ),
    (
        'Fungsi bawaan mana yang digunakan untuk menampilkan teks ke layar?',
        ['echo()', 'display()', 'print()', 'write()'],
        2,
    ),
    (
        'Tipe data dari nilai `42` di Python adalah ...',
        ['int', 'float', 'str', 'bool'],
        0,
    ),
    (
        'Tipe data mana yang digunakan untuk menyimpan teks?',
        ['str', 'text', 'char', 'string'],
        0,
    ),
    (
        'Bagaimana cara menulis komentar satu baris di Python?',
        ['// komentar', '/* komentar */', '# komentar', '<!-- komentar -->'],
        2,
    ),
    (
        'Manakah contoh penulisan string yang benar di Python?',
        ['"Halo"', '<Halo>', '(Halo)', '[Halo]'],
        0,
    ),
    (
        'Operator apa yang digunakan untuk memangkatkan angka?',
        ['^', '**', '//', '%'],
        1,
    ),
    (
        'Apa hasil dari ekspresi `10 // 3`?',
        ['3', '3.33', '1', '30'],
        0,
    ),
    (
        'Apa hasil dari `10 % 3`?',
        ['0', '1', '3', '10'],
        1,
    ),
    (
        'Kata kunci mana yang digunakan untuk percabangan di Python?',
        ['switch', 'if', 'case', 'choose'],
        1,
    ),
    (
        'Manakah sintaks `if` yang benar?',
        ['if x > 5:', 'if (x > 5)', 'if x > 5 then:', 'if x greater than 5:'],
        0,
    ),
    (
        'Manakah cara yang benar membuat list di Python?',
        ['{"apel", "jeruk"}', '["apel", "jeruk"]', '("apel", "jeruk")', '<"apel", "jeruk">'],
        1,
    ),
    (
        'Pada list Python, indeks elemen pertama adalah ...',
        ['0', '1', '-1', 'Sama dengan jumlah elemen'],
        0,
    ),
    (
        'Apa hasil dari `[1, 2, 3].__len__()`?',
        ['1', '2', '3', '[]'],
        2,
    ),
    (
        'Manakah cara mengambil nilai kunci `"nama"` dari dictionary?',
        ['data->nama', 'data.nama', 'data["nama"]', 'data(nama)'],
        2,
    ),
    (
        'Kata kunci mana yang digunakan untuk mendefinisikan fungsi?',
        ['function', 'def', 'func', 'method'],
        1,
    ),
    (
        'Apa kegunaan kata kunci `return` dalam fungsi Python?',
        [
            'Mengembalikan nilai dan mengakhiri fungsi',
            'Menampilkan nilai tanpa mengakhiri fungsi',
            'Mendeklarasikan variabel global',
            'Mengulang fungsi tanpa batas',
        ],
        0,
    ),
    (
        'Perulangan mana yang digunakan untuk mengulang nilai dalam sebuah urutan?',
        ['while', 'for', 'repeat', 'loop'],
        1,
    ),
    (
        'Kata kunci mana yang menghentikan perulangan secara langsung?',
        ['stop', 'exit', 'break', 'end'],
        2,
    ),
]


def seed_python_basic_quiz(apps, schema_editor):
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
        ('quizzes', '0006_php_basic_quiz'),
    ]

    operations = [
        migrations.RunPython(
            seed_python_basic_quiz,
            migrations.RunPython.noop,
        ),
    ]
