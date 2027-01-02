import flet as ft

from gui.theme import (
    BORDER_LIGHT,
    CARD_BG,
    DUMMY_MENU,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)
from gui.views.penjual_dashboard_view import build_penjual_bottom_nav

GOLD_COLOR = "#B8912C"
PARAM_BG = "#F6F2EA"
TOGGLE_OFF_BG = "#E5E1D9"
INFO_BG = "#EAF2EE"
ERROR_BG = "#FDE1DF"
ERROR_FG = "#B83933"

KATEGORI_MENU_OPTIONS = ["Semua", "Makanan", "Minuman", "Snack", "Paket"]
KATEGORI_FORM_OPTIONS = ["Makanan", "Minuman", "Snack", "Paket"]


def _format_rp_padat(angka: int) -> str:
    return f"Rp{int(angka):,}".replace(",", ".")


def _ekstrak_menit(waktu_raw) -> int:
    digit = "".join(ch for ch in str(waktu_raw or "") if ch.isdigit())
    return int(digit) if digit else 10


def buat_data_menu_awal() -> list[dict]:
    hasil = []
    for idx, item in enumerate(DUMMY_MENU, start=1):
        hasil.append(
            {
                "id": int(item.get("id", idx)),
                "nama": str(item.get("nama", f"Menu {idx}")),
                "kategori": str(item.get("kategori", "Makanan")),
                "harga": int(item.get("harga", 15000)),
                "waktu_menit": _ekstrak_menit(item.get("waktu", "10 mnt")),
                "tersedia": bool(item.get("tersedia", True)),
            }
        )
    return hasil


def _toggle_switch(tersedia: bool, on_click) -> ft.Container:
    return ft.Container(
        width=48,
        height=26,
        border_radius=13,
        bgcolor=ORDER_GREEN if tersedia else TOGGLE_OFF_BG,
        padding=ft.Padding.all(3),
        alignment=ft.Alignment.CENTER_RIGHT if tersedia else ft.Alignment.CENTER_LEFT,
        on_click=on_click,
        content=ft.Container(
            width=20,
            height=20,
            border_radius=10,
            bgcolor=CARD_BG,
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=4,
                color=ft.Colors.with_opacity(0.14, "#000000"),
                offset=ft.Offset(0, 1),
            ),
        ),
    )


def _kartu_menu(item: dict, on_toggle, on_edit) -> ft.Container:
    tersedia = bool(item.get("tersedia", True))
    menu_id = item["id"]

    sisi_kiri = ft.Container(
        expand=True,
        padding=ft.Padding.only(right=12),
        on_click=lambda e, mid=menu_id: on_edit(mid),
        content=ft.Column(
            spacing=4,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Text(
                    item["nama"],
                    size=14.5,
                    weight=ft.FontWeight.W_600,
                    color=TEXT_DARK if tersedia else "#5D625E",
                    max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                ft.Text(
                    _format_rp_padat(item["harga"]),
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN if tersedia else "#4A524C",
                ),
                ft.Container(height=1),
                ft.Row(
                    spacing=5,
                    tight=True,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.SCHEDULE,
                            size=13.5,
                            color=GOLD_COLOR,
                        ),
                        ft.Text(
                            f"± {item['waktu_menit']} mnt",
                            size=11,
                            color=TEXT_MUTED,
                        ),
                    ],
                ),
            ],
        ),
    )

    sisi_kanan = ft.Column(
        spacing=5,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.END,
        controls=[
            _toggle_switch(
                tersedia,
                on_click=lambda e, mid=menu_id: on_toggle(mid),
            ),
            ft.Text(
                "Tersedia" if tersedia else "Habis",
                size=10.5,
                weight=ft.FontWeight.W_600 if tersedia else ft.FontWeight.W_500,
                color=ORDER_GREEN if tersedia else TEXT_MUTED,
            ),
        ],
    )

    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=16),
        content=ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[sisi_kiri, sisi_kanan],
        ),
    )


def _banner_info(pesan: str, is_error: bool = False) -> ft.Container:
    return ft.Container(
        bgcolor=ERROR_BG if is_error else INFO_BG,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=13, vertical=9),
        content=ft.Text(
            pesan,
            size=11.5,
            color=ERROR_FG if is_error else ORDER_GREEN,
            text_align=ft.TextAlign.CENTER,
        ),
    )


