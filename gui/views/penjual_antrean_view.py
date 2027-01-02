import flet as ft

from algorithms.dashboard_bridge import LABEL_METODE, METODE_OPTIONS
from gui.theme import (
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)
from gui.views.penjual_dashboard_view import build_penjual_bottom_nav

BADGE_ONLINE_BG = "#FBF0C9"
BADGE_ONLINE_FG = "#7E6114"

BADGE_BARU_BG = "#FDF2CA"
BADGE_BARU_FG = "#8A6A1C"
BADGE_DIMASAK_BG = "#CBEAD2"
BADGE_DIMASAK_FG = "#215B34"
BADGE_SELESAI_BG = "#EFEBE4"
BADGE_SELESAI_FG = "#5E5B56"
BADGE_TERLAMBAT_BG = "#FDE1DF"
BADGE_TERLAMBAT_FG = "#B83933"

NOMOR_BG = "#EDF1EE"
NOMOR_BORDER = "#D5DDD7"
TIMER_GOLD = "#A77C25"

_FILTER_TABS = [
    ("semua", "Semua"),
    ("baru", "Baru"),
    ("dimasak", "Dimasak"),
    ("selesai", "Selesai"),
]


def _badge_status(status: str) -> ft.Container:
    gaya = {
        "baru": ("Baru", BADGE_BARU_BG, BADGE_BARU_FG),
        "dimasak": ("Dimasak", BADGE_DIMASAK_BG, BADGE_DIMASAK_FG),
        "selesai": ("Selesai", BADGE_SELESAI_BG, BADGE_SELESAI_FG),
    }
    label, bg, fg = gaya.get(status, ("Baru", BADGE_BARU_BG, BADGE_BARU_FG))
    return ft.Container(
        bgcolor=bg,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=11, vertical=5),
        content=ft.Text(
            label,
            size=11.5,
            weight=ft.FontWeight.W_600,
            color=fg,
        ),
    )


def _badge_channel(channel: str) -> ft.Container:
    if channel == "offline":
        return ft.Container(
            bgcolor=CARD_BG,
            border=ft.Border.all(1, ORDER_GREEN),
            border_radius=12,
            padding=ft.Padding.symmetric(horizontal=12, vertical=4),
            content=ft.Text(
                "Offline",
                size=11.5,
                weight=ft.FontWeight.W_600,
                color=ORDER_GREEN,
            ),
        )
    return ft.Container(
        bgcolor=BADGE_ONLINE_BG,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=12, vertical=5),
        content=ft.Text(
            "Online",
            size=11.5,
            weight=ft.FontWeight.W_600,
            color=BADGE_ONLINE_FG,
        ),
    )


def _badge_terlambat() -> ft.Container:
    return ft.Container(
        bgcolor=BADGE_TERLAMBAT_BG,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=11, vertical=5),
        content=ft.Text(
            "Terlambat",
            size=11.5,
            weight=ft.FontWeight.W_600,
            color=BADGE_TERLAMBAT_FG,
        ),
    )


def _panel_dropdown_metode(metode_aktif: str, on_pilih_metode) -> ft.Container:
    items = []
    for kode, label, keterangan in METODE_OPTIONS:
        aktif = kode == metode_aktif
        items.append(
            ft.Container(
                bgcolor="#EAF2EE" if aktif else CARD_BG,
                border_radius=10,
                padding=ft.Padding.symmetric(horizontal=12, vertical=9),
                on_click=lambda e, k=kode: on_pilih_metode(k),
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Column(
                            spacing=1,
                            tight=True,
                            controls=[
                                ft.Text(
                                    label,
                                    size=12.5,
                                    weight=ft.FontWeight.BOLD if aktif else ft.FontWeight.W_600,
                                    color=ORDER_GREEN if aktif else TEXT_DARK,
                                ),
                                ft.Text(
                                    keterangan,
                                    size=10.5,
                                    color=TEXT_MUTED,
                                ),
                            ],
                        ),
                        ft.Icon(
                            ft.Icons.CHECK_ROUNDED,
                            size=17,
                            color=ORDER_GREEN,
                        )
                        if aktif
                        else ft.Container(width=17),
                    ],
                ),
            )
        )

    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=14,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=soft_shadow(),
        padding=ft.Padding.all(6),
        content=ft.Column(spacing=4, tight=True, controls=items),
    )


