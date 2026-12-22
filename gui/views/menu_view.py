import os
import flet as ft

from gui.theme import (
    ASSETS_DIR,
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    GOLD_ACCENT,
    HEART_LIKED,
    LOKASI_LIST,
    ORDER_GREEN,
    PRIMARY_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    format_rp,
    soft_shadow,
)

STAR_GOLD = "#EAB308"
GOLD_ICON_ACTIVE = "#F3D37A"

KATEGORI_ITEMS = [
    ("Semua", ft.Icons.GRID_VIEW_OUTLINED),
    ("Makanan", ft.Icons.RAMEN_DINING_OUTLINED),
    ("Minuman", ft.Icons.LOCAL_DRINK_OUTLINED),
    ("Snack", ft.Icons.COOKIE_OUTLINED),
]

SORT_OPTIONS = [
    ("populer", "Populer"),
    ("termurah", "Termurah"),
    ("termahal", "Termahal"),
    ("rating", "Rating"),
]


def _cari_gambar_menu(item: dict):
    kandidat = (
        item.get("gambar")
        or item.get("image")
        or item.get("foto")
        or item.get("img")
    )
    if not kandidat:
        return None
    if os.path.isabs(kandidat) and os.path.exists(kandidat):
        return kandidat
    path_assets = os.path.join(ASSETS_DIR, kandidat)
    if os.path.exists(path_assets):
        return kandidat
    if os.path.exists(kandidat):
        return kandidat
    return None


def _gambar_atau_placeholder(item: dict, height: float, border_radius):
    src = _cari_gambar_menu(item)
    if src:
        return ft.Container(
            height=height,
            border_radius=border_radius,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            bgcolor="#F1ECE2",
            content=ft.Image(
                src=src,
                width=float("inf"),
                height=height,
                fit=ft.BoxFit.COVER,
            ),
        )
    return ft.Container(
        height=height,
        border_radius=border_radius,
        bgcolor="#EFEAE0",
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(
            ft.Icons.FASTFOOD_OUTLINED,
            size=34,
            color="#B8B0A0",
        ),
    )


def _avatar_header():
    for nama in ("image/avatar.jpg", "image/avatar.png"):
        if os.path.exists(os.path.join(ASSETS_DIR, nama)):
            return ft.Container(
                width=40,
                height=40,
                border_radius=20,
                border=ft.Border.all(1.5, BORDER_LIGHT),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.Image(src=nama, width=40, height=40, fit=ft.BoxFit.COVER),
            )
    return ft.Container(
        width=40,
        height=40,
        border_radius=20,
        bgcolor="#E6E1D6",
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(ft.Icons.PERSON, size=22, color=ORDER_GREEN),
    )


def _teks_rating(item: dict) -> tuple[str, str]:
    rating = item.get("rating", 4.8)
    ulasan = item.get("ulasan") or item.get("review") or item.get("terjual") or "120+"
    ulasan_str = str(ulasan)
    if not ulasan_str.startswith("("):
        ulasan_str = f"({ulasan_str})"
    return f"{float(rating):.1f}", ulasan_str


def _subjudul_item(item: dict, fallback: str) -> str:
    return (
        item.get("sub")
        or item.get("subtitle")
        or item.get("deskripsi")
        or item.get("desc")
        or fallback
    )


