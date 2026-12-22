import os
import flet as ft

from gui.theme import (
    ASSETS_DIR,
    BORDER_LIGHT,
    CARD_BG,
    DUMMY_MENU,
    FONT_HEADER,
    GOLD_ACCENT,
    HEART_LIKED,
    ORDER_GREEN,
    PRIMARY_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    format_rp,
    hitung_ringkasan,
    soft_shadow,
    total_item_cart,
)

STAR_GOLD = "#EAB308"
GOLD_ICON_ACTIVE = "#F3D37A"
CTA_ICON_BG = "#264736"

SEARCH_KATEGORI_LIST = ["Semua", "Makanan", "Minuman", "Paket Hemat", "Snack"]

SORT_OPTIONS = [
    ("populer", "Populer"),
    ("termurah", "Termurah"),
    ("termahal", "Termahal"),
    ("rating", "Rating"),
]

TRENDING_QUERIES = [
    "Nasi Goreng Spesial",
    "Es Kopi Susu",
    "Seblak Komplit",
    "Mie Ayam Bakso",
    "Soto Ayam",
    "Ayam Geprek",
]

SUGGESTION_POOL = [
    "Nasi goreng",
    "Nasi goreng spesial",
    "Nasi ayam geprek",
    "Nasi soto",
    "Nasi uduk",
    "Mie goreng",
    "Mie ayam bakso",
    "Ayam geprek",
    "Soto ayam",
    "Seblak komplit",
    "Es kopi susu",
    "Ice Tea",
    "Smoothies",
    "Soda",
    "Wedang jahe",
]

BADGE_MAP = {
    "smoothies": "TERLARIS",
    "ice tea": "HEMAT",
    "soda": "HEMAT",
    "wedang jahe": "",
    "nasi goreng": "TERLARIS",
    "mie goreng": "HEMAT",
    "ayam geprek": "HEMAT",
    "soto ayam": "HEMAT",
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
    if os.path.exists(os.path.join(ASSETS_DIR, kandidat)):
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
            size=32,
            color="#B8B0A0",
        ),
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


def _buat_saran(keyword: str) -> list[str]:
    q = keyword.strip().lower()
    if not q:
        return []
    kandidat = [m["nama"] for m in DUMMY_MENU] + SUGGESTION_POOL
    hasil = []
    seen = set()
    for teks in kandidat:
        tl = teks.lower()
        if q in tl and tl not in seen:
            seen.add(tl)
            hasil.append(teks)
        if len(hasil) >= 5:
            break
    if not hasil:
        hasil.append(keyword.strip())
    return hasil


def _teks_saran_highlight(teks: str, keyword: str) -> ft.Text:
    tl = teks.lower()
    ql = keyword.strip().lower()
    idx = tl.find(ql) if ql else -1
    if idx < 0:
        return ft.Text(
            tl,
            size=14,
            weight=ft.FontWeight.W_600,
            color=ORDER_GREEN,
            expand=True,
        )

    sebelum = tl[:idx]
    cocok = tl[idx : idx + len(ql)]
    sesudah = tl[idx + len(ql) :]
    spans = []
    if sebelum:
        spans.append(
            ft.TextSpan(
                sebelum,
                style=ft.TextStyle(color=ORDER_GREEN, weight=ft.FontWeight.BOLD),
            )
        )
    spans.append(
        ft.TextSpan(
            cocok,
            style=ft.TextStyle(color=TEXT_MUTED, weight=ft.FontWeight.NORMAL),
        )
    )
    if sesudah:
        spans.append(
            ft.TextSpan(
                sesudah,
                style=ft.TextStyle(color=ORDER_GREEN, weight=ft.FontWeight.BOLD),
            )
        )
    return ft.Text(spans=spans, size=14, expand=True)


def build_search_header(
    search_page_field: ft.TextField,
    search_clear_btn: ft.Container,
    callbacks: dict,
) -> ft.Row:
    return ft.Row(
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=40,
                height=40,
                border_radius=20,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_search"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
            ft.Container(
                expand=True,
                height=44,
                bgcolor=CARD_BG,
                border_radius=22,
                shadow=soft_shadow(),
                padding=ft.Padding.only(left=12, right=8),
                content=ft.Row(
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.SEARCH, size=19, color=TEXT_DARK),
                        ft.Container(expand=True, content=search_page_field),
                        search_clear_btn,
                    ],
                ),
            ),
            ft.Container(
                width=40,
                height=40,
                border_radius=20,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["toggle_sort"],
                content=ft.Icon(ft.Icons.TUNE, size=19, color=TEXT_DARK),
            ),
        ],
    )


