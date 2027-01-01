import os
import flet as ft

from gui.theme import (
    ASSETS_DIR,
    BG_COLOR,
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


PENJUAL_DOT_GOLD = "#B8912C"
PENJUAL_DOT_DIMASAK = "#5A8A6E"
PENJUAL_DOT_DIAMBIL = "#B8C1BB"
PENJUAL_DOT_BATAL = "#C04A38"

GOLD_CARD_BG = "#B8912C"
GOLD_CREAM_BG = "#F8EED1"
CREAM_HEADER_BG = "#F5EBD0"
SAGE_CARD_BG = "#E8EDE9"
RING_TRACK_BG = "#EBE7DF"
TERLAMBAT_BG = "#F9DFDD"
TERLAMBAT_FG = "#A03B33"
PILL_TREND_BG = "#F4EFE2"
HERO_GRADIENT_CENTER = "#082717"
HERO_SUB_COLOR = "#CAD6CE"
DIVIDER_SOFT = "#E7E2D8"
FONT_HEADER_REG = "Playfair Display SC Regular"

_NAV_ITEMS = [
    ("ringkasan", "Ringkasan", ft.Icons.GRID_VIEW_OUTLINED),
    ("antrean", "Antrean", ft.Icons.RECEIPT_LONG_OUTLINED),
    ("menu", "Menu", ft.Icons.RESTAURANT),
    ("hasil", "Hasil", ft.Icons.BAR_CHART),
]


def build_penjual_bottom_nav(tab_aktif: str, on_ganti_tab) -> ft.Container:
    nav_controls = []
    for tab_id, label, icon in _NAV_ITEMS:
        aktif = tab_id == tab_aktif
        warna = PENJUAL_DOT_GOLD if aktif else "#454C47"
        nav_controls.append(
            ft.Container(
                expand=True,
                padding=ft.Padding.symmetric(vertical=9),
                on_click=lambda e, tid=tab_id: on_ganti_tab(tid),
                content=ft.Column(
                    spacing=3,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(icon, size=22, color=warna),
                        ft.Text(
                            label,
                            size=10.5,
                            weight=ft.FontWeight.BOLD if aktif else ft.FontWeight.W_500,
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
                    controls=nav_controls,
                ),
            ],
        ),
    )


def _hero_section(nama: str, online: int, offline: int, on_tambah_offline) -> ft.Stack:
    pill_card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=12),
        content=ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    expand=True,
                    spacing=16,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Column(
                            spacing=1,
                            tight=True,
                            controls=[
                                ft.Text("Online", size=10.5, color=TEXT_MUTED),
                                ft.Text(
                                    str(online),
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color=ORDER_GREEN,
                                ),
                            ],
                        ),
                        ft.Container(width=1, height=28, bgcolor=DIVIDER_SOFT),
                        ft.Column(
                            spacing=1,
                            tight=True,
                            controls=[
                                ft.Text("Offline", size=10.5, color=TEXT_MUTED),
                                ft.Text(
                                    str(offline),
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color=ORDER_GREEN,
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=ORDER_GREEN,
                    border_radius=22,
                    padding=ft.Padding.symmetric(horizontal=15, vertical=10),
                    on_click=on_tambah_offline,
                    content=ft.Row(
                        spacing=5,
                        tight=True,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(ft.Icons.ADD, size=15, color=CARD_BG),
                            ft.Text(
                                "Pesanan Offline",
                                size=11.5,
                                weight=ft.FontWeight.W_600,
                                color=CARD_BG,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    foreground = ft.Column(
        spacing=0,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Container(
                padding=ft.Padding.only(left=22, right=22, top=84, bottom=24),
                content=ft.Column(
                    spacing=4,
                    tight=True,
                    controls=[
                        ft.Text(
                            f"Halo, {nama}",
                            font_family=FONT_HEADER,
                            size=21,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                        ft.Text(
                            "Ini ringkasan pesanan hari ini.",
                            size=12,
                            color=HERO_SUB_COLOR,
                        ),
                    ],
                ),
            ),
            ft.Container(
                padding=ft.Padding.only(left=22, right=22, bottom=14),
                content=pill_card,
            ),
        ],
    )

    return ft.Stack(
        controls=[
            ft.Container(
                top=0,
                left=0,
                right=0,
                bottom=1,
                gradient=ft.RadialGradient(
                    center=ft.Alignment.TOP_CENTER,
                    radius=1.0,
                    colors=[HERO_GRADIENT_CENTER, ORDER_GREEN],
                    stops=[0.04, 1.0],
                ),
            ),
            ft.Container(
                left=0,
                right=0,
                bottom=0,
                height=36,
                bgcolor=BG_COLOR,
                border_radius=ft.BorderRadius.only(top_left=22, top_right=22),
            ),
            foreground,
        ],
    )

    return ft.Stack(
        controls=[
            ft.Container(
                top=0,
                left=0,
                right=0,
                bottom=1,
                gradient=ft.RadialGradient(
                    center=ft.Alignment.TOP_CENTER,
                    radius=1.0,
                    colors=[HERO_GRADIENT_CENTER, ORDER_GREEN],
                    stops=[0.04, 1.0],
                ),
            ),
            ft.Container(
                left=0,
                right=0,
                bottom=0,
                height=32,
                bgcolor=BG_COLOR,
                border_radius=ft.BorderRadius.only(top_left=22, top_right=22),
            ),
            foreground,
        ],
    )

def _kartu_total_pesanan(total: int, selesai: int, terlambat: int, on_terlambat) -> ft.Container:
    progress = max(0.0, min(1.0, (selesai / total) if total > 0 else 0.0))

    donut_ring = ft.Stack(
        width=110,
        height=110,
        controls=[
            ft.ProgressRing(
                width=110,
                height=110,
                value=progress,
                stroke_width=11,
                color=ORDER_GREEN,
                bgcolor=RING_TRACK_BG,
                stroke_cap=ft.StrokeCap.ROUND,
            ),
            ft.Container(
                width=110,
                height=110,
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    spacing=0,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            spacing=3,
                            tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.END,
                            controls=[
                                ft.Text(
                                    str(selesai),
                                    font_family=FONT_HEADER,
                                    size=28,
                                    weight=ft.FontWeight.BOLD,
                                    color=ORDER_GREEN,
                                ),
                                ft.Container(
                                    padding=ft.Padding.only(bottom=3),
                                    content=ft.Text(
                                        f"/ {total}",
                                        size=15,
                                        color="#8F8B84",
                                        weight=ft.FontWeight.W_500,
                                    ),
                                ),
                            ],
                        ),
                        ft.Text("Selesai", size=12.5, color=TEXT_MUTED),
                    ],
                ),
            ),
        ],
    )

    chip_terlambat = ft.Container(
        bgcolor=TERLAMBAT_BG,
        border_radius=16,
        padding=ft.Padding.symmetric(horizontal=10, vertical=5),
        on_click=on_terlambat,
        content=ft.Row(
            spacing=5,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.SCHEDULE, size=14, color=TERLAMBAT_FG),
                ft.Text(
                    f"{terlambat} terlambat",
                    size=11,
                    weight=ft.FontWeight.W_600,
                    color=TERLAMBAT_FG,
                ),
            ],
        ),
    )

    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=22,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=18),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    expand=True,
                    spacing=2,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Text("Total Pesanan", size=12, color=TEXT_MUTED),
                        ft.Text(
                            str(total),
                            font_family=FONT_HEADER,
                            size=38,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text("pesanan hari ini", size=11.5, color=TEXT_MUTED),
                        ft.Container(height=6),
                        chip_terlambat,
                    ],
                ),
                ft.Container(width=12),
                donut_ring,
            ],
        ),
    )


