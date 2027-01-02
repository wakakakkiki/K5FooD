import flet as ft

from algorithms.dashboard_bridge import SKENARIO_SIMULASI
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

PARAM_BG = "#F6F2EA"
GOLD_BAR = "#B8912C"
BEST_BADGE_BG = "#FBF0C9"
BEST_BADGE_FG = "#7E6114"
DIVIDER_COLOR = "#EEEAE2"
INFO_BG = "#EAF2EE"
ERROR_BG = "#FDE1DF"
ERROR_FG = "#B83933"


def _fmt_angka_id(val: float, desimal: int = 1) -> str:
    return f"{float(val):.{desimal}f}".replace(".", ",")


def _fmt_maks_id(val: float) -> str:
    angka = float(val)
    if angka.is_integer():
        return f"{int(angka)} mnt"
    return f"{_fmt_angka_id(angka, 1)} mnt"


def _kotak_parameter(label: str, field_key: str, nilai_awal: str, on_change, suffix: str = "") -> ft.Container:
    field_controls = [
        ft.TextField(
            value=str(nilai_awal),
            border=ft.InputBorder.NONE,
            dense=True,
            expand=True,
            content_padding=ft.Padding.symmetric(vertical=2, horizontal=0),
            text_size=15.5,
            color=ORDER_GREEN,
            cursor_color=ORDER_GREEN,
            keyboard_type=ft.KeyboardType.NUMBER,
            text_style=ft.TextStyle(
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            on_change=lambda e, k=field_key: on_change(k, e.control.value),
        )
    ]
    if suffix:
        field_controls.append(
            ft.Text(
                suffix,
                size=13.5,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            )
        )

    return ft.Container(
        expand=True,
        bgcolor=PARAM_BG,
        border_radius=14,
        padding=ft.Padding.symmetric(horizontal=13, vertical=10),
        content=ft.Column(
            spacing=3,
            tight=True,
            controls=[
                ft.Text(
                    label,
                    size=10.5,
                    color=TEXT_MUTED,
                ),
                ft.Row(
                    spacing=2,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=field_controls,
                ),
            ],
        ),
    )


def _banner_status(pesan: str, is_error: bool = False) -> ft.Container:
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


def _tabel_perbandingan(hasil_list: list[dict]) -> ft.Container:
    header_tabel = ft.Row(
        vertical_alignment=ft.CrossAxisAlignment.END,
        controls=[
            ft.Text(
                "Strategi",
                expand=25,
                size=10.5,
                color=TEXT_MUTED,
                weight=ft.FontWeight.W_500,
            ),
            ft.Text(
                "Rata-rata\nTunggu",
                expand=26,
                size=10.5,
                color=TEXT_MUTED,
                weight=ft.FontWeight.W_500,
                text_align=ft.TextAlign.RIGHT,
            ),
            ft.Text(
                "Tunggu\nMaks",
                expand=25,
                size=10.5,
                color=TEXT_MUTED,
                weight=ft.FontWeight.W_500,
                text_align=ft.TextAlign.RIGHT,
            ),
            ft.Text(
                "Terlambat",
                expand=24,
                size=10.5,
                color=TEXT_MUTED,
                weight=ft.FontWeight.W_500,
                text_align=ft.TextAlign.RIGHT,
            ),
        ],
    )

    baris_list = [header_tabel, ft.Container(height=1, bgcolor=DIVIDER_COLOR)]
    for idx, row in enumerate(hasil_list):
        is_best = bool(row.get("is_best", False))
        label_controls = [
            ft.Text(
                row["label"],
                size=13,
                color=ORDER_GREEN,
                weight=ft.FontWeight.BOLD if is_best else ft.FontWeight.W_600,
            )
        ]
        if is_best:
            label_controls.append(
                ft.Container(
                    bgcolor=BEST_BADGE_BG,
                    border_radius=8,
                    padding=ft.Padding.symmetric(horizontal=6, vertical=2),
                    content=ft.Text(
                        "Tercepat",
                        size=8.5,
                        weight=ft.FontWeight.BOLD,
                        color=BEST_BADGE_FG,
                    ),
                )
            )

        baris_list.append(
            ft.Container(
                padding=ft.Padding.symmetric(vertical=9),
                content=ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Column(
                            expand=25,
                            spacing=3,
                            tight=True,
                            horizontal_alignment=ft.CrossAxisAlignment.START,
                            controls=label_controls,
                        ),
                        ft.Text(
                            f"{_fmt_angka_id(row['avg_tunggu'])} mnt",
                            expand=26,
                            size=12.5,
                            color=GOLD_BAR if is_best else TEXT_DARK,
                            weight=ft.FontWeight.BOLD if is_best else ft.FontWeight.W_500,
                            text_align=ft.TextAlign.RIGHT,
                        ),
                        ft.Text(
                            _fmt_maks_id(row["max_tunggu"]),
                            expand=25,
                            size=12.5,
                            color=TEXT_DARK,
                            weight=ft.FontWeight.W_500,
                            text_align=ft.TextAlign.RIGHT,
                        ),
                        ft.Text(
                            str(row["terlambat"]),
                            expand=24,
                            size=12.5,
                            color=TEXT_DARK,
                            weight=ft.FontWeight.BOLD if is_best else ft.FontWeight.W_500,
                            text_align=ft.TextAlign.RIGHT,
                        ),
                    ],
                ),
            )
        )
        if idx < len(hasil_list) - 1:
            baris_list.append(ft.Container(height=1, bgcolor=DIVIDER_COLOR))

    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=16, vertical=15),
        content=ft.Column(
            spacing=8,
            tight=True,
            controls=[
                ft.Text(
                    "Perbandingan Strategi",
                    size=14.5,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_DARK,
                ),
                ft.Container(height=2),
                *baris_list,
            ],
        ),
    )