def _build_top_bar(state: dict, callbacks: dict) -> ft.Column:
    notif_dot = ft.Container(
        right=8,
        top=7,
        width=7,
        height=7,
        border_radius=4,
        bgcolor=GOLD_ACCENT,
        visible=True,
    )

    row = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                expand=True,
                on_click=callbacks["toggle_lokasi"],
                content=ft.Row(
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        _avatar_header(),
                        ft.Column(
                            expand=True,
                            spacing=1,
                            tight=True,
                            controls=[
                                ft.Text(
                                    "LOKASI PENGANTARAN",
                                    size=9.5,
                                    weight=ft.FontWeight.W_600,
                                    color=TEXT_MUTED,
                                ),
                                ft.Row(
                                    tight=True,
                                    spacing=2,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[
                                        ft.Text(
                                            state["lokasi"],
                                            size=13,
                                            weight=ft.FontWeight.BOLD,
                                            color=TEXT_DARK,
                                            max_lines=1,
                                            overflow=ft.TextOverflow.ELLIPSIS,
                                        ),
                                        ft.Icon(
                                            ft.Icons.KEYBOARD_ARROW_DOWN,
                                            size=16,
                                            color=TEXT_DARK,
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ],
                ),
            ),
            ft.Row(
                spacing=8,
                controls=[
                    ft.Container(
                        width=38,
                        height=38,
                        border_radius=19,
                        bgcolor=CARD_BG,
                        shadow=soft_shadow(),
                        alignment=ft.Alignment.CENTER,
                        on_click=callbacks["toggle_menu_search"],
                        content=ft.Icon(
                            ft.Icons.CLOSE if state["show_menu_search"] else ft.Icons.SEARCH,
                            size=19,
                            color=TEXT_DARK,
                        ),
                    ),
                    ft.Container(
                        width=38,
                        height=38,
                        border_radius=19,
                        bgcolor=CARD_BG,
                        shadow=soft_shadow(),
                        on_click=callbacks["toggle_notif"],
                        content=ft.Stack(
                            controls=[
                                ft.Container(
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Icon(
                                        ft.Icons.NOTIFICATIONS_OUTLINED,
                                        size=19,
                                        color=TEXT_DARK,
                                    ),
                                ),
                                notif_dot,
                            ]
                        ),
                    ),
                ],
            ),
        ],
    )

    items = [row]

    if state.get("show_lokasi"):
        items.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=14,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=10, vertical=8),
                content=ft.Row(
                    scroll=ft.ScrollMode.HIDDEN,
                    spacing=8,
                    controls=[
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                            border_radius=14,
                            bgcolor=ORDER_GREEN if state["lokasi"] == lok else "#F5F2EC",
                            border=ft.Border.all(
                                1,
                                GOLD_ACCENT if state["lokasi"] == lok else BORDER_LIGHT,
                            ),
                            on_click=lambda e, lk=lok: callbacks["pilih_lokasi"](lk),
                            content=ft.Text(
                                lok,
                                size=11,
                                weight=ft.FontWeight.W_600,
                                color=GOLD_ICON_ACTIVE if state["lokasi"] == lok else TEXT_DARK,
                            ),
                        )
                        for lok in LOKASI_LIST
                    ],
                ),
            )
        )

    return ft.Column(spacing=8, tight=True, controls=items)


def _build_search_panel(
    state: dict,
    search_field: ft.TextField,
    callbacks: dict,
) -> list:
    if not state.get("show_menu_search"):
        return []

    bar = ft.Row(
        spacing=8,
        controls=[
            ft.Container(
                expand=True,
                bgcolor=CARD_BG,
                border_radius=22,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=12, vertical=2),
                content=ft.Row(
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.SEARCH, size=18, color=TEXT_MUTED),
                        ft.Container(expand=True, content=search_field),
                    ],
                ),
            ),
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=ORDER_GREEN if state.get("show_sort") else CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["toggle_sort"],
                content=ft.Icon(
                    ft.Icons.TUNE,
                    size=18,
                    color=GOLD_ICON_ACTIVE if state.get("show_sort") else TEXT_DARK,
                ),
            ),
        ],
    )

    hasil = [bar]
    if state.get("show_sort"):
        hasil.append(
            ft.Row(
                scroll=ft.ScrollMode.HIDDEN,
                spacing=8,
                controls=[
                    ft.Container(
                        padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                        border_radius=14,
                        bgcolor=ORDER_GREEN if state["sort_mode"] == key else CARD_BG,
                        border=ft.Border.all(
                            1,
                            GOLD_ACCENT if state["sort_mode"] == key else BORDER_LIGHT,
                        ),
                        on_click=lambda e, k=key: callbacks["pilih_sort"](k),
                        content=ft.Text(
                            label,
                            size=11.5,
                            weight=ft.FontWeight.W_600,
                            color=GOLD_ICON_ACTIVE if state["sort_mode"] == key else TEXT_DARK,
                        ),
                    )
                    for key, label in SORT_OPTIONS
                ],
            )
        )
    return hasil


