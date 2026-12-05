from django.db import migrations


QUIZ_TITLE = 'JavaScript Lanjutan'
QUIZ_DESCRIPTION = (
    '20 soal JavaScript lanjutan tentang closure, scope, event loop, Promise, '
    'async/await, this, prototype, dan fitur modern JavaScript.'
)
QUESTIONS = [
    (
        'Apa hasil pemanggilan berulang `buatCounter()` berikut: '
        '`const buatCounter = () => { let n = 0; return () => ++n; }; '
        'const counter = buatCounter();` lalu `counter()` dua kali?',
        ['1 lalu 1', '0 lalu 1', '1 lalu 2', '2 lalu 2'],
        2,
    ),
    (
        'Apa yang terjadi jika variabel `let` diakses sebelum deklarasinya '
        'dalam scope yang sama?',
        [
            'Nilainya otomatis `undefined`',
            'Terjadi `ReferenceError` karena temporal dead zone',
            'Variabel dibuat sebagai properti global',
            'Terjadi `SyntaxError` saat setiap pemanggilan',
        ],
        1,
    ),
    (
        'Apa urutan keluaran kode berikut? '
        '`console.log("A"); setTimeout(() => console.log("B"), 0); '
        'Promise.resolve().then(() => console.log("C")); console.log("D");`',
        ['A, B, C, D', 'A, D, B, C', 'A, D, C, B', 'C, A, D, B'],
        2,
    ),
    (
        'Apa hasil `Promise.all([Promise.resolve(1), Promise.reject("gagal")])`?',
        [
            'Promise terpenuhi dengan `[1, "gagal"]`',
            'Promise ditolak dengan alasan "gagal"',
            'Promise terpenuhi dengan nilai `1`',
            'Promise menunggu tanpa selesai',
        ],
        1,
    ),
    (
        'Jika fungsi `async` menjalankan `return 7`, apa nilai yang diterima '
        'oleh pemanggil fungsi tersebut?',
        [
            'Angka `7` secara langsung',
            'Promise yang terpenuhi dengan angka `7`',
            'Promise yang ditolak dengan angka `7`',
            '`undefined`',
        ],
        1,
    ),
    (
        'Apa yang dilakukan `await` ketika ekspresinya menghasilkan Promise '
        'yang ditolak dan tidak ada penanganan error?',
        [
            'Mengubah penolakan menjadi `null`',
            'Melempar alasan penolakan sehingga dapat ditangkap dengan `try/catch`',
            'Menghentikan seluruh event loop',
            'Menjalankan kode setelahnya seolah Promise terpenuhi',
        ],
        1,
    ),
    (
        'Pada method `sayName() { return this.name; }` di dalam object, '
        'apa yang menentukan nilai `this` saat method dipanggil?',
        [
            'Selalu object tempat method pertama kali didefinisikan',
            'Object di sebelah kiri titik pada saat pemanggilan',
            'Selalu object global',
            'Nama file tempat method ditulis',
        ],
        1,
    ),
    (
        'Apa efek utama dari `const terikat = obj.method.bind(obj);`?',
        [
            'Memanggil method saat itu juga dan menyimpan hasilnya',
            'Membuat fungsi baru dengan `this` terikat ke `obj`',
            'Mengubah prototype `obj`',
            'Menyalin semua properti `obj` ke fungsi',
        ],
        1,
    ),
    (
        'Jika properti tidak ditemukan langsung pada sebuah object, '
        'bagaimana JavaScript melakukan pencarian berikutnya?',
        [
            'Mencari pada prototype chain object tersebut',
            'Mencari pada semua object yang ada di memori',
            'Mengembalikan properti dari object yang terakhir dibuat',
            'Mengulang pencarian dari awal program',
        ],
        0,
    ),
    (
        'Apa ciri object yang dibuat dengan `Object.create(null)`?',
        [
            'Object tersebut tidak memiliki prototype',
            'Object tersebut tidak dapat memiliki properti',
            'Semua propertinya otomatis tidak dapat diubah',
            'Object tersebut mewarisi langsung dari `Array.prototype`',
        ],
        0,
    ),
    (
        'Apa yang dikembalikan oleh `[1, 2, 3].map(x => x * 2)`?',
        ['Array baru `[2, 4, 6]`', 'Array asli yang berubah menjadi `[2, 4, 6]`', 'Angka `12`', 'Nilai `undefined`'],
        0,
    ),
    (
        'Apa hasil dari `[2, 3, 4].reduce((total, angka) => total + angka, 0)`?',
        ['`0`', '`9`', '`24`', 'Array `[9]`'],
        1,
    ),
    (
        'Apa hasil dari `const kota = data?.alamat?.kota` jika `data` bernilai `null`?',
        ['Terjadi `TypeError`', '`null`', '`undefined`', 'String kosong'],
        2,
    ),
    (
        'Apa hasil dari `0 ?? 10` dan `0 || 10` secara berurutan?',
        ['`10` dan `10`', '`0` dan `10`', '`0` dan `0`', '`10` dan `0`'],
        1,
    ),
    (
        'Setelah `const salinan = { ...asli }`, bagaimana hubungan object '
        'bersarang yang ada di dalam `asli` dan `salinan`?',
        [
            'Object bersarang ikut disalin secara mendalam',
            'Keduanya merujuk object bersarang yang sama',
            'Object bersarang dihapus dari `salinan`',
            'Object bersarang diubah menjadi string',
        ],
        1,
    ),
    (
        'Pada deklarasi `function gabung(...items) {}`, apa fungsi `...items`?',
        [
            'Menggabungkan isi semua object global',
            'Mengumpulkan argumen tersisa menjadi sebuah array',
            'Menyebarkan array hasil fungsi ke pemanggil',
            'Membuat parameter `items` wajib bertipe array',
        ],
        1,
    ),
    (
        'Pada `const { nilai = 5 } = { nilai: null }`, apa nilai `nilai`?',
        ['`5`', '`null`', '`undefined`', 'Terjadi error'],
        1,
    ),
    (
        'Apa yang diiterasi oleh `for...of` saat digunakan pada sebuah array?',
        ['Indeks atau key array', 'Nilai-nilai array', 'Properti prototype saja', 'Panjang array'],
        1,
    ),
    (
        'Apa hasil dari `typeof NaN` di JavaScript?',
        ['`"NaN"`', '`"undefined"`', '`"number"`', '`"object"`'],
        2,
    ),
    (
        'Apa perbedaan nilai yang dikembalikan `Promise.prototype.finally()` '
        'dengan `then()` ketika callback `finally` berhasil?',
        [
            '`finally()` meneruskan nilai atau alasan penyelesaian sebelumnya',
            '`finally()` selalu mengganti hasil dengan nilai callback',
            '`finally()` hanya berjalan jika Promise ditolak',
            '`finally()` mengubah Promise menjadi callback biasa',
        ],
        0,
    ),
]


def seed_javascript_lanjutan_quiz(apps, schema_editor):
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
        ('quizzes', '0010_answer_option_snapshot'),
    ]

    operations = [
        migrations.RunPython(
            seed_javascript_lanjutan_quiz,
            migrations.RunPython.noop,
        ),
    ]