def build_menu_penjual_view(
    state: dict,
    callbacks: dict,
    bottom_nav_area: ft.Container,
) -> list:
    daftar_menu = state.get("penjual_menu") or []
    filter_aktif = state.get("menu_filter", "Semua")
    menu_info = state.get("menu_info")

    if filter_aktif == "Semua":
        menu_tampil = list(daftar_menu)
    else:
        menu_tampil = [
            m for m in daftar_menu if m.get("kategori") == filter_aktif
        ]

    judul_row = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Column(
                expand=True,
                spacing=2,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.START,
                controls=[
                    ft.Text(
                        "Kelola Menu",
                        font_family=FONT_HEADER,
                        size=21,
                        weight=ft.FontWeight.BOLD,
                        color=ORDER_GREEN,
                    ),
                    ft.Text(
                        f"{len(daftar_menu)} menu terdaftar",
                        size=12,
                        color=TEXT_MUTED,
                    ),
                ],
            ),
            ft.Container(
                bgcolor=ORDER_GREEN,
                border_radius=24,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=15, vertical=10),
                on_click=callbacks["buka_tambah_menu"],
                content=ft.Row(
                    spacing=5,
                    tight=True,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.ADD, size=15, color=CARD_BG),
                        ft.Text(
                            "Tambah Menu",
                            size=11.5,
                            weight=ft.FontWeight.W_600,
                            color=CARD_BG,
                        ),
                    ],
                ),
            ),
        ],
    )

    chips = []
    for kat in KATEGORI_MENU_OPTIONS:
        aktif = kat == filter_aktif
        chips.append(
            ft.Container(
                bgcolor=ORDER_GREEN if aktif else CARD_BG,
                border=None if aktif else ft.Border.all(1, BORDER_LIGHT),
                border_radius=20,
                padding=ft.Padding.symmetric(horizontal=10, vertical=7),
                on_click=lambda e, k=kat: callbacks["pilih_filter_menu"](k),
                content=ft.Text(
                    kat,
                    size=11,
                    weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
                    color=CARD_BG if aktif else "#3C423E",
                ),
            )
        )

    baris_chip = ft.Row(
        spacing=6,
        scroll=ft.ScrollMode.AUTO,
        controls=chips,
    )

    konten = [
        ft.Container(height=6),
        judul_row,
        baris_chip,
    ]

    if menu_info:
        konten.append(_banner_info(menu_info))

    if menu_tampil:
        for item in menu_tampil:
            konten.append(
                _kartu_menu(
                    item,
                    on_toggle=callbacks["toggle_tersedia_menu"],
                    on_edit=callbacks["buka_edit_menu"],
                )
            )
    else:
        konten.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=20,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=20, vertical=26),
                content=ft.Column(
                    spacing=6,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.RESTAURANT_MENU,
                            size=28,
                            color=TEXT_MUTED,
                        ),
                        ft.Text(
                            f"Belum ada menu di kategori {filter_aktif}.",
                            size=13,
                            weight=ft.FontWeight.W_600,
                            color=TEXT_DARK,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Text(
                            "Tekan + Tambah Menu untuk menambahkan.",
                            size=11.5,
                            color=TEXT_MUTED,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
            )
        )

    konten.append(ft.Container(height=10))

    bottom_nav_area.padding = ft.Padding.all(0)
    bottom_nav_area.bgcolor = CARD_BG
    bottom_nav_area.content = build_penjual_bottom_nav(
        "menu",
        callbacks["ganti_tab_penjual"],
    )

    return konten


def _input_box(
    label: str,
    field_key: str,
    value: str,
    on_change,
    numeric: bool = False,
    prefix: str = "",
    suffix: str = "",
) -> ft.Container:
    row_controls = []
    if prefix:
        row_controls.append(
            ft.Text(
                prefix,
                size=13.5,
                weight=ft.FontWeight.W_600,
                color=ORDER_GREEN,
            )
        )
    row_controls.append(
        ft.TextField(
            value=str(value),
            border=ft.InputBorder.NONE,
            dense=True,
            expand=True,
            content_padding=ft.Padding.symmetric(vertical=2, horizontal=0),
            text_size=14,
            color=ORDER_GREEN,
            cursor_color=ORDER_GREEN,
            keyboard_type=ft.KeyboardType.NUMBER if numeric else ft.KeyboardType.TEXT,
            text_style=ft.TextStyle(
                weight=ft.FontWeight.W_600,
                color=ORDER_GREEN,
            ),
            on_change=lambda e, k=field_key: on_change(k, e.control.value),
        )
    )
    if suffix:
        row_controls.append(
            ft.Text(
                suffix,
                size=13,
                weight=ft.FontWeight.W_600,
                color=ORDER_GREEN,
            )
        )

    return ft.Container(
        expand=True,
        bgcolor=PARAM_BG,
        border_radius=14,
        padding=ft.Padding.symmetric(horizontal=13, vertical=9),
        content=ft.Column(
            spacing=2,
            tight=True,
            controls=[
                ft.Text(label, size=10.5, color=TEXT_MUTED),
                ft.Row(
                    spacing=4,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=row_controls,
                ),
            ],
        ),
    )


