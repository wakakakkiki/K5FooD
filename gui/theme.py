import os
import flet as ft

# Palet warna & font
BG_COLOR = "#FAF7F2"
PRIMARY_GREEN = "#143628"
ORDER_GREEN = "#1F3D2B"
HEART_PINK = "#F4B4B4"
HEART_LIKED = "#ED7A7A"
GOLD_ACCENT = "#C59A4B"
CARD_BG = "#FFFFFF"
TEXT_DARK = "#1A1A1A"
TEXT_MUTED = "#757575"
BORDER_LIGHT = "#EAE4DB"

FONT_HEADER = "Playfair Display SC"
FONT_HEADER_REG = "Playfair Display SC Regular"
FONT_BODY = "Plus Jakarta Sans"
FONT_BODY_MEDIUM = "Plus Jakarta Sans Medium"
FONT_BODY_SEMIBOLD = "Plus Jakarta Sans SemiBold"
FONT_BODY_BOLD = "Plus Jakarta Sans Bold"
ASSETS_DIR = "assets"

KATEGORI_LIST = [
    ("Semua", ft.Icons.GRID_VIEW_OUTLINED),
    ("Makanan", ft.Icons.RAMEN_DINING_OUTLINED),
    ("Minuman", ft.Icons.LOCAL_CAFE_OUTLINED),
    ("Snack", ft.Icons.COOKIE_OUTLINED),
]

LOKASI_LIST = [
    "Bandung, Indonesia",
    "Dago, Bandung",
    "Lengkong, Bandung",
    "Setiabudi, Bandung",
]
ALAMAT_LIST = [
    {
        "id": "rumah",
        "label": "Rumah",
        "alamat": "Jl. Asia Afrika No. 12, Bandung",
        "estimasi": "Estimasi tiba 25–30 mnt",
    },
    {
        "id": "kampus",
        "label": "Kampus",
        "alamat": "Jl. Ir. H. Juanda No. 105, Dago",
        "estimasi": "Estimasi tiba 20–25 mnt",
    },
    {
        "id": "kantor",
        "label": "Kantor",
        "alamat": "Jl. Braga No. 88, Bandung",
        "estimasi": "Estimasi tiba 15–20 mnt",
    },
]

METODE_BAYAR_LIST = [
    {
        "id": "qris",
        "nama": "QRIS",
        "badge": "Instan",
        "sub": "Bayar pakai semua e-wallet",
        "icon": ft.Icons.QR_CODE,
    },
    {
        "id": "ewallet",
        "nama": "E-Wallet",
        "badge": None,
        "sub": "GoPay, OVO, DANA, ShopeePay",
        "icon": ft.Icons.ACCOUNT_BALANCE_WALLET_OUTLINED,
    },
    {
        "id": "bank",
        "nama": "Transfer Bank",
        "badge": None,
        "sub": "BCA, Mandiri, BNI, BRI",
        "icon": ft.Icons.ACCOUNT_BALANCE_OUTLINED,
    },
    {
        "id": "cod",
        "nama": "Bayar di Tempat (COD)",
        "badge": None,
        "sub": "Siapkan uang pas saat pesanan tiba",
        "icon": ft.Icons.PAYMENTS_OUTLINED,
    },
]

DEFAULT_ADDONS = {
    "Makanan": [
        {"id": "telur", "nama": "Telur Ceplok", "harga": 4000, "gambar": "image/telur.jpg"},
        {"id": "sate", "nama": "Sate Ayam (2 tusuk)", "harga": 8000, "gambar": "image/sate.jpg"},
        {"id": "kerupuk", "nama": "Kerupuk Udang Renyah", "harga": 2000, "gambar": "image/kerupuk.jpg"},
    ],
    "Minuman": [
        {"id": "es", "nama": "Extra Es Batu", "harga": 1000, "gambar": "image/es.jpg"},
        {"id": "aren", "nama": "Extra Gula Aren", "harga": 3000, "gambar": "image/aren.jpg"},
        {"id": "espresso", "nama": "Extra Espresso Shot", "harga": 5000, "gambar": "image/espresso.jpg"},
    ],
    "Snack": [
        {"id": "chili", "nama": "Extra Chili Oil", "harga": 2000, "gambar": "image/chili.jpg"},
        {"id": "mayo", "nama": "Saus Mentai / Mayo", "harga": 4000, "gambar": "image/mayo.jpg"},
    ],
}