def build_search_cta(state: dict, callbacks: dict) -> ft.Container:
    jml_item = total_item_cart(state["cart"])
    subtotal, _, _, _ = hitung_ringkasan(state["cart"], False)
    return ft.Container(
        height=56,
        border_radius=28,
        bgcolor=ORDER_GREEN,
        shadow=ft.BoxShadow(
            blur_radius=16,
            spread_radius=0,
            color="#38000000",
            offset=ft.Offset(0, 6),
        ),
        padding=ft.Padding.only(left=12, right=18),
        on_click=lambda e: callbacks["pindah_tab"]("keranjang"),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    tight=True,
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=36,
                            height=36,
                            border_radius=18,
                            bgcolor=CTA_ICON_BG,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                ft.Icons.SHOPPING_BAG_OUTLINED,
                                size=18,
                                color=GOLD_ICON_ACTIVE,
                            ),
                        ),
                        ft.Text(
                            f"{jml_item} item • {format_rp(subtotal)}",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                    ],
                ),
                ft.Row(
                    tight=True,
                    spacing=4,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            "Lihat Keranjang",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=GOLD_ICON_ACTIVE,
                        ),
                        ft.Icon(
                            ft.Icons.ARROW_FORWARD,
                            size=16,
                            color=GOLD_ICON_ACTIVE,
                        ),
                    ],
                ),
            ],
        ),
    )


def _kartu_rekomendasi_mini(item: dict, callbacks: dict) -> ft.Container:
    sub_txt = _subjudul_item(item, item.get("kategori", "Menu pilihan"))
    return ft.Container(
        expand=True,
        bgcolor=CARD_BG,
        border_radius=18,
        shadow=soft_shadow(),
        padding=ft.Padding.all(10),
        on_click=lambda e, it=item: callbacks["buka_detail"](it),
        content=ft.Column(
            spacing=6,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.START,  
            controls=[
                _gambar_atau_placeholder(item, height=104, border_radius=12),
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
                    size=11,
                    color=TEXT_MUTED,
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                ft.Text(
                    format_rp(item.get("harga", 0)),
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_DARK,
                ),
            ],
        ),
    )


def _kartu_hasil(item: dict, state: dict, callbacks: dict, idx: int = 0) -> ft.Container:
    rating_txt, ulasan_txt = _teks_rating(item)
    sub_txt = _subjudul_item(item, item.get("kategori", "Menu pilihan"))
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
        _gambar_atau_placeholder(item, height=116, border_radius=14),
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
        padding=ft.Padding.all(8),
        on_click=lambda e, it=item: callbacks["buka_detail"](it),
        content=ft.Column(
            spacing=5,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Stack(controls=overlay),
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=2, vertical=2),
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
                            ft.Container(height=3),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text(
                                        format_rp(item.get("harga", 0)),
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


def _panel_sort(state: dict, callbacks: dict) -> list:
    if not state.get("show_sort"):
        return []
    return [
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
    ]


def _build_idle_state(state: dict, callbacks: dict) -> list:
    controls = []
    history = state.get("search_history", [])

    if history:
        baris_riwayat = []
        for i, q in enumerate(history):
            baris_riwayat.append(
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=14, vertical=11),
                    on_click=lambda e, teks=q: callbacks["submit_search"](teks),
                    content=ft.Row(
                        spacing=12,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(ft.Icons.HISTORY, size=18, color=TEXT_MUTED),
                            ft.Text(
                                q,
                                size=13.5,
                                color=TEXT_DARK,
                                expand=True,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Container(
                                padding=ft.Padding.all(4),
                                on_click=lambda e, teks=q: callbacks["hapus_riwayat_search"](teks),
                                content=ft.Icon(ft.Icons.CLOSE, size=16, color=TEXT_MUTED),
                            ),
                        ],
                    ),
                )
            )
            if i < len(history) - 1:
                baris_riwayat.append(
                    ft.Container(
                        padding=ft.Padding.symmetric(horizontal=14),
                        content=ft.Divider(height=1, color=BORDER_LIGHT),
                    )
                )

        controls.extend(
            [
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            "Pencarian Terakhir",
                            font_family=FONT_HEADER,
                            size=17,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=4, vertical=2),
                            on_click=callbacks["hapus_semua_riwayat_search"],
                            content=ft.Text(
                                "Hapus Semua",
                                size=12,
                                weight=ft.FontWeight.W_600,
                                color=ORDER_GREEN,
                            ),
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=CARD_BG,
                    border_radius=18,
                    shadow=soft_shadow(),
                    padding=ft.Padding.symmetric(vertical=4),
                    content=ft.Column(spacing=0, tight=True, controls=baris_riwayat),
                ),
            ]
        )

    trending_chips = []
    for i, teks in enumerate(TRENDING_QUERIES):
        isi_chip = []
        if i == 0:
            isi_chip.append(
                ft.Icon(ft.Icons.TRENDING_UP, size=15, color="#B8871F")
            )
        isi_chip.append(
            ft.Text(
                teks,
                size=12.5,
                weight=ft.FontWeight.W_600,
                color=ORDER_GREEN,
            )
        )
        trending_chips.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=18,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                on_click=lambda e, q=teks: callbacks["submit_search"](q),
                content=ft.Row(
                    tight=True,
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=isi_chip,
                ),
            )
        )

    controls.extend(
        [
            ft.Container(height=4),
            ft.Text(
                "Trending",
                font_family=FONT_HEADER,
                size=17,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Row(
                wrap=True,
                spacing=8,
                run_spacing=8,
                controls=trending_chips,
            ),
        ]
    )

    rekom = [m for m in DUMMY_MENU if m.get("rekomendasi")][:2] or DUMMY_MENU[:2]
    if rekom:
        kiri = _kartu_rekomendasi_mini(rekom[0], callbacks)
        kanan = (
            _kartu_rekomendasi_mini(rekom[1], callbacks)
            if len(rekom) > 1
            else ft.Container(expand=True)
        )
        controls.extend(
            [
                ft.Container(height=6),
                ft.Text(
                    "Rekomendasi Buat Kamu",
                    font_family=FONT_HEADER,
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Row(
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[kiri, kanan],
                ),
            ]
        )

    return controls


def _build_typing_state(state: dict, callbacks: dict) -> list:
    saran = _buat_saran(state["keyword"])
    baris_saran = [
        ft.Container(
            padding=ft.Padding.symmetric(horizontal=4, vertical=10),
            on_click=lambda e, q=s: callbacks["submit_search"](q),
            content=ft.Row(
                spacing=12,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.SEARCH, size=19, color=TEXT_MUTED),
                    _teks_saran_highlight(s, state["keyword"]),
                    ft.Container(
                        padding=ft.Padding.all(4),
                        on_click=lambda e, q=s: callbacks["isi_search_input"](q),
                        content=ft.Icon(
                            ft.Icons.NORTH_WEST,
                            size=17,
                            color=TEXT_MUTED,
                        ),
                    ),
                ],
            ),
        )
        for s in saran
    ]

    return [
        ft.Text(
            "Saran Pencarian",
            font_family=FONT_HEADER,
            size=17,
            weight=ft.FontWeight.BOLD,
            color=ORDER_GREEN,
        ),
        ft.Column(spacing=2, tight=True, controls=baris_saran),
    ]


