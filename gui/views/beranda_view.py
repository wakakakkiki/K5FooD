import os
import flet as ft

from gui.theme import (
    ASSETS_DIR,
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    GOLD_ACCENT,
    KATEGORI_LIST,
    PRIMARY_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    format_rp,
    load_gambar_atau_placeholder,
    soft_shadow,
)


def buat_search_bar(search_field: ft.TextField, on_toggle_sort):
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
        on_click=on_toggle_sort,
        content=ft.Icon(ft.Icons.TUNE, color=TEXT_DARK, size=20),
    )
    return ft.Row(spacing=10, controls=[kotak_cari, tombol_filter])


def buat_sort_panel(sort_mode: str, on_pilih_sort):
    opsi = [
        ("populer", "Populer"),
        ("abjad", "A–Z"),
        ("harga_asc", "Termurah"),
        ("harga_desc", "Termahal"),
    ]
    chips = []
    for key, label in opsi:
        aktif = sort_mode == key
        chips.append(
            ft.Container(
                padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                border_radius=16,
                bgcolor=PRIMARY_GREEN if aktif else CARD_BG,
                border=ft.Border.all(1, GOLD_ACCENT if aktif else BORDER_LIGHT),
                on_click=lambda e, m=key: on_pilih_sort(m),
                content=ft.Text(
                    label,
                    size=12,
                    color=GOLD_ACCENT if aktif else TEXT_DARK,
                    weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.NORMAL,
                ),
            )
        )
    return ft.Row(scroll=ft.ScrollMode.AUTO, spacing=8, controls=chips)


def buat_hero_banner(on_reset_filter):
    banner_rel = "image/benner.jpg"
    if os.path.exists(os.path.join(ASSETS_DIR, banner_rel)):
        return ft.Container(
            border_radius=16,
            bgcolor=CARD_BG,
            padding=ft.Padding.all(0),
            shadow=soft_shadow(),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            on_click=on_reset_filter,
            content=ft.Row(
                spacing=0,
                controls=[
                    ft.Image(src=banner_rel, fit=ft.BoxFit.FIT_WIDTH, expand=True)
                ],
            ),
        )

    return ft.Container(
        border_radius=16,
        bgcolor=CARD_BG,
        shadow=soft_shadow(),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Container(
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
    )


def buat_kategori_row(kategori_aktif: str, on_pilih_kategori):
    items = []
    for nama_kat, icon_kat in KATEGORI_LIST:
        aktif = kategori_aktif == nama_kat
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
                on_click=lambda e, k=nama_kat: on_pilih_kategori(k),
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
    return ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=items)


def buat_kartu_menu(item: dict, on_buka_detail, on_tambah_cart):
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
        on_click=lambda e, m=item: on_buka_detail(m),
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
                            on_click=lambda e, m=item: on_tambah_cart(m),
                            content=ft.Icon(ft.Icons.ADD, size=18, color=CARD_BG),
                        ),
                    ],
                ),
            ],
        ),
    )


def buat_baris_grid(data: list, on_buka_detail, on_tambah_cart) -> list:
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
        baris = [buat_kartu_menu(data[i], on_buka_detail, on_tambah_cart)]
        if i + 1 < len(data):
            baris.append(buat_kartu_menu(data[i + 1], on_buka_detail, on_tambah_cart))
        else:
            baris.append(ft.Container(expand=True))
        hasil_baris.append(
            ft.Row(spacing=12, vertical_alignment=ft.CrossAxisAlignment.START, controls=baris)
        )
    return hasil_baris


def build_beranda_controls(
    state: dict,
    data_menu: list,
    search_field: ft.TextField,
    info_area: ft.Container,
    callbacks: dict,
) -> list:
    judul = (
        "MAKANAN POPULER"
        if state["kategori"] == "Semua"
        else f"MENU {state['kategori'].upper()}"
    )
    sort_panel = (
        buat_sort_panel(state["sort_mode"], callbacks["pilih_sort"])
        if state["show_sort"]
        else ft.Container(visible=False)
    )
    section_header = ft.Row(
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
                on_click=callbacks["reset_filter"],
                content=ft.Text("Lihat semua →", size=12, color=TEXT_DARK),
            ),
        ],
    )
    grid_col = ft.Column(
        spacing=12,
        controls=buat_baris_grid(
            data_menu,
            callbacks["buka_detail"],
            callbacks["tambah_ke_cart"],
        ),
    )
    return [
        buat_search_bar(search_field, callbacks["toggle_sort"]),
        sort_panel,
        buat_hero_banner(callbacks["reset_filter"]),
        buat_kategori_row(state["kategori"], callbacks["pilih_kategori"]),
        section_header,
        info_area,
        grid_col,
    ]