def _dot_stat(warna: str, label: str, count: int) -> ft.Row:
    return ft.Row(
        spacing=5,
        tight=True,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(width=7, height=7, border_radius=4, bgcolor=warna),
            ft.Text(label, size=11.5, color="#4C524E"),
            ft.Text(
                str(count),
                size=11.5,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
        ],
    )


def _ikon_dimasak() -> ft.Control:
    for rel_path in ("image/chef_hat.png", "image/chef_hat.svg"):
        abs_path = os.path.join(BASE_DIR, ASSETS_DIR, rel_path)
        if os.path.exists(abs_path):
            return ft.Image(
                src=rel_path,
                width=24,
                height=24,
                fit=ft.BoxFit.CONTAIN,
            )
    return ft.Icon(
        ft.Icons.SOUP_KITCHEN_OUTLINED,
        size=24,
        color=ORDER_GREEN,
    )


def _section_status_pesanan(
    baru: int,
    dimasak: int,
    selesai: int,
    diambil: int,
    dibatalkan: int,
    on_lihat_antrean,
    on_pilih_status,
) -> ft.Column:
    kartu_baru = ft.Container(
        expand=True,
        height=153.5,
        bgcolor=CARD_BG,
        border_radius=ft.BorderRadius.only(
            top_left=20,
            bottom_left=20,
            top_right=0,
            bottom_right=0,
        ),
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=16, vertical=14),
        on_click=lambda e: on_pilih_status("baru"),
        content=ft.Column(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Container(
                            width=38,
                            height=38,
                            border_radius=19,
                            bgcolor=GOLD_CREAM_BG,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                ft.Icons.NOTIFICATIONS_OUTLINED,
                                size=20,
                                color=PENJUAL_DOT_GOLD,
                            ),
                        ),
                        ft.Container(
                            width=8,
                            height=8,
                            border_radius=4,
                            bgcolor=PENJUAL_DOT_GOLD,
                        ),
                    ],
                ),
                ft.Column(
                    spacing=1,
                    tight=True,
                    controls=[
                        ft.Text(
                            str(baru),
                            font_family=FONT_HEADER,
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            "Baru",
                            size=12.5,
                            weight=ft.FontWeight.W_500,
                            color=ORDER_GREEN,
                        ),
                        ft.Text("Perlu diterima", size=10.5, color=TEXT_MUTED),
                    ],
                ),
            ],
        ),
    )

    kartu_dimasak = ft.Container(
        expand=True,
        height=153.5,
        bgcolor=SAGE_CARD_BG,
        border_radius=ft.BorderRadius.only(
            top_left=0,
            bottom_left=0,
            top_right=20,
            bottom_right=20,
        ),
        padding=ft.Padding.symmetric(horizontal=16, vertical=14),
        on_click=lambda e: on_pilih_status("dimasak"),
        content=ft.Column(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Container(
                    width=38,
                    height=38,
                    alignment=ft.Alignment.CENTER_LEFT,
                    content=_ikon_dimasak(),
                ),
                ft.Column(
                    spacing=1,
                    tight=True,
                    controls=[
                        ft.Text(
                            str(dimasak),
                            font_family=FONT_HEADER,
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            "Dimasak",
                            size=12.5,
                            weight=ft.FontWeight.W_500,
                            color=ORDER_GREEN,
                        ),
                        ft.Text("Sedang diproses", size=10.5, color=TEXT_MUTED),
                    ],
                ),
            ],
        ),
    )

    strip_ringkas = ft.Container(
        padding=ft.Padding.only(left=4, right=2, top=6, bottom=2),
        on_click=lambda e: on_pilih_status("selesai"),
        content=ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    expand=True,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=9,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        _dot_stat(ORDER_GREEN, "Selesai", selesai),
                        ft.Text("·", size=12, color="#9BA19D"),
                        _dot_stat(PENJUAL_DOT_DIAMBIL, "Diambil", diambil),
                        ft.Text("·", size=12, color="#9BA19D"),
                        _dot_stat(PENJUAL_DOT_BATAL, "Dibatalkan", dibatalkan),
                    ],
                ),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, size=18, color="#6A706C"),
            ],
        ),
    )

    return ft.Column(
        spacing=12,
        tight=True,
        controls=[
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        "Status Pesanan",
                        font_family=FONT_HEADER,
                        size=16.5,
                        weight=ft.FontWeight.BOLD,
                        color=ORDER_GREEN,
                    ),
                    ft.Container(
                        padding=ft.Padding.symmetric(horizontal=2, vertical=4),
                        on_click=on_lihat_antrean,
                        content=ft.Row(
                            spacing=4,
                            tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    "Lihat Antrean",
                                    size=11.5,
                                    weight=ft.FontWeight.W_600,
                                    color=ORDER_GREEN,
                                ),
                                ft.Icon(ft.Icons.ARROW_FORWARD, size=14, color=ORDER_GREEN),
                            ],
                        ),
                    ),
                ],
            ),
            ft.Row(
                spacing=10,
                controls=[kartu_baru, kartu_dimasak],
            ),
            strip_ringkas,
        ],
    )