def _build_kategori_row(state: dict, callbacks: dict) -> ft.Row:
    tombol = []
    for kat, ikon in KATEGORI_ITEMS:
        aktif = state["kategori"] == kat
        tombol.append(
            ft.Container(
                expand=True,
                on_click=lambda e, k=kat: callbacks["pilih_kategori"](k),
                content=ft.Column(
                    spacing=6,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=50,
                            height=50,
                            border_radius=25,
                            bgcolor=ORDER_GREEN if aktif else CARD_BG,
                            border=ft.Border.all(1.5, GOLD_ACCENT) if aktif else None,
                            shadow=soft_shadow(),
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                ikon,
                                size=22,
                                color=GOLD_ICON_ACTIVE if aktif else TEXT_DARK,
                            ),
                        ),
                        ft.Text(
                            kat,
                            size=11.5,
                            weight=ft.FontWeight.BOLD if aktif else ft.FontWeight.W_500,
                            color=ORDER_GREEN if aktif else TEXT_DARK,
                        ),
                    ],
                ),
            )
        )
    return ft.Row(spacing=6, controls=tombol)


def _section_header(judul: str, teks_aksi: str, on_click=None) -> ft.Row:
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(
                judul,
                font_family=FONT_HEADER,
                size=18,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Container(
                padding=ft.Padding.symmetric(horizontal=4, vertical=2),
                on_click=on_click,
                content=ft.Row(
                    tight=True,
                    spacing=3,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(teks_aksi, size=11.5, color=TEXT_MUTED),
                        ft.Icon(ft.Icons.ARROW_FORWARD, size=13, color=TEXT_MUTED),
                    ],
                ),
            ),
        ],
    )


