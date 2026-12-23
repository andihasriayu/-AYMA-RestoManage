
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import time
from html import escape

app = FastAPI(
    title="AYMA RestoManage - CSR vs SSR",
    description="Demonstrasi Client-Side Rendering dan Server-Side Rendering"
)

# Data simulasi menu restoran AYMA
DATA_MENU = [
    {
        "kode": "MNU001",
        "nama": "Nasi Goreng AYMA",
        "kategori": "Main Course",
        "harga": 25000,
        "status": "Tersedia"
    },
    {
        "kode": "MNU002",
        "nama": "Ayam Bakar Madu",
        "kategori": "Main Course",
        "harga": 35000,
        "status": "Tersedia"
    },
    {
        "kode": "MNU003",
        "nama": "Mie Goreng Spesial",
        "kategori": "Main Course",
        "harga": 22000,
        "status": "Tersedia"
    },
    {
        "kode": "MNU004",
        "nama": "Es Teh Manis",
        "kategori": "Beverage",
        "harga": 8000,
        "status": "Tersedia"
    },
    {
        "kode": "MNU005",
        "nama": "Jus Alpukat",
        "kategori": "Beverage",
        "harga": 15000,
        "status": "Tersedia"
    }
]

# Tema tampilan yang digunakan kedua halaman
STYLE = """
<style>
    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
    }

    body {
        font-family: Arial, sans-serif;
        background: #f7f2e9;
        color: #49372b;
        padding: 35px 20px;
    }

    .container {
        max-width: 1000px;
        margin: auto;
    }

    header {
        background: #49372b;
        color: white;
        padding: 28px;
        border-radius: 15px;
        margin-bottom: 25px;
    }

    header small {
        color: #e6bd9d;
        letter-spacing: 2px;
        font-size: 10px;
        font-weight: bold;
    }

    header h1 {
        font-family: Georgia, serif;
        font-size: 28px;
        margin: 12px 0;
    }

    header p {
        color: #e9daca;
        font-size: 13px;
        line-height: 1.7;
    }

    .label {
        display: inline-block;
        background: #f2e5d6;
        color: #985038;
        padding: 7px 12px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: bold;
        margin-bottom: 18px;
    }

    .panel {
        background: #fffdf9;
        border: 1px solid #e9dfd2;
        border-radius: 14px;
        padding: 23px;
        box-shadow: 0 8px 24px rgba(74,54,39,.06);
        margin-bottom: 20px;
    }

    .panel h2 {
        font-family: Georgia, serif;
        font-size: 19px;
        margin-bottom: 8px;
    }

    .description {
        color: #958779;
        font-size: 12px;
        margin-bottom: 20px;
        line-height: 1.7;
    }

    .menu-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 14px;
    }

    .menu-card {
        border: 1px solid #e9dfd2;
        border-radius: 11px;
        padding: 17px;
        background: #fffefa;
    }

    .menu-card small {
        color: #b96848;
        font-size: 10px;
        font-weight: bold;
    }

    .menu-card h3 {
        font-size: 15px;
        margin: 10px 0;
    }

    .price {
        color: #985038;
        font-size: 17px;
        font-weight: bold;
    }

    .available {
        display: inline-block;
        background: #e9eddf;
        color: #65764d;
        padding: 5px 9px;
        border-radius: 20px;
        font-size: 10px;
        margin-top: 12px;
    }

    .loading {
        color: #b96848;
        padding: 20px 0;
        font-size: 13px;
    }

    .error {
        background: #fce9e5;
        color: #a33f32;
        padding: 13px;
        border-radius: 8px;
        font-size: 12px;
    }

    .info {
        background: #f8f4ed;
        border-radius: 10px;
        padding: 15px;
        font-size: 12px;
        line-height: 1.8;
        color: #725542;
    }

    .back {
        display: inline-block;
        color: #985038;
        text-decoration: none;
        font-size: 12px;
        margin-bottom: 18px;
        font-weight: bold;
    }

    footer {
        text-align: center;
        color: #958779;
        font-size: 10px;
        padding: 20px;
    }
</style>
"""


def format_rupiah(value):
    return "Rp " + f"{value:,}".replace(",", ".")


def render_menu_cards():
    cards = ""

    for item in DATA_MENU:
        cards += f"""
        <article class="menu-card">
            <small>{escape(item['kode'])} · {escape(item['kategori'])}</small>
            <h3>{escape(item['nama'])}</h3>
            <div class="price">{format_rupiah(item['harga'])}</div>
            <span class="available">{escape(item['status'])}</span>
        </article>
        """

    return cards


