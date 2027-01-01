import os
import flet as ft

from gui.theme import (
    ASSETS_DIR,
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_DARK,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SIDEBAR_HEADER_BG = "#466150"
SIDEBAR_ACTIVE_BG = "#F2EFE7"
SIDEBAR_GOLD = "#C49A3A"
SIDEBAR_GOLD_TEXT = "#8A6D22"
SIDEBAR_BADGE_BORDER = "#D9B55A"
SIDEBAR_SUB_COLOR = "#E2E8E3"
SIDEBAR_ICON_CREAM = "#F1E8CA"
SIDEBAR_LOGOUT_FG = "#B83933"
SIDEBAR_VERSION_COLOR = "#9BA19D"
SIDEBAR_CARD_SUB = "#F7F1E1"

_STATUS_LABEL = {
    "baru": "Baru",
    "dimasak": "Dimasak",
    "siap": "Siap",
    "selesai": "Selesai",
    "diambil": "Diambil",
    "dibatalkan": "Dibatalkan",
}


def _avatar_sidebar() -> ft.Container:
    for rel_path in ("image/avatar_penjual.jpg", "image/avatar_penjual.png"):
        abs_path = os.path.join(BASE_DIR, ASSETS_DIR, rel_path)
        if os.path.exists(abs_path):
            return ft.Container(
                width=64,
                height=64,
                border_radius=32,
                border=ft.Border.all(2.5, CARD_BG),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.Image(
                    src=rel_path,
                    width=64,
                    height=64,
                    fit=ft.BoxFit.COVER,
                ),
            )

    return ft.Container(
        width=64,
        height=64,
        border_radius=32,
        bgcolor=ORDER_GREEN,
        border=ft.Border.all(2.5, CARD_BG),
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(
            ft.Icons.PERSON,
            size=34,
            color=SIDEBAR_ICON_CREAM,
        ),
    )


def _item_menu(
    icon,
    label: str,
    on_click,
    aktif: bool = False,
) -> ft.Container:
    warna_ikon = SIDEBAR_GOLD_TEXT if aktif else TEXT_DARK
    warna_teks = SIDEBAR_GOLD_TEXT if aktif else TEXT_DARK
    return ft.Container(
        bgcolor=SIDEBAR_ACTIVE_BG if aktif else ft.Colors.TRANSPARENT,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=14, vertical=11),
        on_click=on_click,
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(icon, size=20, color=warna_ikon),
                ft.Text(
                    label,
                    size=13,
                    weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
                    color=warna_teks,
                ),
            ],
        ),
    )


def _baris_aktivitas(order: dict, is_last: bool = False) -> ft.Row:
    jam = order.get("jam_masuk", "00:00")
    channel = str(order.get("channel", "online")).capitalize()
    order_id = order.get("id", "-")
    status_label = _STATUS_LABEL.get(order.get("status", "baru"), "Baru")
    jumlah_item = order.get("jumlah_item", 1)
    tunggu = order.get("waktu_tunggu", 0)
    durasi = order.get("durasi", 0)
    terlambat = bool(order.get("is_terlambat", False))

    kanan_controls = [
        ft.Text(
            f"{durasi} mnt",
            size=11.5,
            weight=ft.FontWeight.BOLD,
            color=CARD_BG,
        )
    ]
    if terlambat:
        kanan_controls.append(
            ft.Text(
                "Telat",
                size=9.5,
                weight=ft.FontWeight.W_600,
                color="#FFE3DF",
            )
        )

    return ft.Row(
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.START,
        controls=[
            ft.Column(
                width=14,
                spacing=0,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=11,
                        height=11,
                        border_radius=6,
                        border=ft.Border.all(2.2, CARD_BG),
                    ),
                    ft.Container(
                        width=2,
                        height=26 if is_last else 34,
                        bgcolor=ft.Colors.with_opacity(0.8, "#FFFFFF"),
                    ),
                ],
            ),
            ft.Column(
                expand=True,
                spacing=1,
                tight=True,
                controls=[
                    ft.Text(
                        f"{jam} · {channel}",
                        size=9.5,
                        color=SIDEBAR_CARD_SUB,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Text(
                        f"#{order_id} · {status_label}",
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=CARD_BG,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Text(
                        f"{jumlah_item} item · Tunggu {tunggu} mnt",
                        size=9.5,
                        color=SIDEBAR_CARD_SUB,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                ],
            ),
            ft.Column(
                spacing=1,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.END,
                controls=kanan_controls,
            ),
        ],
    )


def _kartu_aktivitas_penjual(antrean_detail: list[dict], on_lihat_antrean) -> ft.Container:
    sampel = antrean_detail[:2]
    if sampel:
        isi_timeline = [
            _baris_aktivitas(order, is_last=(idx == len(sampel) - 1))
            for idx, order in enumerate(sampel)
        ]
    else:
        isi_timeline = [
            ft.Text(
                "Belum ada pesanan masuk hari ini.",
                size=11,
                color=SIDEBAR_CARD_SUB,
            )
        ]

    return ft.Container(
        bgcolor=SIDEBAR_GOLD,
        border_radius=18,
        padding=ft.Padding.symmetric(horizontal=14, vertical=14),
        on_click=on_lihat_antrean,
        content=ft.Column(
            spacing=10,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.HISTORY, size=18, color=CARD_BG),
                        ft.Text(
                            "Aktivitas Antrean",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                    ],
                ),
                ft.Column(
                    spacing=2,
                    tight=True,
                    controls=isi_timeline,
                ),
            ],
        ),
    )