def _grafik_batang(hasil_list: list[dict]) -> ft.Container:
    max_val = max((float(item["avg_tunggu"]) for item in hasil_list), default=0.0)
    tinggi_maks = 122.0

    kolom_bars = []
    for item in hasil_list:
        val = float(item["avg_tunggu"])
        is_best = bool(item.get("is_best", False))
        if max_val <= 0:
            tinggi = 8.0
        else:
            tinggi = max(14.0, (val / max_val) * tinggi_maks)

        kolom_bars.append(
            ft.Column(
                expand=True,
                spacing=6,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        f"{_fmt_angka_id(val)} mnt",
                        size=9.5,
                        color=GOLD_BAR if is_best else "#4A504D",
                        weight=ft.FontWeight.BOLD if is_best else ft.FontWeight.W_500,
                        text_align=ft.TextAlign.CENTER,
                        max_lines=1,
                    ),
                    ft.Container(
                        width=32,
                        height=tinggi,
                        bgcolor=GOLD_BAR if is_best else ORDER_GREEN,
                        border_radius=ft.BorderRadius.only(
                            top_left=8,
                            top_right=8,
                            bottom_left=4,
                            bottom_right=4,
                        ),
                    ),
                    ft.Text(
                        item["label"],
                        size=10,
                        color=ORDER_GREEN if is_best else TEXT_MUTED,
                        weight=ft.FontWeight.BOLD if is_best else ft.FontWeight.W_500,
                        text_align=ft.TextAlign.CENTER,
                        max_lines=1,
                    ),
                ],
            )
        )

    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=16, vertical=15),
        content=ft.Column(
            spacing=14,
            tight=True,
            controls=[
                ft.Text(
                    "Rata-rata Waktu Tunggu",
                    size=14.5,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_DARK,
                ),
                ft.Row(
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.END,
                    controls=kolom_bars,
                ),
            ],
        ),
    )