def _kartu_avg_tunggu(avg_detik: int, trend_label: str, trend_arah: str) -> ft.Container:
    menit, detik = divmod(max(0, int(avg_detik)), 60)

    def _satuan_text(label: str) -> ft.Container:
        return ft.Container(
            padding=ft.Padding.only(bottom=3),
            content=ft.Text(
                label,
                font_family=FONT_HEADER_REG,
                size=16,
                color=HERO_SUB_COLOR,
            ),
        )

    waktu_parts = [
        ft.Text(
            str(menit),
            font_family=FONT_HEADER,
            size=30,
            weight=ft.FontWeight.BOLD,
            color=CARD_BG,
        ),
        _satuan_text("mnt"),
    ]
    if detik > 0:
        waktu_parts.extend(
            [
                ft.Container(width=6),
                ft.Text(
                    str(detik),
                    font_family=FONT_HEADER,
                    size=30,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
                _satuan_text("dtk"),
            ]
        )

    if trend_arah == "lebih_cepat":
        ikon_trend = ft.Icons.ARROW_DOWNWARD
        warna_trend = ORDER_GREEN
    elif trend_arah == "lebih_lambat":
        ikon_trend = ft.Icons.ARROW_UPWARD
        warna_trend = TERLAMBAT_FG
    else:
        ikon_trend = ft.Icons.REMOVE
        warna_trend = ORDER_GREEN

    badge_trend = ft.Container(
        bgcolor=PILL_TREND_BG,
        border_radius=16,
        padding=ft.Padding.symmetric(horizontal=11, vertical=6),
        content=ft.Row(
            spacing=4,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ikon_trend, size=13, color=warna_trend),
                ft.Text(
                    trend_label,
                    size=10.5,
                    weight=ft.FontWeight.W_600,
                    color=warna_trend,
                ),
            ],
        ),
    )

    ring_dekor = ft.Container(
        left=-88,
        top=12,
        width=136,
        height=136,
        border_radius=68,
        bgcolor=ft.Colors.with_opacity(0.08, "#FFFFFF"),
        border=ft.Border.all(1, ft.Colors.with_opacity(0.16, "#FFFFFF")),
    )

    bagian_atas = ft.Container(
        bgcolor=CREAM_HEADER_BG,
        border_radius=22,
        padding=ft.Padding.symmetric(horizontal=16, vertical=13),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    spacing=8,
                    tight=True,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.TIMER_OUTLINED, size=18, color=PENJUAL_DOT_GOLD),
                        ft.Text(
                            "Rata-rata Waktu Tunggu",
                            size=13,
                            weight=ft.FontWeight.W_600,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
                ft.Text("Hari ini", size=11.5, color="#6F6B61"),
            ],
        ),
    )

    bagian_bawah = ft.Container(
        height=92,
        border_radius=ft.BorderRadius.only(bottom_left=22, bottom_right=22),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Stack(
            controls=[
                ring_dekor,
                ft.Container(
                    left=0,
                    right=0,
                    top=0,
                    bottom=0,
                    padding=ft.Padding.only(left=20, right=18, top=16, bottom=14),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.END,
                        controls=[
                            ft.Container(
                                padding=ft.Padding.only(bottom=8),
                                content=ft.Row(
                                    spacing=5,
                                    tight=True,
                                    vertical_alignment=ft.CrossAxisAlignment.END,
                                    controls=waktu_parts,
                                ),
                            ),
                            badge_trend,
                        ],
                    ),
                ),
            ],
        ),
    )

    return ft.Container(
        border_radius=22,
        shadow=soft_shadow(),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Stack(
            controls=[
                ft.Container(
                    top=20,
                    left=0,
                    right=0,
                    bottom=0,
                    bgcolor=ORDER_GREEN,
                    border_radius=ft.BorderRadius.only(bottom_left=22, bottom_right=22),
                ),
                ft.Column(
                    spacing=0,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    controls=[bagian_atas, bagian_bawah],
                ),
            ],
        ),
    )