def build_penjual_sidebar(state: dict, callbacks: dict) -> ft.Stack:
    nama = state.get("penjual_nama", "Wawan mks")
    alamat = state.get(
        "penjual_alamat",
        "Jl. Ir. H. Juanda No. 101, Kec. Coblong, Kota Bandung",
    )
    hasil_algo = state.get("penjual_hasil_algo") or {}
    antrean_detail = hasil_algo.get("antrean_detail") or []

    header_section = ft.Container(
        padding=ft.Padding.only(left=20, right=18, top=22, bottom=18),
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Text(
                    "K5FooD",
                    font_family=FONT_HEADER,
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
                ft.Container(height=14),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        _avatar_sidebar(),
                        ft.Container(
                            bgcolor=ORDER_GREEN,
                            border=ft.Border.all(1.2, CARD_BG),
                            border_radius=18,
                            padding=ft.Padding.symmetric(horizontal=14, vertical=7),
                            on_click=callbacks["ubah_profil_penjual"],
                            content=ft.Row(
                                spacing=6,
                                tight=True,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.EDIT_OUTLINED,
                                        size=15,
                                        color=CARD_BG,
                                    ),
                                    ft.Text(
                                        "Ubah",
                                        size=12,
                                        weight=ft.FontWeight.BOLD,
                                        color=CARD_BG,
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
                ft.Container(height=12),
                ft.Container(
                    bgcolor=ORDER_GREEN,
                    border=ft.Border.all(1, SIDEBAR_BADGE_BORDER),
                    border_radius=16,
                    padding=ft.Padding.symmetric(horizontal=11, vertical=4),
                    content=ft.Row(
                        spacing=5,
                        tight=True,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.STOREFRONT_OUTLINED,
                                size=13,
                                color=SIDEBAR_BADGE_BORDER,
                            ),
                            ft.Text(
                                "Penjual",
                                size=10.5,
                                weight=ft.FontWeight.BOLD,
                                color=CARD_BG,
                            ),
                        ],
                    ),
                ),
                ft.Container(height=10),
                ft.Text(
                    nama,
                    font_family=FONT_HEADER,
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                    max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                ft.Container(height=2),
                ft.Text(
                    alamat,
                    size=10.5,
                    color=SIDEBAR_SUB_COLOR,
                    max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
            ],
        ),
    )

    body_section = ft.Container(
        expand=True,
        bgcolor=CARD_BG,
        border_radius=ft.BorderRadius.only(
            top_left=18,
            top_right=18,
            bottom_right=24,
        ),
        padding=ft.Padding.only(left=14, right=14, top=16, bottom=14),
        content=ft.Column(
            expand=True,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Column(
                    spacing=4,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    controls=[
                        _item_menu(
                            ft.Icons.SWAP_HORIZ,
                            "Ganti ke Mode Pembeli",
                            callbacks["kembali_pilih_peran"],
                            aktif=True,
                        ),
                        _item_menu(
                            ft.Icons.SETTINGS_OUTLINED,
                            "Pengaturan",
                            callbacks["buka_pengaturan_penjual"],
                        ),
                        _item_menu(
                            ft.Icons.HELP_OUTLINE,
                            "Bantuan",
                            callbacks["buka_bantuan_penjual"],
                        ),
                    ],
                ),
                ft.Column(
                    spacing=12,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    controls=[
                        _kartu_aktivitas_penjual(
                            antrean_detail,
                            callbacks["lihat_antrean"],
                        ),
                        ft.Container(
                            bgcolor=CARD_BG,
                            border=ft.Border.all(1.1, BORDER_LIGHT),
                            border_radius=12,
                            padding=ft.Padding.symmetric(vertical=11),
                            alignment=ft.Alignment.CENTER,
                            on_click=callbacks["keluar_penjual"],
                            content=ft.Row(
                                spacing=8,
                                tight=True,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.LOGOUT,
                                        size=18,
                                        color=SIDEBAR_LOGOUT_FG,
                                    ),
                                    ft.Text(
                                        "Sign Out",
                                        size=13,
                                        weight=ft.FontWeight.BOLD,
                                        color=SIDEBAR_LOGOUT_FG,
                                    ),
                                ],
                            ),
                        ),
                        ft.Text(
                            "Version 1.0.0",
                            size=10,
                            color=SIDEBAR_VERSION_COLOR,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
            ],
        ),
    )

    drawer = ft.Container(
        left=0,
        top=0,
        bottom=0,
        width=292,
        bgcolor=SIDEBAR_HEADER_BG,
        border_radius=ft.BorderRadius.only(top_right=24, bottom_right=24),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=24,
            color=ft.Colors.with_opacity(0.22, "#000000"),
            offset=ft.Offset(6, 0),
        ),
        content=ft.Column(
            spacing=0,
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[header_section, body_section],
        ),
    )

    backdrop = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        bgcolor=ft.Colors.with_opacity(0.45, "#000000"),
        on_click=callbacks["tutup_menu_penjual"],
    )

    return ft.Stack(
        controls=[backdrop, drawer],
    )