def _kartu_pesanan(order: dict, on_ubah_status, on_buka_detail=None):
    status = order.get("status", "baru")
    channel = order.get("channel", "online")
    order_id = order.get("id", "-")
    nomor = order.get("nomor_urut", 1)
    jam = order.get("jam_masuk", "17:56")
    jml_item = order.get("jumlah_item", 1)
    durasi = order.get("durasi", 5)
    is_terlambat = bool(order.get("is_terlambat", False))

    status_badges = [_badge_status(status)]
    if is_terlambat and status != "selesai":
        status_badges.append(_badge_terlambat())

    if status == "baru":
        aksi_kanan = ft.Container(
            bgcolor=ORDER_GREEN,
            border_radius=20,
            padding=ft.Padding.symmetric(horizontal=16, vertical=8),
            on_click=lambda e, oid=order_id: on_ubah_status(oid, "dimasak"),
            content=ft.Text(
                "Mulai Masak",
                size=12,
                weight=ft.FontWeight.W_600,
                color=CARD_BG,
            ),
        )
    elif status == "dimasak":
        aksi_kanan = ft.Container(
            bgcolor=ORDER_GREEN,
            border_radius=20,
            padding=ft.Padding.symmetric(horizontal=14, vertical=8),
            on_click=lambda e, oid=order_id: on_ubah_status(oid, "selesai"),
            content=ft.Text(
                "Tandai Selesai",
                size=12,
                weight=ft.FontWeight.W_600,
                color=CARD_BG,
            ),
        )
    else:
        aksi_kanan = ft.Row(
            spacing=5,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.CHECK_CIRCLE_OUTLINE,
                    size=16,
                    color="#3C5A48",
                ),
                ft.Text(
                    "Siap diambil",
                    size=12,
                    color="#4A5550",
                    weight=ft.FontWeight.W_500,
                ),
            ],
        )

    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=18,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=14, vertical=13),
        on_click=(lambda e, oid=order_id: on_buka_detail(oid)) if on_buka_detail else None,
        content=ft.Column(
            spacing=10,
            tight=True,
            controls=[
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            expand=True,
                            spacing=9,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    width=30,
                                    height=30,
                                    border_radius=15,
                                    bgcolor=NOMOR_BG,
                                    border=ft.Border.all(1, NOMOR_BORDER),
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Text(
                                        str(nomor),
                                        size=12.5,
                                        weight=ft.FontWeight.BOLD,
                                        color=ORDER_GREEN,
                                    ),
                                ),
                                ft.Text(
                                    f"#{order_id}",
                                    size=15,
                                    weight=ft.FontWeight.BOLD,
                                    color=ORDER_GREEN,
                                ),
                                ft.Row(
                                    spacing=3,
                                    tight=True,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[
                                        ft.Icon(
                                            ft.Icons.SCHEDULE,
                                            size=13.5,
                                            color=TEXT_MUTED,
                                        ),
                                        ft.Text(
                                            jam,
                                            size=11.5,
                                            color=TEXT_MUTED,
                                        ),
                                    ],
                                ),
                            ],
                        ),
                        _badge_channel(channel),
                    ],
                ),
                ft.Row(
                    spacing=14,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            spacing=5,
                            tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.SHOPPING_BAG_OUTLINED,
                                    size=15,
                                    color="#5F6662",
                                ),
                                ft.Text(
                                    f"{jml_item} item",
                                    size=12,
                                    color="#4A504D",
                                ),
                            ],
                        ),
                        ft.Row(
                            spacing=4,
                            tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.TIMER_OUTLINED,
                                    size=15,
                                    color=TIMER_GOLD,
                                ),
                                ft.Text(
                                    f"± {durasi} mnt",
                                    size=12,
                                    color="#4A504D",
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Container(height=1, bgcolor="#EEEAE2"),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            spacing=6,
                            tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=status_badges,
                        ),
                        aksi_kanan,
                    ],
                ),
            ],
        ),
    )