def page_template(title, badge, content):
    return f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{title} | AYMA RestoManage</title>
        {STYLE}
    </head>

    <body>
        <main class="container">

            <a href="/csr" class="back">← Kembali ke halaman CSR</a>

            <header>
                <small>AYMA RESTOMANAGE SYSTEM</small>
                <h1>Restaurant Menu Management</h1>
                <p>
                    Demonstrasi strategi rendering pada
                    sistem manajemen restoran AYMA.
                </p>
            </header>

            <div class="label">{badge}</div>

            {content}

            <footer>
                © 2026 AYMA RestoManage · Rendering Demonstration
            </footer>

        </main>
    </body>
    </html>
    """


# API untuk menyediakan data menu kepada halaman CSR
@app.get("/api/menu")
def get_menu_data():
    time.sleep(0.4)
    return DATA_MENU


# Client-Side Rendering
@app.get("/csr", response_class=HTMLResponse)
def render_csr():

    content = """
    <section class="panel">
        <h2>Daftar Menu Restoran</h2>

        <p class="description">
            Data menu diambil melalui REST API menggunakan
            JavaScript pada browser.
        </p>

        <div id="loading" class="loading">
            Sedang mengambil data menu dari server...
        </div>

        <div id="error"></div>

        <div id="menu-list" class="menu-grid"></div>
    </section>

    <section class="panel">
        <h2>Informasi Rendering</h2>

        <div class="info">
            <strong>Metode:</strong> Client-Side Rendering (CSR)<br>
            <strong>Proses:</strong> Browser mengambil data melalui API.<br>
            <strong>Loading:</strong> Ditampilkan sebelum data diterima.
        </div>
    </section>

    <script>
        async function loadMenu() {
            const loading = document.getElementById("loading");
            const menuList = document.getElementById("menu-list");
            const errorBox = document.getElementById("error");

            try {
                const response = await fetch("/api/menu");

                if (!response.ok) {
                    throw new Error("Gagal mengambil data menu.");
                }

                const items = await response.json();

                menuList.innerHTML = "";

                items.forEach(item => {
                    const card = document.createElement("article");
                    card.className = "menu-card";

                    const code = document.createElement("small");
                    code.textContent = item.kode + " · " + item.kategori;

                    const name = document.createElement("h3");
                    name.textContent = item.nama;

                    const price = document.createElement("div");
                    price.className = "price";
                    price.textContent = "Rp " +
                        item.harga.toLocaleString("id-ID");

                    const status = document.createElement("span");
                    status.className = "available";
                    status.textContent = item.status;

                    card.append(code, name, price, status);
                    menuList.appendChild(card);
                });

                loading.style.display = "none";

            } catch (error) {
                loading.style.display = "none";

                const message = document.createElement("p");
                message.className = "error";
                message.textContent =
                    "Data menu gagal dimuat: " + error.message;

                errorBox.replaceChildren(message);
            }
        }

        loadMenu();
    </script>
    """

    return HTMLResponse(
        content=page_template(
            "CSR Menu",
            "CLIENT-SIDE RENDERING",
            content
        )
    )


# Server-Side Rendering
@app.get("/ssr", response_class=HTMLResponse)
def render_ssr():

    time.sleep(0.4)

    menu_cards = render_menu_cards()

    content = f"""
    <section class="panel">
        <h2>Daftar Menu Restoran</h2>

        <p class="description">
            Data menu telah disiapkan oleh server dan
            langsung disertakan dalam HTML sebelum dikirim
            ke browser.
        </p>

        <div class="menu-grid">
            {menu_cards}
        </div>
    </section>

    <section class="panel">
        <h2>Informasi Rendering</h2>

        <div class="info">
            <strong>Metode:</strong> Server-Side Rendering (SSR)<br>
            <strong>Proses:</strong> Server menyusun HTML bersama data.<br>
            <strong>Loading:</strong> Data sudah tersedia pada HTML awal.
        </div>
    </section>
    """

    return HTMLResponse(
        content=page_template(
            "SSR Menu",
            "SERVER-SIDE RENDERING",
            content
        )
    )


# Halaman utama demo
@app.get("/", response_class=HTMLResponse)
def home():

    content = """
    <section class="panel">
        <h2>Perbandingan Rendering AYMA</h2>

        <p class="description">
            Pilih metode rendering yang ingin diuji.
            Kedua halaman menggunakan data menu restoran
            yang sama.
        </p>

        <div class="menu-grid">
            <a href="/csr" class="menu-card"
               style="text-decoration:none;color:inherit;">
                <small>METHOD 01</small>
                <h3>Client-Side Rendering</h3>
                <p class="description">
                    Data dimuat melalui JavaScript pada browser.
                </p>
                <span class="available">Buka halaman CSR →</span>
            </a>

            <a href="/ssr" class="menu-card"
               style="text-decoration:none;color:inherit;">
                <small>METHOD 02</small>
                <h3>Server-Side Rendering</h3>
                <p class="description">
                    Data sudah tersedia dalam HTML dari server.
                </p>
                <span class="available">Buka halaman SSR →</span>
            </a>
        </div>
    </section>
    """

    return HTMLResponse(
        content=page_template(
            "Rendering Comparison",
            "CSR VS SSR BENCHMARK",
            content
        )
    )