def _kartu_kelola_antrean(on_lihat_antrean) -> ft.Container:
    return ft.Container(
        bgcolor=GOLD_CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=16),
        on_click=on_lihat_antrean,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    expand=True,
                    spacing=3,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Kelola Antrean",
                            size=15.5,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            "Lihat dan proses pesanan yang masuk",
                            size=11.5,
                            color="#3B331C",
                        ),
                    ],
                ),
                ft.Container(
                    width=42,
                    height=42,
                    border_radius=21,
                    bgcolor=CARD_BG,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.ARROW_FORWARD, size=20, color=ORDER_GREEN),
                ),
            ],
        ),
    )


def build_dashboard_penjual_view(
    state: dict,
    callbacks: dict,
    bottom_nav_area: ft.Container,
) -> list:
    ringkasan = state.get("penjual_ringkasan") or {}
    hasil_algo = state.get("penjual_hasil_algo") or {}
    counts = hasil_algo.get("counts_status") or {}

    nama = state.get("penjual_nama", "Wawan mks")
    total = int(ringkasan.get("total", 0))
    online = int(ringkasan.get("online", 0))
    offline = int(ringkasan.get("offline", 0))
    terlambat = int(ringkasan.get("terlambat", 0))
    avg_detik = int(ringkasan.get("avg_tunggu_detik", 0))

    trend_label = ringkasan.get("trend_label") or f"Strategi {state.get('penjual_metode', 'FIFO')}"
    trend_arah = ringkasan.get("trend_arah", "baseline")

    baru = int(counts.get("baru", 0))
    dimasak = int(counts.get("dimasak", 0))
    selesai = int(counts.get("selesai", 0))
    diambil = int(counts.get("diambil", 0))
    dibatalkan = int(counts.get("dibatalkan", 0))

    header_dummy = ft.Container(height=0)

    hero = _hero_section(
        nama=nama,
        online=online,
        offline=offline,
        on_tambah_offline=callbacks["tambah_pesanan_offline"],
    )

    body = ft.Container(
        padding=ft.Padding.only(left=20, right=20, top=10, bottom=20),
        content=ft.Column(
            spacing=16,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                _kartu_total_pesanan(
                    total=total,
                    selesai=selesai,
                    terlambat=terlambat,
                    on_terlambat=lambda e: callbacks["pilih_status_penjual"]("terlambat"),
                ),
                _section_status_pesanan(
                    baru=baru,
                    dimasak=dimasak,
                    selesai=selesai,
                    diambil=diambil,
                    dibatalkan=dibatalkan,
                    on_lihat_antrean=callbacks["lihat_antrean"],
                    on_pilih_status=callbacks["pilih_status_penjual"],
                ),
                _kartu_avg_tunggu(
                    avg_detik=avg_detik,
                    trend_label=trend_label,
                    trend_arah=trend_arah,
                ),
                _kartu_kelola_antrean(callbacks["lihat_antrean"]),
            ],
        ),
    )

    bottom_nav_area.padding = ft.Padding.all(0)
    bottom_nav_area.bgcolor = CARD_BG
    bottom_nav_area.content = build_penjual_bottom_nav(
        "ringkasan",
        callbacks["ganti_tab_penjual"],
    )

    return [header_dummy, hero, body]