def build_menu_modal(state: dict, callbacks: dict) -> ft.Stack:
    is_edit = state.get("menu_edit_id") is not None
    form = state.get("menu_form") or {}
    error_msg = state.get("menu_form_error")
    kat_terpilih = form.get("kategori", "Makanan")

    kat_chips = []
    for kat in KATEGORI_FORM_OPTIONS:
        aktif = kat == kat_terpilih
        kat_chips.append(
            ft.Container(
                bgcolor=ORDER_GREEN if aktif else PARAM_BG,
                border_radius=16,
                padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                on_click=lambda e, k=kat: callbacks["pilih_kategori_form_menu"](k),
                content=ft.Text(
                    kat,
                    size=11.5,
                    weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
                    color=CARD_BG if aktif else TEXT_DARK,
                ),
            )
        )

    controls = [
        ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Edit Menu" if is_edit else "Tambah Menu",
                    font_family=FONT_HEADER,
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Container(
                    width=32,
                    height=32,
                    border_radius=16,
                    bgcolor=PARAM_BG,
                    alignment=ft.Alignment.CENTER,
                    on_click=callbacks["tutup_modal_menu"],
                    content=ft.Icon(ft.Icons.CLOSE, size=18, color=TEXT_DARK),
                ),
            ],
        ),
        _input_box(
            "Nama Menu",
            "nama",
            form.get("nama", ""),
            callbacks["ubah_input_menu"],
        ),
        ft.Column(
            spacing=6,
            tight=True,
            controls=[
                ft.Text("Kategori", size=10.5, color=TEXT_MUTED),
                ft.Row(
                    spacing=7,
                    scroll=ft.ScrollMode.HIDDEN,
                    controls=kat_chips,
                ),
            ],
        ),
        ft.Row(
            spacing=10,
            controls=[
                _input_box(
                    "Harga",
                    "harga",
                    form.get("harga", ""),
                    callbacks["ubah_input_menu"],
                    numeric=True,
                    prefix="Rp",
                ),
                _input_box(
                    "Estimasi",
                    "waktu",
                    form.get("waktu", "10"),
                    callbacks["ubah_input_menu"],
                    numeric=True,
                    suffix="mnt",
                ),
            ],
        ),
    ]

    if error_msg:
        controls.append(_banner_info(error_msg, is_error=True))

    controls.append(
        ft.Row(
            spacing=10,
            controls=[
                ft.Container(
                    expand=True,
                    bgcolor=CARD_BG,
                    border=ft.Border.all(1.1, BORDER_LIGHT),
                    border_radius=22,
                    padding=ft.Padding.symmetric(vertical=11),
                    alignment=ft.Alignment.CENTER,
                    on_click=callbacks["tutup_modal_menu"],
                    content=ft.Text(
                        "Batal",
                        size=12.5,
                        weight=ft.FontWeight.W_600,
                        color=TEXT_DARK,
                    ),
                ),
                ft.Container(
                    expand=True,
                    bgcolor=ORDER_GREEN,
                    border_radius=22,
                    padding=ft.Padding.symmetric(vertical=11),
                    alignment=ft.Alignment.CENTER,
                    on_click=callbacks["simpan_form_menu"],
                    content=ft.Text(
                        "Simpan",
                        size=12.5,
                        weight=ft.FontWeight.W_600,
                        color=CARD_BG,
                    ),
                ),
            ],
        )
    )

    if is_edit:
        controls.append(
            ft.Container(
                border_radius=12,
                padding=ft.Padding.symmetric(vertical=6),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["hapus_menu_aktif"],
                content=ft.Text(
                    "Hapus menu ini",
                    size=11.5,
                    weight=ft.FontWeight.W_600,
                    color=ERROR_FG,
                ),
            )
        )

    card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=22,
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=24,
            color=ft.Colors.with_opacity(0.20, "#000000"),
            offset=ft.Offset(0, 8),
        ),
        padding=ft.Padding.symmetric(horizontal=18, vertical=18),
        content=ft.Column(
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=controls,
        ),
    )

    backdrop = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        bgcolor=ft.Colors.with_opacity(0.45, "#000000"),
        on_click=callbacks["tutup_modal_menu"],
    )

    return ft.Stack(
        controls=[
            backdrop,
            ft.Container(
                left=0,
                right=0,
                top=0,
                bottom=0,
                alignment=ft.Alignment.CENTER,
                padding=ft.Padding.symmetric(horizontal=20),
                content=card,
            ),
        ],
    )