def _build_result_state(state: dict, data_hasil: list, callbacks: dict) -> list:
    q = state["keyword"].strip()
    kat_aktif = state.get("search_kategori", "Semua")

    filter_pills = ft.Row(
        scroll=ft.ScrollMode.HIDDEN,
        spacing=8,
        controls=[
            ft.Container(
                padding=ft.Padding.symmetric(horizontal=16, vertical=8),
                border_radius=18,
                bgcolor=ORDER_GREEN if kat_aktif == kat else CARD_BG,
                shadow=soft_shadow(),
                on_click=lambda e, k=kat: callbacks["pilih_search_kategori"](k),
                content=ft.Text(
                    kat,
                    size=12.5,
                    weight=ft.FontWeight.W_600,
                    color=CARD_BG if kat_aktif == kat else ORDER_GREEN,
                ),
            )
            for kat in SEARCH_KATEGORI_LIST
        ],
    )

    controls = [
        ft.Column(
            spacing=2,
            tight=True,
            controls=[
                ft.Text(
                    f"Hasil untuk “{q.lower()}”",
                    font_family=FONT_HEADER,
                    size=21,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Text(
                    f"Ditemukan {len(data_hasil)} menu yang cocok.",
                    size=12.5,
                    color=TEXT_MUTED,
                ),
            ],
        ),
        ft.Container(height=2),
        filter_pills,
        ft.Container(height=2),
    ]

    if not data_hasil:
        controls.append(
            ft.Container(
                padding=ft.Padding.symmetric(vertical=42),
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
                            on_click=callbacks["reset_search"],
                            content=ft.Text(
                                "Cari Ulang",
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

    for i in range(0, len(data_hasil), 2):
        kiri = _kartu_hasil(data_hasil[i], state, callbacks, i)
        kanan = (
            _kartu_hasil(data_hasil[i + 1], state, callbacks, i + 1)
            if i + 1 < len(data_hasil)
            else ft.Container(expand=True)
        )
        controls.append(
            ft.Row(
                spacing=12,
                vertical_alignment=ft.CrossAxisAlignment.START,
                controls=[kiri, kanan],
            )
        )

    return controls


def build_search_view(
    state: dict,
    data_hasil: list,
    info_area: ft.Container,
    callbacks: dict,
) -> list:
    controls = [*_panel_sort(state, callbacks), info_area]
    mode = state.get("search_mode", "idle")
    if mode == "typing" and state["keyword"].strip():
        controls.extend(_build_typing_state(state, callbacks))
    elif mode == "result" and state["keyword"].strip():
        controls.extend(_build_result_state(state, data_hasil, callbacks))
    else:
        controls.extend(_build_idle_state(state, callbacks))
    return controls