DUMMY_MENU = [
    {
        "id": 1,
        "nama": "Nasi goreng",
        "kategori": "Makanan",
        "harga": 18000,
        "deskripsi_singkat": "Nasi goreng dengan telur mata sapi dan sate ayam",
        "deskripsi_lengkap": (
            "Racikan nasi goreng spesial kami, lengkap dengan telur mata sapi, "
            "sate ayam bakar, acar, dan kerupuk. Pilihan favorit pelanggan."
        ),
        "gambar": "image/Nasi goreng.jpg",
        "rating": "4.8",
        "ulasan": "1.2K+",
        "badge": "Pilihan Chef",
        "lokasi": "Bandung",
        "waktu": "10 mnt",
        "tag": "Indonesia, Ayam • Resep Warisan",
    },
    {
        "id": 2,
        "nama": "Kopi susu",
        "kategori": "Minuman",
        "harga": 20000,
        "deskripsi_singkat": "Kopi susu dengan gula aren",
        "deskripsi_lengkap": (
            "Perpaduan espresso house blend dengan susu segar creamy dan gula aren "
            "asli pilihan. Disajikan dingin yang pas untuk menemani aktivitas."
        ),
        "gambar": "image/kopi cucu.jpg",
        "rating": "4.8",
        "ulasan": "1.2K+",
        "badge": "Favorit",
        "lokasi": "Dago",
        "waktu": "8 mnt",
        "tag": "Minuman, Kopi • Gula Aren Asli",
    },
    {
        "id": 3,
        "nama": "Dimsum ayam",
        "kategori": "Snack",
        "harga": 15000,
        "deskripsi_singkat": "Dimsum kukus isi ayam udang dengan chili oil",
        "deskripsi_lengkap": (
            "Dimsum kukus lembut berisi cincangan ayam dan udang segar, disajikan "
            "hangat bersama chili oil aromatik racikan khusus."
        ),
        "gambar": "image/dimsum_ayam.jpg",
        "rating": "4.7",
        "ulasan": "850+",
        "badge": "Favorit",
        "lokasi": "Braga",
        "waktu": "12 mnt",
        "tag": "Snack, Kukus • Chili Oil Spesial",
    },
    {
        "id": 4,
        "nama": "Mie goreng",
        "kategori": "Makanan",
        "harga": 19000,
        "deskripsi_singkat": "Mie goreng spesial dengan ayam suwir dan telur",
        "deskripsi_lengkap": (
            "Mie goreng berbumbu tradisional dengan ayam suwir gurih, telur, "
            "sayuran segar, dan taburan bawang goreng renyah."
        ),
        "gambar": "image/mie_goreng.jpg",
        "rating": "4.9",
        "ulasan": "940+",
        "badge": "Pilihan Chef",
        "lokasi": "Riau",
        "waktu": "15 mnt",
        "tag": "Indonesia, Mie • Bumbu Tradisional",
    },
]

# [BARU Cart] Konstanta & helper keranjang
ONGKIR = 8000
PROMO_PERSEN = 10


def format_rp(angka: int) -> str:
    return f"Rp {angka:,.0f}".replace(",", ".")


def cari_menu_linear(daftar_menu: list, keyword: str) -> list:
    k = keyword.strip().lower()
    if not k:
        return list(daftar_menu)
    return [item for item in daftar_menu if k in item["nama"].lower()]


def urutkan_menu(daftar_menu: list, mode: str) -> list:
    if mode == "harga_asc":
        return sorted(daftar_menu, key=lambda m: m["harga"])
    if mode == "harga_desc":
        return sorted(daftar_menu, key=lambda m: m["harga"], reverse=True)
    if mode == "abjad":
        return sorted(daftar_menu, key=lambda m: m["nama"].lower())
    return list(daftar_menu)


# [BARU Cart] Cart sekarang list line item: {"id", "qty", "addons": [id...]}
def cari_menu_by_id(mid: int) -> dict:
    return next(m for m in DUMMY_MENU if m["id"] == mid)


def harga_satuan(line: dict) -> int:
    menu = cari_menu_by_id(line["id"])
    addons = DEFAULT_ADDONS.get(menu["kategori"], [])
    extra = sum(a["harga"] for a in addons if a["id"] in line["addons"])
    return menu["harga"] + extra


def total_item_cart(cart: list) -> int:
    return sum(l["qty"] for l in cart)


def hitung_ringkasan(cart: list, promo: bool):
    subtotal = sum(harga_satuan(l) * l["qty"] for l in cart)
    ongkir = ONGKIR if cart else 0
    diskon = subtotal * PROMO_PERSEN // 100 if (promo and cart) else 0
    return subtotal, ongkir, diskon, subtotal + ongkir - diskon


def soft_shadow():
    return ft.BoxShadow(
        spread_radius=0,
        blur_radius=12,
        color=ft.Colors.with_opacity(0.06, "#000000"),
        offset=ft.Offset(0, 4),
    )


def ambil_delta(e, axis: str) -> float:
    pd = getattr(e, "primary_delta", None)
    if pd is not None:
        return float(pd)
    ld = getattr(e, "local_delta", None)
    if ld is not None:
        return float(ld.x if axis == "x" else ld.y)
    return 0.0


def load_gambar_atau_placeholder(
    rel_path: str,
    height: float,
    icon_name=ft.Icons.FASTFOOD_OUTLINED,
    border_radius: int = 12,
):
    if os.path.exists(os.path.join(ASSETS_DIR, rel_path)):
        return ft.Container(
            height=height,
            border_radius=border_radius,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Row(
                spacing=0,
                controls=[
                    ft.Image(
                        src=rel_path,
                        height=height,
                        fit=ft.BoxFit.COVER,
                        expand=True,
                    )
                ],
            ),
        )
    return ft.Container(
        height=height,
        border_radius=border_radius,
        bgcolor="#EFEAE0",
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(icon_name, size=34, color=TEXT_MUTED),
    )


def buat_ikon_keranjang_badge(
    cart: list,
    icon_color: str,
    size: int = 24,
    badge_bg: str = PRIMARY_GREEN,
    badge_fg: str = CARD_BG,
):
    jml = total_item_cart(cart)
    lapisan = [
        ft.Container(
            width=34,
            height=30,
            alignment=ft.Alignment.CENTER,
            content=ft.Icon(
                ft.Icons.SHOPPING_CART_OUTLINED,
                color=icon_color,
                size=size,
            ),
        )
    ]
    if jml > 0:
        lapisan.append(
            ft.Container(
                right=0,
                top=0,
                width=16,
                height=16,
                border_radius=8,
                bgcolor=badge_bg,
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    str(jml),
                    size=9,
                    color=badge_fg,
                    weight=ft.FontWeight.BOLD,
                ),
            )
        )
    return ft.Stack(width=34, height=30, controls=lapisan)