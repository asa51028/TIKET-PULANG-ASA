from flask import Flask, render_template

app = Flask(__name__)


biodata = {
    'nama': 'Salsabila Fitriani Safrika',
    'umur': '16 tahun',
    'alamat': 'aceh tamiang, Indonesia',
    'perjalanan': [
        'Lahir di banda aceh pada tahun 2008.',
        'Lulus SMA tahun [tahun], kuliah di [universitas] jurusan [jurusan].',
        'Pengalaman magang/kerja: [deskripsi].',
        'Sekarang fokus belajar [skill].'
    ],
    'skills': ['Python', 'Flask', 'HTML/CSS', 'Bootstrap', 'Git'],
    'social': [
        {'platform': 'LinkedIn', 'link': 'https://linkedin.com/in/nama-anda', 'icon': 'linkedin'},
        {'platform': 'GitHub', 'link': 'https://github.com/username-anda', 'icon': 'github'},
        {'platform': 'Instagram', 'link': 'https://instagram.com/username-anda', 'icon': 'instagram'}
    ]
}


projects = [
    {
        'nama': 'Project 1: Portfolio Website',
        'deskripsi': 'Website pribadi menggunakan Flask untuk showcase biodata dan projects.',
        'tech': 'Flask, Bootstrap, Jinja2',
        'link': 'https://github.com/username/project1'
    },
    {
        'nama': 'Project 2: To-Do List App',
        'deskripsi': 'Aplikasi manajemen tugas sederhana dengan database.',
        'tech': 'Python, Flask, SQLite',
        'link': 'https://github.com/username/project2'
    },
    {
        'nama': 'Project 3: Simple Blog',
        'deskripsi': 'Blog pribadi dengan fitur CRUD postingan.',
        'tech': 'Flask, HTML/CSS, Bootstrap',
        'link': 'https://github.com/username/project3'
    }
]

@app.route('/')
def home():
    return render_template('index.html', title='Home',isi=' Selamat Datang')

@app.route('/about')
def about():
    return render_template('about.html', title='About Me', biodata=biodata)

@app.route('/myproject')
def projek_page():
    return render_template('projek.html', title='halaman projek', isi='projek')


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)