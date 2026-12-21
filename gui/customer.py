import asyncio
import inspect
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
FONT_BODY = "Plus Jakarta Sans"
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

# [BARU Detail Menu] Pilihan tambahan default (bisa di-custom per menu nanti di SQLite)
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

# Data menu sementara (satu sumber untuk Beranda, Menu, & Detail; nanti diganti SQLite)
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
    hasil = []
    for item in daftar_menu:
        if k in item["nama"].lower():
            hasil.append(item)
    return hasil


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


def customer_page(page: ft.Page, on_back=None):
    page.clean()
    page.title = "K5FooD - Beranda"
    page.window.width = 400
    page.window.height = 800
    page.bgcolor = BG_COLOR
    page.padding = ft.Padding.all(0)
    page.spacing = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

    state = {
        "tab": "beranda",
        "prev_tab": "beranda",
        "keyword": "",
        "sort_mode": "populer",
        "show_sort": False,
        "kategori": "Semua",
        "cart": [],       # [BARU Cart] list line item: {"id", "qty", "addons": [id...]}
        "promo": False,   # [BARU Cart] status kode promo
        "lokasi": LOKASI_LIST[0],
        "show_lokasi": False,
        "show_menu_search": False,
        "show_notif": False,
        "menu_show_all": False,
        # [BARU Detail Menu] State khusus layar detail
        "detail_item": None,
        "detail_qty": 0,          # Mulai 0 supaya tombol Order awalnya off (39%)
        "detail_addons": set(),   # ID pilihan tambahan yang dicentang
        "favorit": set(),         # ID menu yang di-like
    }

    # Wadah utama
    header_area = ft.Container(
        padding=ft.Padding.symmetric(horizontal=16, vertical=6),
        bgcolor=BG_COLOR,
    )
    sort_panel_area = ft.Container(visible=False)
    kategori_area = ft.Container()
    section_header_area = ft.Container()
    info_area = ft.Container(visible=False)
    grid_area = ft.Column(spacing=12)

    # Wadah khusus komponen layar Menu
    lokasi_panel_area = ft.Container(visible=False)
    menu_search_area = ft.Container(visible=False)
    menu_section_header_area = ft.Container()
    menu_list_area = ft.Column(spacing=12)

    content_area = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        spacing=10,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )

    menu_row = ft.Row(
        scroll=ft.ScrollMode.HIDDEN,
        spacing=14,
    )

    async def drag_beranda(e):
        delta = ambil_delta(e, "y")
        if delta:
            res = content_area.scroll_to(delta=-delta, duration=0)
            if inspect.isawaitable(res):
                await res

    async def drag_menu(e):
        delta = ambil_delta(e, "x")
        if delta:
            res = menu_row.scroll_to(delta=-delta, duration=0)
            if inspect.isawaitable(res):
                await res

    menu_carousel = ft.GestureDetector(
        on_horizontal_drag_update=drag_menu,
        content=ft.Container(
            bgcolor=BG_COLOR,
            content=menu_row,
        ),
    )

    content_wrapper = ft.Container(
        expand=True,
        padding=ft.Padding.only(left=16, right=16, top=2, bottom=10),
        content=ft.GestureDetector(
            on_vertical_drag_update=drag_beranda,
            content=ft.Container(
                expand=True,
                bgcolor=BG_COLOR,
                content=content_area,
            ),
        ),
    )

    # [BARU Detail Menu] Wadah khusus tombol Order di bagian bawah (sticky)
    # Dipakai juga oleh layar Keranjang untuk tombol Pembayaran
    detail_bottom_area = ft.Container(
        visible=False,
        bgcolor=BG_COLOR,
        padding=ft.Padding.only(left=16, right=16, top=8, bottom=14),
        border=ft.Border.only(top=ft.BorderSide(1, BORDER_LIGHT)),
    )

    bottom_nav_area = ft.Container(
        bgcolor=CARD_BG,
        border=ft.Border.only(top=ft.BorderSide(1, BORDER_LIGHT)),
        padding=ft.Padding.symmetric(horizontal=8, vertical=8),
    )

    def ambil_menu_terfilter() -> list:
        data = list(DUMMY_MENU)
        if state["kategori"] != "Semua":
            data = [m for m in data if m["kategori"] == state["kategori"]]
        data = cari_menu_linear(data, state["keyword"])
        return urutkan_menu(data, state["sort_mode"])

    def on_search_change(e):
        state["keyword"] = e.control.value
        if state["tab"] == "menu":
            refresh_menu_view()
            menu_list_area.update()
        else:
            refresh_grid_menu()
            grid_area.update()

    search_field = ft.TextField(
        hint_text="Cari menu...",
        value=state["keyword"],
        border=ft.InputBorder.NONE,
        dense=True,
        text_size=14,
        content_padding=ft.Padding.symmetric(horizontal=4, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=14, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=14, font_family=FONT_BODY),
        on_change=on_search_change,
    )

    def tampilkan_info(pesan: str):
        info_area.visible = bool(pesan)
        info_area.content = (
            ft.Container(
                bgcolor="#EAF2EE",
                border_radius=10,
                padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                content=ft.Text(pesan, size=12, color=PRIMARY_GREEN),
            )
            if pesan
            else None
        )

    # [BARU Cart] Satu pintu masuk ke keranjang, addon ikut kebawa
    def masukkan_ke_cart(item: dict, qty: int = 1, addons=None):
        addons = sorted(addons or [])
        for line in state["cart"]:
            if line["id"] == item["id"] and line["addons"] == addons:
                line["qty"] += qty
                return
        state["cart"].append({"id": item["id"], "qty": qty, "addons": addons})

    def tambah_ke_cart(item: dict):
        masukkan_ke_cart(item, 1)
        tampilkan_info(f"{item['nama']} ditambahkan ke keranjang.")
        render_header()
        render_bottom_nav()
        page.update()

    # [BARU Detail Menu] Navigasi buka & tutup layar Detail Menu
    def buka_detail(item: dict):
        state["prev_tab"] = state["tab"]
        state["detail_item"] = item
        state["detail_qty"] = 0
        state["detail_addons"] = set()
        state["tab"] = "detail"
        tampilkan_info("")
        page.title = f"K5FooD - {item['nama']}"
        render_content()
        page.update()

    def tutup_detail(e=None):
        state["tab"] = state["prev_tab"]
        state["detail_item"] = None
        page.title = f"K5FooD - {state['tab'].capitalize()}"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def ubah_qty_detail(delta: int):
        state["detail_qty"] = max(0, state["detail_qty"] + delta)
        render_content()
        page.update()

    def toggle_addon(addon_id: str):
        if addon_id in state["detail_addons"]:
            state["detail_addons"].remove(addon_id)
        else:
            state["detail_addons"].add(addon_id)
        render_content()
        page.update()

    async def animasi_like(menu_id: int, ikon_ref: ft.Icon, btn_ref: ft.Container):
        sedang_liked = menu_id in state["favorit"]
        if not sedang_liked:
            state["favorit"].add(menu_id)
            btn_ref.scale = 1.38
            btn_ref.animate_scale = ft.Animation(10, ft.AnimationCurve.EASE_OUT)
            ikon_ref.color = HEART_PINK
            btn_ref.update()
            await asyncio.sleep(0.025)

            btn_ref.scale = 1.0
            btn_ref.animate_scale = ft.Animation(992, ft.AnimationCurve.ELASTIC_OUT)
            ikon_ref.color = HEART_LIKED
            btn_ref.update()
        else:
            state["favorit"].remove(menu_id)
            btn_ref.scale = 1.0
            btn_ref.animate_scale = ft.Animation(300, ft.AnimationCurve.EASE_OUT)
            ikon_ref.color = ORDER_GREEN
            btn_ref.update()

    def toggle_favorit(menu_id: int, ikon_ref: ft.Icon, btn_ref: ft.Container):
        page.run_task(animasi_like, menu_id, ikon_ref, btn_ref)

    def submit_order_detail(e):
        item = state["detail_item"]
        qty = state["detail_qty"]
        if not item or qty <= 0:
            return
        masukkan_ke_cart(item, qty, state["detail_addons"])
        state["tab"] = state["prev_tab"]
        state["detail_item"] = None
        tampilkan_info(f"{qty}x {item['nama']} berhasil ditambahkan ke keranjang.")
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    # ==========================================================
    # [BARU Cart] Logika & layar Keranjang
    # ==========================================================
    def buka_keranjang():
        if state["tab"] not in ("detail", "keranjang"):
            state["prev_tab"] = state["tab"]
        state["tab"] = "keranjang"
        state["detail_item"] = None
        state["show_notif"] = False
        state["show_sort"] = False
        tampilkan_info("")
        page.title = "K5FooD - Keranjang"
        render_content()
        page.update()

    def tutup_keranjang(e=None):
        state["tab"] = state["prev_tab"]
        page.title = f"K5FooD - {state['tab'].capitalize()}"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def ubah_qty_cart(idx: int, delta: int):
        line = state["cart"][idx]
        line["qty"] += delta
        if line["qty"] <= 0:
            state["cart"].pop(idx)
        render_content()
        page.update()

    def kosongkan_cart(e=None):
        state["cart"].clear()
        state["promo"] = False
        render_content()
        page.update()

    def toggle_promo(e=None):
        state["promo"] = not state["promo"]
        render_content()
        page.update()

    def checkout(e=None):
        tampilkan_info("Halaman pembayaran belum dibuat, itu next step.")
        page.update()

    def buat_kartu_cart(idx: int, line: dict):
        menu = cari_menu_by_id(line["id"])
        addons = DEFAULT_ADDONS.get(menu["kategori"], [])
        nama_addon = [a["nama"] for a in addons if a["id"] in line["addons"]]
        sub = ", ".join(nama_addon) if nama_addon else menu["deskripsi_singkat"]
        icon_default = (
            ft.Icons.LOCAL_CAFE_OUTLINED
            if menu["kategori"] == "Minuman"
            else ft.Icons.FASTFOOD_OUTLINED
        )
        return ft.Container(
            bgcolor=CARD_BG,
            border_radius=20,
            padding=12,
            shadow=soft_shadow(),
            content=ft.Row(
                spacing=12,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=76,
                        content=load_gambar_atau_placeholder(
                            menu["gambar"], height=76, icon_name=icon_default, border_radius=16
                        ),
                    ),
                    ft.Column(
                        expand=True,
                        spacing=3,
                        tight=True,
                        controls=[
                            ft.Text(menu["nama"], size=13, weight=ft.FontWeight.BOLD,
                                    color=TEXT_DARK, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
                            ft.Text(sub, size=10, color=TEXT_MUTED, max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS),
                            ft.Text(format_rp(harga_satuan(line) * line["qty"]), size=13,
                                    weight=ft.FontWeight.BOLD, color=ORDER_GREEN),
                        ],
                    ),
                    ft.Row(
                        tight=True,
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                width=30, height=30, border_radius=15, bgcolor="#F0EDE6",
                                alignment=ft.Alignment.CENTER,
                                on_click=lambda e, i=idx: ubah_qty_cart(i, -1),
                                content=ft.Icon(ft.Icons.REMOVE, size=16, color=TEXT_MUTED),
                            ),
                            ft.Text(str(line["qty"]), size=14, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                            ft.Container(
                                width=30, height=30, border_radius=15, bgcolor=ORDER_GREEN,
                                alignment=ft.Alignment.CENTER,
                                on_click=lambda e, i=idx: ubah_qty_cart(i, 1),
                                content=ft.Icon(ft.Icons.ADD, size=16, color=CARD_BG),
                            ),
                        ],
                    ),
                ],
            ),
        )

    def baris_ringkasan(label: str, nilai: str):
        return ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text(label, size=13, color=TEXT_MUTED),
                ft.Text(nilai, size=13, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
            ],
        )

    def build_cart_view():
        cart = state["cart"]
        subtotal, ongkir, diskon, total = hitung_ringkasan(cart, state["promo"])

        header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    spacing=14,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=40, height=40, border_radius=20, bgcolor=CARD_BG,
                            shadow=soft_shadow(), alignment=ft.Alignment.CENTER,
                            on_click=tutup_keranjang,
                            content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
                        ),
                        ft.Text("Keranjang", font_family=FONT_HEADER, size=24,
                                weight=ft.FontWeight.BOLD, color=ORDER_GREEN),
                    ],
                ),
                ft.Container(
                    width=40, height=40, border_radius=20, bgcolor=CARD_BG,
                    shadow=soft_shadow(), alignment=ft.Alignment.CENTER,
                    on_click=kosongkan_cart,
                    content=ft.Icon(ft.Icons.DELETE_OUTLINE, size=20, color=TEXT_DARK),
                ),
            ],
        )

        controls = [header, info_area]

        if not cart:
            controls.append(
                ft.Container(
                    height=300,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        tight=True,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED, size=48, color=TEXT_MUTED),
                            ft.Text("Keranjang masih kosong", size=13, color=TEXT_MUTED),
                        ],
                    ),
                )
            )
        else:
            controls.extend(buat_kartu_cart(i, l) for i, l in enumerate(cart))

            controls.append(
                ft.Container(
                    bgcolor=CARD_BG, border_radius=16, shadow=soft_shadow(),
                    padding=ft.Padding.symmetric(horizontal=12, vertical=10),
                    content=ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=12,
                        controls=[
                            ft.Container(
                                width=36, height=36, border_radius=10, bgcolor="#FBF3E3",
                                alignment=ft.Alignment.CENTER,
                                content=ft.Icon(ft.Icons.CONFIRMATION_NUMBER_OUTLINED, size=18, color=GOLD_ACCENT),
                            ),
                            ft.Text(
                                f"Promo {PROMO_PERSEN}% aktif" if state["promo"] else "Kode promo",
                                size=14, color=TEXT_DARK, expand=True,
                            ),
                            ft.Container(
                                padding=ft.Padding.symmetric(horizontal=22, vertical=9),
                                border_radius=20, bgcolor=ORDER_GREEN,
                                on_click=toggle_promo,
                                content=ft.Text("Lepas" if state["promo"] else "Pakai",
                                                size=13, weight=ft.FontWeight.BOLD, color=CARD_BG),
                            ),
                        ],
                    ),
                )
            )

            ringkasan = [
                baris_ringkasan("Subtotal", format_rp(subtotal)),
                baris_ringkasan("Ongkos Kirim", format_rp(ongkir)),
            ]
            if diskon:
                ringkasan.append(baris_ringkasan(f"Diskon {PROMO_PERSEN}%", f"-{format_rp(diskon)}"))
            ringkasan.append(ft.Divider(height=1, color=BORDER_LIGHT))
            ringkasan.append(
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Total", size=15, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                        ft.Text(format_rp(total), size=20, weight=ft.FontWeight.BOLD, color=GOLD_ACCENT),
                    ],
                )
            )
            controls.append(
                ft.Container(
                    bgcolor=CARD_BG, border_radius=20, shadow=soft_shadow(), padding=16,
                    content=ft.Column(spacing=10, controls=ringkasan),
                )
            )

        aktif = bool(cart)
        detail_bottom_area.content = ft.Container(
            height=50,
            border_radius=25,
            bgcolor=ORDER_GREEN if aktif else ft.Colors.with_opacity(0.39, ORDER_GREEN),
            alignment=ft.Alignment.CENTER,
            on_click=checkout if aktif else None,
            content=ft.Row(
                tight=True,
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text("Pembayaran", size=15, weight=ft.FontWeight.BOLD,
                            color=CARD_BG if aktif else TEXT_DARK),
                    ft.Icon(ft.Icons.ARROW_FORWARD, size=18,
                            color=CARD_BG if aktif else TEXT_DARK),
                ],
            ),
        )
        return controls

    def refresh_tab_aktif():
        if state["tab"] == "menu":
            render_menu_section_header()
            refresh_menu_view()
        else:
            render_section_header()
            refresh_grid_menu()

    def toggle_sort_panel(e):
        state["show_sort"] = not state["show_sort"]
        render_sort_panel()
        sort_panel_area.update()

    def pilih_sort(mode: str):
        state["sort_mode"] = mode
        render_sort_panel()
        refresh_tab_aktif()
        page.update()

    def pilih_kategori(kat: str):
        state["kategori"] = kat
        render_kategori_row()
        refresh_tab_aktif()
        page.update()

    def reset_filter(e):
        state["kategori"] = "Semua"
        state["keyword"] = ""
        state["sort_mode"] = "populer"
        search_field.value = ""
        state["show_notif"] = False
        tampilkan_info("")
        render_kategori_row()
        render_sort_panel()
        refresh_tab_aktif()
        page.update()

    def toggle_lokasi_panel(e):
        state["show_lokasi"] = not state["show_lokasi"]
        render_lokasi_panel()
        page.update()

    def pilih_lokasi(lok: str):
        state["lokasi"] = lok
        state["show_lokasi"] = False
        render_content()
        page.update()

    def toggle_menu_search(e):
        state["show_menu_search"] = not state["show_menu_search"]
        if not state["show_menu_search"]:
            state["show_sort"] = False
        render_sort_panel()
        render_menu_search_panel()
        page.update()

    def toggle_notif(e):
        state["show_notif"] = not state["show_notif"]
        tampilkan_info("Belum ada notifikasi baru saat ini." if state["show_notif"] else "")
        page.update()

    def toggle_menu_show_all(e):
        state["menu_show_all"] = not state["menu_show_all"]
        render_menu_section_header()
        refresh_menu_view()
        page.update()

    def buat_ikon_keranjang_badge(icon_color: str, size: int = 24, badge_bg: str = PRIMARY_GREEN, badge_fg: str = CARD_BG):
        jml = total_item_cart(state["cart"])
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

    def buat_search_bar():
        kotak_cari = ft.Container(
            expand=True,
            height=46,
            bgcolor=CARD_BG,
            border_radius=24,
            padding=ft.Padding.symmetric(horizontal=14),
            shadow=soft_shadow(),
            content=ft.Row(
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=6,
                controls=[
                    ft.Icon(ft.Icons.SEARCH, color=TEXT_DARK, size=20),
                    ft.Container(expand=True, content=search_field),
                ],
            ),
        )
        tombol_filter = ft.Container(
            width=46,
            height=46,
            border_radius=23,
            bgcolor=CARD_BG,
            shadow=soft_shadow(),
            alignment=ft.Alignment.CENTER,
            on_click=toggle_sort_panel,
            content=ft.Icon(ft.Icons.TUNE, color=TEXT_DARK, size=20),
        )
        return ft.Row(spacing=10, controls=[kotak_cari, tombol_filter])

    def render_sort_panel():
        opsi = [
            ("populer", "Populer"),
            ("abjad", "A–Z"),
            ("harga_asc", "Termurah"),
            ("harga_desc", "Termahal"),
        ]
        chips = []
        for key, label in opsi:
            aktif = state["sort_mode"] == key
            chips.append(
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                    border_radius=16,
                    bgcolor=PRIMARY_GREEN if aktif else CARD_BG,
                    border=ft.Border.all(
                        1, GOLD_ACCENT if aktif else BORDER_LIGHT
                    ),
                    on_click=lambda e, m=key: pilih_sort(m),
                    content=ft.Text(
                        label,
                        size=12,
                        color=GOLD_ACCENT if aktif else TEXT_DARK,
                        weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.NORMAL,
                    ),
                )
            )
        sort_panel_area.visible = state["show_sort"]
        sort_panel_area.content = ft.Row(
            scroll=ft.ScrollMode.AUTO,
            spacing=8,
            controls=chips,
        )

    def buat_hero_banner():
        banner_rel = None
        for nama in ("image/benner.jpg",):
            if os.path.exists(os.path.join(ASSETS_DIR, nama)):
                banner_rel = nama
                break

        if banner_rel:
            return ft.Container(
                border_radius=16,
                bgcolor=CARD_BG,
                padding=ft.Padding.all(0),
                shadow=soft_shadow(),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                on_click=reset_filter,
                content=ft.Row(
                    spacing=0,
                    controls=[
                        ft.Image(
                            src=banner_rel,
                            fit=ft.BoxFit.FIT_WIDTH,
                            expand=True,
                        )
                    ],
                ),
            )

        return ft.Container(
            border_radius=16,
            bgcolor=CARD_BG,
            shadow=soft_shadow(),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Column(
                spacing=0,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.Container(
                        height=168,
                        padding=16,
                        gradient=ft.LinearGradient(
                            begin=ft.Alignment.CENTER_LEFT,
                            end=ft.Alignment.CENTER_RIGHT,
                            colors=["#0E1813", "#193829"],
                        ),
                        content=ft.Column(
                            spacing=4,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text("K5FooD", size=12, italic=True, color=GOLD_ACCENT, weight=ft.FontWeight.BOLD),
                                ft.Text("TASTE OF TRADITION.\nMODERN DELIVERY.", size=16, weight=ft.FontWeight.BOLD, color=CARD_BG),
                                ft.Text("AUTHENTIC MEMORIES.", size=16, weight=ft.FontWeight.BOLD, color=GOLD_ACCENT),
                            ],
                        ),
                    ),
                ],
            ),
        )

    def render_kategori_row():
        items = []
        for nama_kat, icon_kat in KATEGORI_LIST:
            aktif = state["kategori"] == nama_kat
            lingkaran = ft.Container(
                width=54,
                height=54,
                border_radius=27,
                bgcolor=PRIMARY_GREEN if aktif else CARD_BG,
                border=ft.Border.all(2, GOLD_ACCENT) if aktif else None,
                shadow=None if aktif else soft_shadow(),
                alignment=ft.Alignment.CENTER,
                content=ft.Icon(
                    icon_kat,
                    size=24,
                    color=GOLD_ACCENT if aktif else TEXT_DARK,
                ),
            )
            items.append(
                ft.Container(
                    on_click=lambda e, k=nama_kat: pilih_kategori(k),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=4,
                        tight=True,
                        controls=[
                            lingkaran,
                            ft.Text(
                                nama_kat,
                                size=12,
                                color=TEXT_DARK,
                                weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.NORMAL,
                            ),
                        ],
                    ),
                )
            )
        kategori_area.content = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=items,
        )

    def render_section_header():
        judul = (
            "MAKANAN POPULER"
            if state["kategori"] == "Semua"
            else f"MENU {state['kategori'].upper()}"
        )
        section_header_area.content = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    judul,
                    font_family=FONT_HEADER,
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_DARK,
                ),
                ft.Container(
                    padding=4,
                    on_click=reset_filter,
                    content=ft.Text("Lihat semua →", size=12, color=TEXT_DARK),
                ),
            ],
        )

    def buat_kartu_menu(item: dict):
        icon_default = (
            ft.Icons.LOCAL_CAFE_OUTLINED
            if item["kategori"] == "Minuman"
            else ft.Icons.FASTFOOD_OUTLINED
        )
        return ft.Container(
            expand=True,
            bgcolor=CARD_BG,
            border_radius=16,
            padding=8,
            shadow=soft_shadow(),
            on_click=lambda e, m=item: buka_detail(m),  # [BARU Detail Menu]
            content=ft.Column(
                spacing=4,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    load_gambar_atau_placeholder(
                        item["gambar"],
                        height=96,
                        icon_name=icon_default,
                        border_radius=12,
                    ),
                    ft.Text(
                        item["nama"],
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color=TEXT_DARK,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Container(
                        height=34,
                        content=ft.Text(
                            item["deskripsi_singkat"],
                            size=11,
                            color=TEXT_MUTED,
                            max_lines=2,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                    ),
                    ft.Row(
                        spacing=3,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(ft.Icons.STAR, size=14, color=GOLD_ACCENT),
                            ft.Text(item["rating"], size=11, color=TEXT_DARK, weight=ft.FontWeight.W_600),
                            ft.Text(f"({item['ulasan']})", size=11, color=TEXT_MUTED),
                        ],
                    ),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Text(format_rp(item["harga"]), size=14, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                            ft.Container(
                                width=32,
                                height=32,
                                border_radius=16,
                                bgcolor=PRIMARY_GREEN,
                                alignment=ft.Alignment.CENTER,
                                on_click=lambda e, m=item: tambah_ke_cart(m),
                                content=ft.Icon(ft.Icons.ADD, size=18, color=CARD_BG),
                            ),
                        ],
                    ),
                ],
            ),
        )

    def buat_baris_grid(data: list) -> list:
        if not data:
            return [
                ft.Container(
                    padding=20,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text("Menu tidak ditemukan.", size=13, color=TEXT_MUTED),
                )
            ]
        hasil_baris = []
        for i in range(0, len(data), 2):
            baris = [buat_kartu_menu(data[i])]
            if i + 1 < len(data):
                baris.append(buat_kartu_menu(data[i + 1]))
            else:
                baris.append(ft.Container(expand=True))
            hasil_baris.append(
                ft.Row(spacing=12, vertical_alignment=ft.CrossAxisAlignment.START, controls=baris)
            )
        return hasil_baris

    def refresh_grid_menu():
        data = ambil_menu_terfilter()
        grid_area.controls.clear()
        grid_area.controls.extend(buat_baris_grid(data))

    # Komponen khusus layar Menu
    def buat_avatar_menu():
        avatar_rel = None
        for nama in ("image/avatar.jpg", "image/avatar.png"):
            if os.path.exists(os.path.join(ASSETS_DIR, nama)):
                avatar_rel = nama
                break
        if avatar_rel:
            return ft.Container(
                width=42,
                height=42,
                border_radius=21,
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.Image(src=avatar_rel, width=42, height=42, fit=ft.BoxFit.COVER),
            )
        return ft.Container(
            width=42,
            height=42,
            border_radius=21,
            bgcolor="#E6DFD3",
            alignment=ft.Alignment.CENTER,
            content=ft.Icon(ft.Icons.PERSON, size=24, color=PRIMARY_GREEN),
        )

    def buat_menu_top_row():
        lokasi_info = ft.Container(
            expand=True,
            on_click=toggle_lokasi_panel,
            content=ft.Column(
                spacing=1,
                tight=True,
                controls=[
                    ft.Text("LOKASI PENGANTARAN", size=10, color=TEXT_MUTED, weight=ft.FontWeight.W_600),
                    ft.Row(
                        spacing=2,
                        tight=True,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                state["lokasi"],
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color=TEXT_DARK,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, size=18, color=TEXT_DARK),
                        ],
                    ),
                ],
            ),
        )

        tombol_search = ft.Container(
            width=40,
            height=40,
            border_radius=20,
            bgcolor=PRIMARY_GREEN if state["show_menu_search"] else CARD_BG,
            shadow=soft_shadow(),
            alignment=ft.Alignment.CENTER,
            on_click=toggle_menu_search,
            content=ft.Icon(
                ft.Icons.SEARCH,
                size=20,
                color=GOLD_ACCENT if state["show_menu_search"] else TEXT_DARK,
            ),
        )

        tombol_notif = ft.Container(
            width=40,
            height=40,
            border_radius=20,
            bgcolor=CARD_BG,
            shadow=soft_shadow(),
            on_click=toggle_notif,
            content=ft.Stack(
                width=40,
                height=40,
                controls=[
                    ft.Container(
                        width=40,
                        height=40,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Icon(ft.Icons.NOTIFICATIONS_OUTLINED, size=20, color=TEXT_DARK),
                    ),
                    ft.Container(
                        right=8,
                        top=8,
                        width=8,
                        height=8,
                        border_radius=4,
                        bgcolor=GOLD_ACCENT,
                    ),
                ],
            ),
        )

        return ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[buat_avatar_menu(), lokasi_info, tombol_search, tombol_notif],
        )

    def render_lokasi_panel():
        if not state["show_lokasi"]:
            lokasi_panel_area.visible = False
            lokasi_panel_area.content = None
            return
        chips = []
        for lok in LOKASI_LIST:
            aktif = state["lokasi"] == lok
            chips.append(
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                    border_radius=16,
                    bgcolor=PRIMARY_GREEN if aktif else CARD_BG,
                    border=ft.Border.all(1, GOLD_ACCENT if aktif else BORDER_LIGHT),
                    on_click=lambda e, l=lok: pilih_lokasi(l),
                    content=ft.Text(
                        lok,
                        size=12,
                        color=GOLD_ACCENT if aktif else TEXT_DARK,
                        weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.NORMAL,
                    ),
                )
            )
        lokasi_panel_area.visible = True
        lokasi_panel_area.content = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=8, controls=chips)

    def render_menu_search_panel():
        if not state["show_menu_search"]:
            menu_search_area.visible = False
            menu_search_area.content = None
            return
        menu_search_area.visible = True
        menu_search_area.content = ft.Column(spacing=8, controls=[buat_search_bar(), sort_panel_area])

    def render_menu_section_header():
        if state["menu_show_all"]:
            kecil = "KATALOG LENGKAP"
            besar = "Semua Menu" if state["kategori"] == "Semua" else f"Menu {state['kategori']}"
            label_kanan = "Tampilan slide ←"
        else:
            kecil = "KURASI ISTIMEWA"
            besar = "Restoran Teratas" if state["kategori"] == "Semua" else f"Menu {state['kategori']}"
            label_kanan = "Lihat Semua →"

        menu_section_header_area.content = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.END,
            controls=[
                ft.Column(
                    spacing=1,
                    tight=True,
                    controls=[
                        ft.Text(kecil, size=10, color=GOLD_ACCENT, weight=ft.FontWeight.BOLD),
                        ft.Text(besar, font_family=FONT_HEADER, size=17, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                    ],
                ),
                ft.Container(
                    padding=ft.Padding.only(left=4, right=4, bottom=2),
                    on_click=toggle_menu_show_all,
                    content=ft.Text(label_kanan, size=12, color=TEXT_DARK),
                ),
            ],
        )

    def buat_kartu_teratas(item: dict):
        icon_default = (
            ft.Icons.LOCAL_CAFE_OUTLINED
            if item["kategori"] == "Minuman"
            else ft.Icons.FASTFOOD_OUTLINED
        )
        badge_text = item.get("badge", "Favorit")
        is_chef = badge_text == "Pilihan Chef"
        badge_icon = ft.Icons.WORKSPACE_PREMIUM_OUTLINED if is_chef else ft.Icons.LOCAL_FIRE_DEPARTMENT
        badge_color = GOLD_ACCENT if is_chef else "#D96B27"

        foto_stack = ft.Stack(
            width=264,
            height=168,
            controls=[
                ft.Container(
                    width=264,
                    height=168,
                    content=load_gambar_atau_placeholder(item["gambar"], height=168, icon_name=icon_default, border_radius=0),
                ),
                ft.Container(
                    left=12,
                    top=12,
                    bgcolor=CARD_BG,
                    border_radius=14,
                    padding=ft.Padding.symmetric(horizontal=9, vertical=4),
                    shadow=soft_shadow(),
                    content=ft.Row(
                        tight=True,
                        spacing=4,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(badge_icon, size=13, color=badge_color),
                            ft.Text(badge_text, size=11, color=TEXT_DARK, weight=ft.FontWeight.W_600),
                        ],
                    ),
                ),
                ft.Container(
                    right=12,
                    top=12,
                    bgcolor=CARD_BG,
                    border_radius=14,
                    padding=ft.Padding.symmetric(horizontal=9, vertical=4),
                    shadow=soft_shadow(),
                    content=ft.Row(
                        tight=True,
                        spacing=3,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(ft.Icons.STAR, size=13, color=GOLD_ACCENT),
                            ft.Text(item["rating"], size=11, color=TEXT_DARK, weight=ft.FontWeight.BOLD),
                            ft.Text(f"({item['ulasan']})", size=10, color=TEXT_MUTED),
                        ],
                    ),
                ),
            ],
        )

        return ft.Container(
            width=264,
            bgcolor=CARD_BG,
            border_radius=20,
            shadow=soft_shadow(),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            on_click=lambda e, m=item: buka_detail(m),  # [BARU Detail Menu]
            content=ft.Column(
                spacing=0,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    foto_stack,
                    ft.Container(
                        padding=ft.Padding.only(left=14, right=14, top=12, bottom=14),
                        content=ft.Column(
                            spacing=4,
                            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                            controls=[
                                ft.Row(
                                    spacing=4,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[
                                        ft.Icon(ft.Icons.LOCATION_ON_OUTLINED, size=13, color=GOLD_ACCENT),
                                        ft.Text(
                                            f"{item.get('lokasi', 'Bandung')} • {item.get('waktu', '10 mnt')}",
                                            size=11,
                                            color=TEXT_DARK,
                                            weight=ft.FontWeight.W_500,
                                        ),
                                    ],
                                ),
                                ft.Text(
                                    item["nama"],
                                    size=18,
                                    weight=ft.FontWeight.BOLD,
                                    color=TEXT_DARK,
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                ft.Text(
                                    item.get("tag", item["kategori"]),
                                    size=11,
                                    color=TEXT_MUTED,
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                ft.Container(height=6),
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[
                                        ft.Column(
                                            spacing=0,
                                            tight=True,
                                            controls=[
                                                ft.Text("Mulai dari", size=10, color=TEXT_MUTED),
                                                ft.Text(format_rp(item["harga"]), size=16, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                                            ],
                                        ),
                                        ft.Container(
                                            width=40,
                                            height=40,
                                            border_radius=20,
                                            bgcolor=PRIMARY_GREEN,
                                            alignment=ft.Alignment.CENTER,
                                            on_click=lambda e, m=item: tambah_ke_cart(m),
                                            content=ft.Icon(ft.Icons.ADD, size=22, color=GOLD_ACCENT),
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ),
                ],
            ),
        )

    def refresh_menu_view():
        data = ambil_menu_terfilter()
        menu_list_area.controls.clear()

        if state["menu_show_all"]:
            menu_list_area.controls.extend(buat_baris_grid(data))
            return

        if not data:
            menu_list_area.controls.append(
                ft.Container(
                    padding=20,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text("Menu tidak ditemukan.", size=13, color=TEXT_MUTED),
                )
            )
            return

        menu_row.controls = [
            ft.Container(
                padding=ft.Padding.only(left=2, right=2, bottom=14),
                content=buat_kartu_teratas(m),
            )
            for m in data
        ]
        menu_list_area.controls.append(menu_carousel)

    # ==========================================================
    # [BARU Detail Menu] Layar Detail Menu + Pilihan Tambahan
    # ==========================================================
    def build_detail_view():
        item = state["detail_item"]
        if not item:
            return []

        addons = DEFAULT_ADDONS.get(item["kategori"], [])
        harga_addon_satuan = sum(
            a["harga"] for a in addons if a["id"] in state["detail_addons"]
        )
        qty = state["detail_qty"]
        harga_tampil = (item["harga"] + harga_addon_satuan) * (qty if qty > 0 else 1)
        is_fav = item["id"] in state["favorit"]
        icon_default = (
            ft.Icons.LOCAL_CAFE_OUTLINED
            if item["kategori"] == "Minuman"
            else ft.Icons.FASTFOOD_OUTLINED
        )

        fav_icon = ft.Icon(
            ft.Icons.FAVORITE,
            size=20,
            color=HEART_LIKED if is_fav else ORDER_GREEN,
        )
        fav_btn = ft.Container(
            right=16,
            bottom=0,
            width=40,
            height=40,
            border_radius=20,
            bgcolor=CARD_BG,
            shadow=soft_shadow(),
            alignment=ft.Alignment.CENTER,
            scale=1.0,
            animate_scale=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
            content=fav_icon,
        )
        fav_btn.on_click = (
            lambda e, mid=item["id"], ic=fav_icon, bt=fav_btn: toggle_favorit(mid, ic, bt)
        )

        # Bagian foto atas + tombol back, keranjang badge, indikator slide, rating, favorit
        hero = ft.Stack(
            height=275,
            controls=[
                ft.Container(
                    height=256,
                    border_radius=ft.BorderRadius.only(bottom_left=24, bottom_right=24),
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=load_gambar_atau_placeholder(
                        item["gambar"],
                        height=256,
                        icon_name=icon_default,
                        border_radius=0,
                    ),
                ),
                # Tombol Back (<)
                ft.Container(
                    left=16,
                    top=14,
                    width=38,
                    height=38,
                    border_radius=19,
                    bgcolor=CARD_BG,
                    shadow=soft_shadow(),
                    alignment=ft.Alignment.CENTER,
                    on_click=tutup_detail,
                    content=ft.Icon(ft.Icons.CHEVRON_LEFT, size=24, color=TEXT_DARK),
                ),
                # Tombol Keranjang + badge
                ft.Container(
                    right=16,
                    top=14,
                    width=40,
                    height=40,
                    border_radius=20,
                    bgcolor=CARD_BG,
                    shadow=soft_shadow(),
                    alignment=ft.Alignment.CENTER,
                    on_click=lambda e: pindah_tab("keranjang"),
                    content=buat_ikon_keranjang_badge(
                        TEXT_DARK,
                        size=20,
                        badge_bg="#F2D37E",
                        badge_fg=TEXT_DARK,
                    ),
                ),
                # Indikator 3 titik slide
                ft.Container(
                    bottom=30,
                    left=0,
                    right=0,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Row(
                        tight=True,
                        spacing=6,
                        controls=[
                            ft.Container(width=7, height=7, border_radius=4, bgcolor=CARD_BG),
                            ft.Container(
                                width=7,
                                height=7,
                                border_radius=4,
                                bgcolor=ft.Colors.with_opacity(0.45, CARD_BG),
                            ),
                            ft.Container(
                                width=7,
                                height=7,
                                border_radius=4,
                                bgcolor=ft.Colors.with_opacity(0.45, CARD_BG),
                            ),
                        ],
                    ),
                ),
                # Pil rating kiri bawah
                ft.Container(
                    left=16,
                    bottom=4,
                    bgcolor=CARD_BG,
                    border_radius=16,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                    shadow=soft_shadow(),
                    content=ft.Row(
                        tight=True,
                        spacing=4,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(ft.Icons.STAR, size=14, color=GOLD_ACCENT),
                            ft.Text(item["rating"], size=12, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                            ft.Text(f"({item['ulasan']})", size=11, color=TEXT_MUTED),
                        ],
                    ),
                ),
                fav_btn,
            ],
        )

        # Harga & Stepper Jumlah
        harga_num = f"{harga_tampil:,.0f}".replace(",", ".")
        baris_harga_qty = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.END,
            controls=[
                ft.Column(
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text("HARGA", size=10, color=TEXT_MUTED, weight=ft.FontWeight.W_600),
                        ft.Text(
                            spans=[
                                ft.TextSpan(
                                    "Rp ",
                                    style=ft.TextStyle(size=16, color=GOLD_ACCENT, weight=ft.FontWeight.BOLD),
                                ),
                                ft.TextSpan(
                                    harga_num,
                                    style=ft.TextStyle(size=28, color=ORDER_GREEN, weight=ft.FontWeight.BOLD),
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Column(
                    spacing=4,
                    horizontal_alignment=ft.CrossAxisAlignment.END,
                    tight=True,
                    controls=[
                        ft.Text("JUMLAH", size=10, color=TEXT_MUTED, weight=ft.FontWeight.W_600),
                        ft.Container(
                            bgcolor=CARD_BG,
                            border_radius=24,
                            padding=ft.Padding.symmetric(horizontal=6, vertical=4),
                            border=ft.Border.all(1, BORDER_LIGHT),
                            content=ft.Row(
                                tight=True,
                                spacing=12,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Container(
                                        width=28,
                                        height=28,
                                        border_radius=14,
                                        bgcolor="#F0EDE6",
                                        alignment=ft.Alignment.CENTER,
                                        on_click=lambda e: ubah_qty_detail(-1),
                                        content=ft.Icon(ft.Icons.REMOVE, size=16, color=TEXT_DARK),
                                    ),
                                    ft.Text(
                                        str(qty),
                                        size=14,
                                        weight=ft.FontWeight.BOLD,
                                        color=TEXT_DARK,
                                    ),
                                    ft.Container(
                                        width=28,
                                        height=28,
                                        border_radius=14,
                                        bgcolor=ORDER_GREEN,
                                        alignment=ft.Alignment.CENTER,
                                        on_click=lambda e: ubah_qty_detail(1),
                                        content=ft.Icon(ft.Icons.ADD, size=16, color=CARD_BG),
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
            ],
        )

        # Daftar Pilihan Tambahan
        addon_cards = []
        for add in addons:
            dipilih = add["id"] in state["detail_addons"]
            addon_cards.append(
                ft.Container(
                    bgcolor=CARD_BG,
                    border_radius=16,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=10),
                    border=ft.Border.all(1.5 if dipilih else 1, ORDER_GREEN if dipilih else BORDER_LIGHT),
                    on_click=lambda e, aid=add["id"]: toggle_addon(aid),
                    content=ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=12,
                        controls=[
                            ft.Container(
                                width=46,
                                height=46,
                                border_radius=23,
                                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                bgcolor="#EFEAE0",
                                alignment=ft.Alignment.CENTER,
                                content=(
                                    ft.Image(src=add["gambar"], width=46, height=46, fit=ft.BoxFit.COVER)
                                    if os.path.exists(os.path.join(ASSETS_DIR, add["gambar"]))
                                    else ft.Icon(ft.Icons.RESTAURANT_MENU, size=20, color=TEXT_MUTED)
                                ),
                            ),
                            ft.Column(
                                expand=True,
                                spacing=2,
                                tight=True,
                                controls=[
                                    ft.Text(add["nama"], size=13, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                                    ft.Text(f"+{format_rp(add['harga'])}", size=11, color=TEXT_MUTED),
                                ],
                            ),
                            ft.Container(
                                width=22,
                                height=22,
                                border_radius=11,
                                bgcolor=ORDER_GREEN if dipilih else CARD_BG,
                                border=ft.Border.all(1.5, ORDER_GREEN if dipilih else "#C8C8C8"),
                                alignment=ft.Alignment.CENTER,
                                content=(
                                    ft.Icon(ft.Icons.CHECK, size=14, color=CARD_BG)
                                    if dipilih
                                    else None
                                ),
                            ),
                        ],
                    ),
                )
            )

        body_detail = ft.Container(
            padding=ft.Padding.only(left=16, right=16, top=8, bottom=16),
            content=ft.Column(
                spacing=12,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.Text(
                        item["nama"],
                        font_family=FONT_HEADER,
                        size=22,
                        weight=ft.FontWeight.BOLD,
                        color=ORDER_GREEN,
                    ),
                    ft.Text(
                        item.get("deskripsi_lengkap", item["deskripsi_singkat"]),
                        size=12,
                        color=TEXT_MUTED,
                    ),
                    baris_harga_qty,
                    ft.Container(height=2),
                    ft.Text("Pilihan Tambahan", size=14, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                    ft.Column(spacing=10, controls=addon_cards),
                ],
            ),
        )

        # Tombol Order bawah: off = #1F3D2B opacity 39%, aktif = #1F3D2B solid
        order_aktif = qty > 0
        detail_bottom_area.content = ft.Container(
            height=50,
            border_radius=25,
            bgcolor=ORDER_GREEN if order_aktif else ft.Colors.with_opacity(0.39, ORDER_GREEN),
            alignment=ft.Alignment.CENTER,
            on_click=submit_order_detail if order_aktif else None,
            content=ft.Row(
                tight=True,
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        "Order",
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color=CARD_BG if order_aktif else TEXT_DARK,
                    ),
                    ft.Icon(
                        ft.Icons.ARROW_FORWARD,
                        size=18,
                        color=CARD_BG if order_aktif else TEXT_DARK,
                    ),
                ],
            ),
        )

        return [hero, body_detail]

    def render_header():
        header_area.content = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.IconButton(
                    icon=ft.Icons.MENU,
                    icon_color=TEXT_DARK,
                    on_click=lambda e: on_back() if on_back else None,
                ),
                ft.Text(
                    "K5FooD",
                    font_family=FONT_HEADER,
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_DARK,
                ),
                ft.Container(
                    padding=6,
                    on_click=lambda e: pindah_tab("keranjang"),
                    content=buat_ikon_keranjang_badge(TEXT_DARK, size=24),
                ),
            ],
        )

    def render_content():
        # [BARU Cart] Detail & Keranjang sama-sama layar penuh (tanpa header & bottom nav)
        is_detail = state["tab"] == "detail"
        is_cart = state["tab"] == "keranjang"
        full = is_detail or is_cart
        header_area.visible = not full
        bottom_nav_area.visible = not full
        detail_bottom_area.visible = full

        if is_cart:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_cart_view()
            return

        if is_detail:
            content_wrapper.padding = ft.Padding.all(0)
            content_area.spacing = 0
            content_area.controls = build_detail_view()
            return

        content_wrapper.padding = ft.Padding.only(left=16, right=16, top=2, bottom=10)
        content_area.spacing = 10

        if state["tab"] == "beranda":
            menu_search_area.content = None
            menu_search_area.visible = False
            lokasi_panel_area.content = None
            lokasi_panel_area.visible = False
            render_sort_panel()
            render_kategori_row()
            render_section_header()
            refresh_grid_menu()
            content_area.controls = [
                buat_search_bar(),
                sort_panel_area,
                buat_hero_banner(),
                kategori_area,
                section_header_area,
                info_area,
                grid_area,
            ]
        elif state["tab"] == "menu":
            render_lokasi_panel()
            render_sort_panel()
            render_menu_search_panel()
            render_kategori_row()
            render_menu_section_header()
            refresh_menu_view()
            content_area.controls = [
                buat_menu_top_row(),
                lokasi_panel_area,
                menu_search_area,
                info_area,
                kategori_area,
                menu_section_header_area,
                menu_list_area,
            ]
        elif state["tab"] == "profile":
            content_area.controls = [
                ft.Container(height=160),
                ft.Text("Profile", font_family=FONT_HEADER, size=18, weight=ft.FontWeight.BOLD, color=TEXT_DARK, text_align=ft.TextAlign.CENTER),
                ft.Text("Mode demonstrasi tanpa login (sesuai PRD Rev 1.1).", size=13, color=TEXT_MUTED, text_align=ft.TextAlign.CENTER),
            ]

    def render_bottom_nav():
        daftar_tab = [
            ("beranda", "Beranda", ft.Icons.HOME),
            ("menu", "Menu", ft.Icons.RESTAURANT),
            ("keranjang", "Keranjang", ft.Icons.SHOPPING_CART_OUTLINED),
            ("profile", "Profile", ft.Icons.PERSON_OUTLINE),
        ]
        tombol_tab = []
        for key, label, ikon in daftar_tab:
            aktif = state["tab"] == key
            warna = GOLD_ACCENT if aktif else TEXT_MUTED
            visual_ikon = (
                buat_ikon_keranjang_badge(warna, size=22)
                if key == "keranjang"
                else ft.Container(
                    height=30,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ikon, color=warna, size=22),
                )
            )
            tombol_tab.append(
                ft.Container(
                    expand=True,
                    on_click=lambda e, k=key: pindah_tab(k),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=2,
                        tight=True,
                        controls=[
                            visual_ikon,
                            ft.Text(label, size=11, color=warna, weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.NORMAL),
                        ],
                    ),
                )
            )
        bottom_nav_area.content = ft.Row(controls=tombol_tab)

    def pindah_tab(tab_baru: str):
        # [BARU Cart] Semua ikon keranjang diarahkan ke layar keranjang penuh
        if tab_baru == "keranjang":
            buka_keranjang()
            return
        state["tab"] = tab_baru
        state["detail_item"] = None
        state["show_notif"] = False
        state["show_sort"] = False
        tampilkan_info("")
        page.title = f"K5FooD - {tab_baru.capitalize()}"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    render_header()
    render_content()
    render_bottom_nav()

    page.add(
        ft.Column(
            expand=True,
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                header_area,
                content_wrapper,
                detail_bottom_area,
                bottom_nav_area,
            ],
        )
    )