def _kartu_rekomendasi(item: dict, callbacks: dict) -> ft.Container:
    rating_txt, ulasan_txt = _teks_rating(item)
    lokasi_txt = item.get("lokasi") or "Cimahi"
    estimasi_txt = item.get("estimasi") or "25 mnt"
    sub_txt = _subjudul_item(item, f"Indonesia, {item.get('kategori', 'Menu')}")
    harga = item.get("harga", 0)

    gambar_stack = ft.Stack(
        controls=[
            _gambar_atau_placeholder(item, height=136, border_radius=16),
            ft.Container(
                right=10,
                top=10,
                bgcolor=CARD_BG,
                border_radius=14,
                padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                shadow=soft_shadow(),
                content=ft.Row(
                    tight=True,
                    spacing=3,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.STAR, size=13, color=STAR_GOLD),
                        ft.Text(
                            rating_txt,
                            size=11,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                        ),
                        ft.Text(ulasan_txt, size=10.5, color=TEXT_MUTED),
                    ],
                ),
            ),
        ]
    )

    return ft.Container(
        width=244,
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        on_click=lambda e, it=item: callbacks["buka_detail"](it),
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    padding=ft.Padding.only(left=0, right=0, top=0, bottom=0),
                    content=gambar_stack,
                ),
                ft.Container(
                    padding=ft.Padding.only(left=14, right=14, top=10, bottom=14),
                    content=ft.Column(
                        spacing=4,
                        tight=True,
                        controls=[
                            ft.Row(
                                tight=True,
                                spacing=4,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.LOCATION_ON_OUTLINED,
                                        size=13,
                                        color="#B89342",
                                    ),
                                    ft.Text(
                                        f"{lokasi_txt} • {estimasi_txt}",
                                        size=11,
                                        color=TEXT_MUTED,
                                    ),
                                ],
                            ),
                            ft.Text(
                                item["nama"],
                                font_family=FONT_HEADER,
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                color=TEXT_DARK,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                sub_txt,
                                size=11,
                                color=TEXT_MUTED,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Container(height=6),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.END,
                                controls=[
                                    ft.Column(
                                        spacing=0,
                                        tight=True,
                                        controls=[
                                            ft.Text("Mulai dari", size=10, color=TEXT_MUTED),
                                            ft.Text(
                                                format_rp(harga),
                                                size=15,
                                                weight=ft.FontWeight.BOLD,
                                                color=ORDER_GREEN,
                                            ),
                                        ],
                                    ),
                                    ft.Container(
                                        width=36,
                                        height=36,
                                        border_radius=18,
                                        bgcolor=ORDER_GREEN,
                                        alignment=ft.Alignment.CENTER,
                                        on_click=lambda e, it=item: callbacks["tambah_ke_cart"](it),
                                        content=ft.Icon(ft.Icons.ADD, size=20, color=CARD_BG),
                                    ),
                                ],
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

BADGE_MAP = {
    "smoothies": "TERLARIS",
    "ice tea": "HEMAT",
    "soda": "HEMAT",
    "wedang jahe": "",
    "nasi goreng": "TERLARIS",
    "mie goreng": "HEMAT",
}



def _tentukan_badge(item: dict, idx: int) -> str:
    nama_key = item.get("nama", "").strip().lower()
    if nama_key in BADGE_MAP:
        return BADGE_MAP[nama_key]
    raw = (item.get("badge") or item.get("tag") or "").strip().upper()
    if raw and raw != "PILIHAN CHEF":
        return raw
    pola = ("TERLARIS", "HEMAT", "HEMAT", "")
    return pola[idx % len(pola)]

def _kartu_grid(item: dict, state: dict, callbacks: dict, idx: int = 0) -> ft.Container:
    rating_txt, ulasan_txt = _teks_rating(item)
    sub_txt = _subjudul_item(item, item.get("kategori", "Menu pilihan"))
    harga = item.get("harga", 0)
    badge = _tentukan_badge(item, idx)
    liked = item["id"] in state["favorit"]

   

    ikon_heart = ft.Icon(
        ft.Icons.FAVORITE if liked else ft.Icons.FAVORITE_BORDER,
        size=15,
        color=HEART_LIKED if liked else ORDER_GREEN,
    )
    btn_heart = ft.Container(
        right=8,
        top=8,
        width=28,
        height=28,
        border_radius=14,
        bgcolor=CARD_BG,
        shadow=soft_shadow(),
        alignment=ft.Alignment.CENTER,
        scale=1.0,
        content=ikon_heart,
    )
    btn_heart.on_click = lambda e, mid=item["id"], ik=ikon_heart, bt=btn_heart: (
        callbacks["toggle_favorit"](mid, ik, bt)
    )

    overlay = [
        _gambar_atau_placeholder(
            item,
            height=116,
            border_radius=ft.BorderRadius.only(top_left=16, top_right=16),
        ),
        btn_heart,
    ]
    if badge:
        overlay.insert(
            1,
            ft.Container(
                left=8,
                top=8,
                bgcolor=ORDER_GREEN,
                border_radius=10,
                padding=ft.Padding.symmetric(horizontal=8, vertical=3),
                content=ft.Text(
                    badge,
                    size=9,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
            ),
        )

    return ft.Container(
        expand=True,
        bgcolor=CARD_BG,
        border_radius=18,
        shadow=soft_shadow(),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        on_click=lambda e, it=item: callbacks["buka_detail"](it),
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Stack(controls=overlay),
                ft.Container(
                    padding=ft.Padding.only(left=10, right=10, top=8, bottom=10),
                    content=ft.Column(
                        spacing=3,
                        tight=True,
                        controls=[
                            ft.Text(
                                item["nama"],
                                size=13.5,
                                weight=ft.FontWeight.BOLD,
                                color=TEXT_DARK,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                sub_txt,
                                size=10.5,
                                color=TEXT_MUTED,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Row(
                                tight=True,
                                spacing=3,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(ft.Icons.STAR, size=13, color=STAR_GOLD),
                                    ft.Text(
                                        rating_txt,
                                        size=11,
                                        weight=ft.FontWeight.BOLD,
                                        color=TEXT_DARK,
                                    ),
                                    ft.Text(ulasan_txt, size=10.5, color=TEXT_MUTED),
                                ],
                            ),
                            ft.Container(height=4),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text(
                                        format_rp(harga),
                                        size=13,
                                        weight=ft.FontWeight.BOLD,
                                        color=TEXT_DARK,
                                    ),
                                    ft.Container(
                                        width=30,
                                        height=30,
                                        border_radius=15,
                                        bgcolor=ORDER_GREEN,
                                        alignment=ft.Alignment.CENTER,
                                        on_click=lambda e, it=item: callbacks["tambah_ke_cart"](it),
                                        content=ft.Icon(ft.Icons.ADD, size=17, color=CARD_BG),
                                    ),
                                ],
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )


def _buat_grid_dua_kolom(items: list, state: dict, callbacks: dict) -> list:
    baris = []
    for i in range(0, len(items), 2):
        kiri = _kartu_grid(items[i], state, callbacks, i)
        kanan = (
            _kartu_grid(items[i + 1], state, callbacks, i + 1)
            if i + 1 < len(items)
            else ft.Container(expand=True)
        )
        baris.append(
            ft.Row(
                spacing=12,
                vertical_alignment=ft.CrossAxisAlignment.START,
                controls=[kiri, kanan],
            )
        )
    return baris


def build_menu_controls(
    state: dict,
    data_menu: list,
    search_field: ft.TextField,
    info_area: ft.Container,
    menu_row: ft.Row,
    drag_menu,
    callbacks: dict,
) -> list:
    controls = [
        _build_top_bar(state, callbacks),
        *_build_search_panel(state, search_field, callbacks),
        _build_kategori_row(state, callbacks),
        info_area,
    ]

    if not data_menu:
        controls.append(
            ft.Container(
                padding=ft.Padding.symmetric(vertical=40),
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    spacing=8,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.SEARCH_OFF, size=38, color=TEXT_MUTED),
                        ft.Text(
                            "Menu yang kamu cari nggak ketemu.",
                            size=13,
                            color=TEXT_MUTED,
                        ),
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=16, vertical=8),
                            border_radius=18,
                            bgcolor=PRIMARY_GREEN,
                            on_click=callbacks["reset_filter"],
                            content=ft.Text(
                                "Reset Filter",
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color=CARD_BG,
                            ),
                        ),
                    ],
                ),
            )
        )
        return controls

    rekomendasi = [m for m in data_menu if m.get("rekomendasi")] or data_menu[:2]
    lainnya_all = [m for m in data_menu if m not in rekomendasi] or data_menu
    menu_lainnya = lainnya_all if state.get("menu_show_all") else lainnya_all[:4]

    menu_row.controls = [_kartu_rekomendasi(m, callbacks) for m in rekomendasi]

    controls.extend(
        [
            ft.Container(height=2),
            _section_header(
                "Rekomendasi",
                "Lihat Semua",
                on_click=lambda e: callbacks["pilih_sort"]("rating"),
            ),
            ft.GestureDetector(
                on_horizontal_drag_update=drag_menu,
                content=menu_row,
            ),
            ft.Container(height=4),
            _section_header(
                "Menu Lainnya",
                "Tutup" if state.get("menu_show_all") else "Lihat Semua",
                on_click=callbacks["toggle_menu_show_all"],
            ),
            *_buat_grid_dua_kolom(menu_lainnya, state, callbacks),
            ft.Container(height=6),
        ]
    )
    return controls