from datetime import datetime
import flet as ft

from gui.theme import (
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    GOLD_ACCENT,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)

PENJUAL_HERO_DARK = "#102D20"
PENJUAL_GOLD_HEADER = "#B8933B"
PENJUAL_LATE_BG = "#F9DEDE"
PENJUAL_LATE_TEXT = "#A83B28"
PENJUAL_ICON_BG = "#EAF1EC"
PENJUAL_PILL_BORDER = "#E5E2DA"
PENJUAL_DOT_DIMASAK = "#4C7F63"
PENJUAL_DOT_GOLD = "#C8A44C"
PENJUAL_NAV_MUTED = "#6E7570"

_BULAN_ID = [
    "",
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]


def _tanggal_indo(dt: datetime | None = None) -> str:
    now = dt or datetime.now()
    return f"{now.day} {_BULAN_ID[now.month]} {now.year}"


def _format_durasi(detik: int) -> str:
    detik = max(0, int(detik))
    menit, sisa = divmod(detik, 60)
    if menit == 0:
        return f"{sisa} dtk"
    if sisa == 0:
        return f"{menit} menit"
    return f"{menit} menit {sisa} dtk"


def _lingkaran_motif(
    diameter: float,
    color: str,
    left: float | None = None,
    right: float | None = None,
    top: float | None = None,
    bottom: float | None = None,
    stroke: float = 2,
) -> ft.Container:
    return ft.Container(
        left=left,
        right=right,
        top=top,
        bottom=bottom,
        width=diameter,
        height=diameter,
        border_radius=diameter / 2,
        border=ft.Border.all(stroke, color),
    )


def _badge_ikon(icon, icon_color: str, bg_color: str) -> ft.Container:
    return ft.Container(
        width=40,
        height=40,
        border_radius=20,
        bgcolor=bg_color,
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(icon, size=20, color=icon_color),
    )


def _kartu_metrik_kecil(
    label: str,
    angka: int,
    icon,
    on_click=None,
) -> ft.Container:
    return ft.Container(
        expand=True,
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=16, vertical=16),
        on_click=on_click,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    spacing=6,
                    tight=True,
                    controls=[
                        ft.Text(label, size=12.5, color=TEXT_MUTED),
                        ft.Text(
                            str(angka),
                            font_family=FONT_HEADER,
                            size=30,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
                _badge_ikon(icon, ORDER_GREEN, PENJUAL_ICON_BG),
            ],
        ),
    )


def _chip_status(
    label: str,
    count: int,
    dot_color: str,
    aktif: bool,
    on_click,
) -> ft.Container:
    return ft.Container(
        bgcolor=ORDER_GREEN if aktif else CARD_BG,
        border_radius=20,
        border=None if aktif else ft.Border.all(1, PENJUAL_PILL_BORDER),
        shadow=None if aktif else soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=14, vertical=8),
        on_click=on_click,
        content=ft.Row(
            tight=True,
            spacing=7,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=8,
                    height=8,
                    border_radius=4,
                    bgcolor=dot_color,
                ),
                ft.Row(
                    tight=True,
                    spacing=4,
                    controls=[
                        ft.Text(
                            label,
                            size=12.5,
                            weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
                            color=CARD_BG if aktif else TEXT_DARK,
                        ),
                        ft.Text(
                            str(count),
                            size=12.5,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG if aktif else TEXT_DARK,
                        ),
                    ],
                ),
            ],
        ),
    )


def build_penjual_bottom_nav(aktif_tab: str, on_ganti_tab) -> ft.Container:
    tabs = [
        ("ringkasan", "Ringkasan", ft.Icons.GRID_VIEW_OUTLINED),
        ("antrean", "Antrean", ft.Icons.RECEIPT_LONG_OUTLINED),
        ("menu", "Menu", ft.Icons.RESTAURANT),
        ("hasil", "Hasil", ft.Icons.BAR_CHART),
    ]

    item_controls = []
    for tab_id, label, icon in tabs:
        aktif = aktif_tab == tab_id
        warna = ORDER_GREEN if aktif else PENJUAL_NAV_MUTED
        item_controls.append(
            ft.Container(
                expand=True,
                padding=ft.Padding.symmetric(vertical=10),
                on_click=lambda e, tid=tab_id: on_ganti_tab(tid),
                content=ft.Column(
                    spacing=3,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(icon, size=22, color=warna),
                        ft.Text(
                            label,
                            size=11,
                            weight=ft.FontWeight.BOLD if aktif else ft.FontWeight.NORMAL,
                            color=warna,
                        ),
                    ],
                ),
            )
        )

    return ft.Container(
        bgcolor=CARD_BG,
        content=ft.Column(
            spacing=0,
            tight=True,
            controls=[
                ft.Container(height=1, bgcolor=BORDER_LIGHT),
                ft.Row(
                    spacing=0,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=item_controls,
                ),
            ],
        ),
    )