def build_antrean_penjual_view(state: dict, callbacks: dict, bottom_nav_area: ft.Container) -> list:
    hasil_algo = state.get("penjual_hasil_algo") or {}
    semua_detail = hasil_algo.get("antrean_detail", [])
    aktif_count = hasil_algo.get("aktif", 0)
    metode_aktif = state.get("penjual_metode", "FIFO")
    filter_aktif = state.get("antrean_filter", "semua")
    dropdown_buka = state.get("show_metode_dropdown", False)

    if filter_aktif == "terlambat":
        daftar_tampil = [
            o for o in semua_detail if o.get("is_terlambat") and o.get("status") != "selesai"
        ]
    elif filter_aktif == "semua":
        daftar_tampil = semua_detail
    else:
        daftar_tampil = [o for o in semua_detail if o.get("status") == filter_aktif]

    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=40,
                height=40,
                border_radius=20,
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["buka_menu_penjual"],
                content=ft.Icon(ft.Icons.MENU, size=24, color=TEXT_DARK),
            ),
            ft.Text(
                "K5FooD",
                font_family=FONT_HEADER,
                size=18,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Container(width=40, height=40),
        ],
    )

    label_metode = LABEL_METODE.get(metode_aktif, metode_aktif)
    baris_judul = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.END,
        controls=[
            ft.Column(
                expand=True,
                spacing=2,
                tight=True,
                controls=[
                    ft.Text(
                        "Antrean Pesanan",
                        font_family=FONT_HEADER,
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ORDER_GREEN,
                    ),
                    ft.Text(
                        f"{aktif_count} pesanan aktif hari ini",
                        size=11.5,
                        color=TEXT_MUTED,
                    ),
                ],
            ),
            ft.Column(
                spacing=4,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.END,
                controls=[
                    ft.Text(
                        "Strategi Antrean",
                        size=10.5,
                        color="#4A504D",
                    ),
                    ft.Container(
                        width=128,
                        bgcolor=CARD_BG,
                        border_radius=12,
                        border=ft.Border.all(1, BORDER_LIGHT),
                        shadow=soft_shadow(),
                        padding=ft.Padding.symmetric(horizontal=12, vertical=7),
                        on_click=callbacks["toggle_metode_dropdown"],
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    label_metode,
                                    size=12.5,
                                    weight=ft.FontWeight.W_600,
                                    color=ORDER_GREEN,
                                ),
                                ft.Icon(
                                    ft.Icons.KEYBOARD_ARROW_UP
                                    if dropdown_buka
                                    else ft.Icons.KEYBOARD_ARROW_DOWN,
                                    size=18,
                                    color=TEXT_DARK,
                                ),
                            ],
                        ),
                    ),
                ],
            ),
        ],
    )

    chips = []
    tab_list = list(_FILTER_TABS)
    if filter_aktif == "terlambat":
        tab_list.append(("terlambat", "Terlambat"))

    for fid, label in tab_list:
        aktif = fid == filter_aktif
        if fid == "terlambat" and aktif:
            bg, fg, border = BADGE_TERLAMBAT_FG, CARD_BG, None
        elif aktif:
            bg, fg, border = ORDER_GREEN, CARD_BG, None
        else:
            bg, fg, border = CARD_BG, "#3C423E", ft.Border.all(1, BORDER_LIGHT)

        chips.append(
            ft.Container(
                bgcolor=bg,
                border=border,
                border_radius=20,
                shadow=None if aktif else soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=15, vertical=7),
                on_click=lambda e, key=fid: callbacks["pilih_filter_antrean"](key),
                content=ft.Text(
                    label,
                    size=12,
                    weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
                    color=fg,
                ),
            )
        )

    baris_chip = ft.Row(
        spacing=8,
        scroll=ft.ScrollMode.HIDDEN,
        controls=chips,
    )

    konten = [header, baris_judul]
    if dropdown_buka:
        konten.append(
            _panel_dropdown_metode(metode_aktif, callbacks["pilih_metode_antrean"])
        )
    konten.append(baris_chip)

    if daftar_tampil:
        for order in daftar_tampil:
            konten.append(
                _kartu_pesanan(
                    order,
                    callbacks["ubah_status_pesanan"],
                    callbacks["buka_detail_pesanan"],
                )
            )
    else:
        konten.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=18,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=20, vertical=28),
                content=ft.Column(
                    spacing=6,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.INBOX_OUTLINED,
                            size=32,
                            color=TEXT_MUTED,
                        ),
                        ft.Text(
                            "Belum ada pesanan di filter ini",
                            size=13,
                            weight=ft.FontWeight.W_600,
                            color=TEXT_DARK,
                        ),
                    ],
                ),
            )
        )

    bottom_nav_area.padding = ft.Padding.all(0)
    bottom_nav_area.bgcolor = CARD_BG
    bottom_nav_area.content = build_penjual_bottom_nav("antrean", callbacks["ganti_tab_penjual"])

    return konten