def build_hasil_penjual_view(state: dict, callbacks: dict, bottom_nav_area: ft.Container) -> list:
    skenario_aktif = state.get("sim_skenario", "kasus_a")
    inputs = state.get("sim_inputs", {})
    sim_hasil = state.get("sim_hasil") or {}
    hasil_list = sim_hasil.get("hasil", [])
    sim_info = state.get("sim_info")
    sim_error = state.get("sim_error", False)
    sim_export_info = state.get("sim_export_info")
    sim_export_error = state.get("sim_export_error", False)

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

    judul_section = ft.Column(
        spacing=2,
        tight=True,
        controls=[
            ft.Text(
                "Hasil Simulasi",
                font_family=FONT_HEADER,
                size=21,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Text(
                "Perbandingan strategi antrean",
                size=12,
                color=TEXT_MUTED,
            ),
        ],
    )

    chips = []
    for sk in SKENARIO_SIMULASI:
        aktif = sk["id"] == skenario_aktif
        chips.append(
            ft.Container(
                bgcolor=ORDER_GREEN if aktif else CARD_BG,
                border=None if aktif else ft.Border.all(1, BORDER_LIGHT),
                border_radius=20,
                shadow=None if aktif else soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=15, vertical=8),
                on_click=lambda e, sid=sk["id"]: callbacks["pilih_skenario_simulasi"](sid),
                content=ft.Text(
                    sk["label"],
                    size=11.5,
                    weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
                    color=CARD_BG if aktif else "#3C423E",
                ),
            )
        )

    baris_chip = ft.Row(
        spacing=8,
        scroll=ft.ScrollMode.HIDDEN,
        controls=chips,
    )

    kartu_parameter = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=16, vertical=15),
        content=ft.Column(
            spacing=11,
            tight=True,
            controls=[
                ft.Text(
                    "Parameter Skenario",
                    size=14.5,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_DARK,
                ),
                ft.Row(
                    spacing=10,
                    controls=[
                        _kotak_parameter(
                            "Jumlah Pesanan",
                            "jumlah_pesanan",
                            inputs.get("jumlah_pesanan", "120"),
                            callbacks["ubah_input_simulasi"],
                        ),
                        _kotak_parameter(
                            "Persen Ojol",
                            "persen_ojol",
                            inputs.get("persen_ojol", "35"),
                            callbacks["ubah_input_simulasi"],
                            suffix="%",
                        ),
                    ],
                ),
                ft.Row(
                    spacing=10,
                    controls=[
                        _kotak_parameter(
                            "Batas Toleransi",
                            "batas_toleransi",
                            inputs.get("batas_toleransi", "25"),
                            callbacks["ubah_input_simulasi"],
                            suffix="mnt",
                        ),
                        _kotak_parameter(
                            "Seed",
                            "seed",
                            inputs.get("seed", "42"),
                            callbacks["ubah_input_simulasi"],
                        ),
                    ],
                ),
            ],
        ),
    )

    tombol_jalankan = ft.Container(
        bgcolor=ORDER_GREEN,
        border_radius=26,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(vertical=14),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["jalankan_simulasi"],
        content=ft.Text(
            "Jalankan Simulasi",
            size=13.5,
            weight=ft.FontWeight.W_600,
            color=CARD_BG,
        ),
    )

    tombol_ekspor = ft.Container(
        bgcolor=CARD_BG,
        border=ft.Border.all(1.2, ORDER_GREEN),
        border_radius=26,
        padding=ft.Padding.symmetric(vertical=12),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["ekspor_simulasi_csv"],
        content=ft.Text(
            "Ekspor CSV",
            size=13,
            weight=ft.FontWeight.W_600,
            color=ORDER_GREEN,
        ),
    )

    catatan_footer = ft.Text(
        sim_hasil.get("catatan", "Hasil simulasi berdasarkan asumsi, bukan data lapangan."),
        size=10.5,
        color=TEXT_MUTED,
        text_align=ft.TextAlign.CENTER,
    )

    konten = [header, judul_section, baris_chip, kartu_parameter, tombol_jalankan]
    if sim_info and sim_error:
        konten.append(_banner_status(sim_info, is_error=True))
    if hasil_list:
        konten.append(_tabel_perbandingan(hasil_list))
        konten.append(_grafik_batang(hasil_list))
    konten.append(tombol_ekspor)
    if sim_export_info and sim_export_error:
        konten.append(_banner_status(sim_export_info, is_error=True))
    konten.append(catatan_footer)

    bottom_nav_area.padding = ft.Padding.all(0)
    bottom_nav_area.bgcolor = CARD_BG
    bottom_nav_area.content = build_penjual_bottom_nav("hasil", callbacks["ganti_tab_penjual"])

    return konten