def build_dashboard_penjual_view(
    state: dict,
    callbacks: dict,
    bottom_nav_area: ft.Container | None = None,
) -> list:
    ringkasan = state.get("penjual_ringkasan") or {}
    total_pesanan = int(ringkasan.get("total", 48))
    total_online = int(ringkasan.get("online", 31))
    total_offline = int(ringkasan.get("offline", 17))
    total_terlambat = int(ringkasan.get("terlambat", 3))
    avg_tunggu_detik = int(ringkasan.get("avg_tunggu_detik", 7 * 60 + 20))
    tanggal_str = ringkasan.get("tanggal") or _tanggal_indo()

    status_aktif = state.get("penjual_status_filter", "baru")
    daftar_status = state.get("penjual_status_list") or [
        {"id": "baru", "label": "Baru", "count": 6, "dot": PENJUAL_DOT_GOLD},
        {"id": "dimasak", "label": "Dimasak", "count": 4, "dot": PENJUAL_DOT_DIMASAK},
        {"id": "selesai", "label": "Selesai", "count": 31, "dot": ORDER_GREEN},
    ]

    cb_menu = callbacks.get("buka_menu_penjual")
    cb_antrean = callbacks.get("lihat_antrean")
    cb_offline = callbacks.get("tambah_pesanan_offline")
    cb_filter = callbacks.get("pilih_status_penjual")
    cb_tab = callbacks.get("ganti_tab_penjual")

    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=40,
                height=40,
                border_radius=20,
                alignment=ft.Alignment.CENTER,
                on_click=cb_menu,
                content=ft.Icon(ft.Icons.MENU, size=24, color=TEXT_DARK),
            ),
            ft.Text(
                "K5FooD",
                font_family=FONT_HEADER,
                size=18,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            # Penyeimbang kanan agar judul K5FooD tetap tepat di tengah
            ft.Container(width=40, height=40),
        ],
    )

    judul_section = ft.Text(
        "Ringkasan Hari Ini",
        font_family=FONT_HEADER,
        size=24,
        weight=ft.FontWeight.BOLD,
        color=ORDER_GREEN,
    )

    kartu_total = ft.Container(
        bgcolor=ORDER_GREEN,
        border_radius=24,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=20, vertical=20),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Column(
                    spacing=8,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Total Pesanan",
                            size=13,
                            color=ft.Colors.with_opacity(0.88, CARD_BG),
                        ),
                        ft.Text(
                            str(total_pesanan),
                            font_family=FONT_HEADER,
                            size=38,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                    ],
                ),
                _badge_ikon(
                    ft.Icons.RECEIPT_LONG_OUTLINED,
                    ORDER_GREEN,
                    PENJUAL_ICON_BG,
                ),
            ],
        ),
    )

    baris_channel = ft.Row(
        spacing=12,
        controls=[
            _kartu_metrik_kecil(
                "Online",
                total_online,
                ft.Icons.SMARTPHONE_OUTLINED,
            ),
            _kartu_metrik_kecil(
                "Offline",
                total_offline,
                ft.Icons.STOREFRONT_OUTLINED,
            ),
        ],
    )

    kartu_terlambat = ft.Container(
        bgcolor=PENJUAL_LATE_BG,
        border_radius=22,
        padding=ft.Padding.symmetric(horizontal=20, vertical=18),
        on_click=(
            (lambda e: cb_filter("terlambat")) if cb_filter else cb_antrean
        ),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Column(
                    spacing=6,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Terlambat",
                            size=13,
                            color=PENJUAL_LATE_TEXT,
                        ),
                        ft.Text(
                            str(total_terlambat),
                            font_family=FONT_HEADER,
                            size=34,
                            weight=ft.FontWeight.BOLD,
                            color=PENJUAL_LATE_TEXT,
                        ),
                    ],
                ),
                _badge_ikon(
                    ft.Icons.ACCESS_TIME,
                    PENJUAL_LATE_TEXT,
                    CARD_BG,
                ),
            ],
        ),
    )

    # Kartu rata-rata waktu tunggu (header emas + body hijau tua bermotif cincin)
    kartu_waktu_tunggu = ft.Container(
        border_radius=24,
        shadow=soft_shadow(),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    height=48,
                    bgcolor=PENJUAL_GOLD_HEADER,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=ft.Stack(
                        controls=[
                            _lingkaran_motif(
                                84,
                                ft.Colors.with_opacity(0.14, CARD_BG),
                                left=-22,
                                top=-18,
                                stroke=10,
                            ),
                            _lingkaran_motif(
                                50,
                                ft.Colors.with_opacity(0.14, CARD_BG),
                                left=-5,
                                top=-1,
                                stroke=6,
                            ),
                            ft.Container(
                                left=18,
                                right=18,
                                top=0,
                                bottom=0,
                                alignment=ft.Alignment.CENTER,
                                content=ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[
                                        ft.Text(
                                            "Rata-rata waktu tunggu",
                                            size=13,
                                            weight=ft.FontWeight.W_600,
                                            color=CARD_BG,
                                        ),
                                        ft.Text(
                                            tanggal_str,
                                            size=11.5,
                                            color=ft.Colors.with_opacity(0.92, CARD_BG),
                                        ),
                                    ],
                                ),
                            ),
                        ],
                    ),
                ),
                ft.Container(
                    height=78,
                    bgcolor=PENJUAL_HERO_DARK,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=ft.Stack(
                        controls=[
                            _lingkaran_motif(
                                150,
                                ft.Colors.with_opacity(0.08, CARD_BG),
                                right=-40,
                                top=-26,
                                stroke=10,
                            ),
                            _lingkaran_motif(
                                102,
                                ft.Colors.with_opacity(0.08, CARD_BG),
                                right=-16,
                                top=-2,
                                stroke=8,
                            ),
                            _lingkaran_motif(
                                54,
                                ft.Colors.with_opacity(0.08, CARD_BG),
                                right=8,
                                top=22,
                                stroke=6,
                            ),
                            ft.Container(
                                left=20,
                                right=20,
                                top=0,
                                bottom=0,
                                alignment=ft.Alignment.CENTER_LEFT,
                                content=ft.Text(
                                    _format_durasi(avg_tunggu_detik),
                                    font_family=FONT_HEADER,
                                    size=26,
                                    weight=ft.FontWeight.BOLD,
                                    color=CARD_BG,
                                ),
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    baris_chip_status = ft.Row(
        scroll=ft.ScrollMode.AUTO,
        spacing=10,
        controls=[
            _chip_status(
                item["label"],
                int(item["count"]),
                item.get("dot", ORDER_GREEN),
                status_aktif == item["id"],
                (
                    (lambda e, sid=item["id"]: cb_filter(sid))
                    if cb_filter
                    else None
                ),
            )
            for item in daftar_status
        ],
    )

    tombol_aksi = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Container(
                height=52,
                border_radius=26,
                bgcolor=ORDER_GREEN,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=cb_antrean,
                content=ft.Text(
                    "Lihat Antrean",
                    size=14.5,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
            ),
            ft.Container(
                height=52,
                border_radius=26,
                bgcolor=CARD_BG,
                border=ft.Border.all(1.2, ORDER_GREEN),
                alignment=ft.Alignment.CENTER,
                on_click=cb_offline,
                content=ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.ADD, size=20, color=ORDER_GREEN),
                        ft.Text(
                            "Tambah Pesanan Offline",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
            ),
        ],
    )

    if bottom_nav_area is not None:
        bottom_nav_area.padding = ft.Padding.all(0)
        bottom_nav_area.bgcolor = CARD_BG
        bottom_nav_area.content = build_penjual_bottom_nav(
            state.get("penjual_tab", "ringkasan"),
            cb_tab if cb_tab else (lambda tid: None),
        )

    return [
        header,
        judul_section,
        kartu_total,
        baris_channel,
        kartu_terlambat,
        kartu_waktu_tunggu,
        baris_chip_status,
        tombol_aksi,
    ]