import os
import flet as ft

from gui.theme import (
    ALAMAT_LIST,
    ASSETS_DIR,
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    METODE_BAYAR_LIST,
    ORDER_GREEN,
    PRIMARY_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)

GOLD_RING = "#C99D2B"
ROW_ICON_BG = "#F2EFE9"
SWITCH_ON = "#163B28"
SWITCH_OFF = "#E3E1DC"
DANGER_RED = "#B8281D"
DANGER_CARD_BG = "#FAF5F5"
DANGER_ICON_BG = "#FBE6E5"


def _avatar_pengaturan():
    foto = None
    for nama in ("image/avatar.jpg", "image/avatar.png"):
        if os.path.exists(os.path.join(ASSETS_DIR, nama)):
            foto = ft.Image(src=nama, width=68, height=68, fit=ft.BoxFit.COVER)
            break

    return ft.Stack(
        width=74,
        height=74,
        controls=[
            ft.Container(
                width=68,
                height=68,
                border_radius=34,
                bgcolor="#2B4C3B",
                border=ft.Border.all(2, GOLD_RING),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                alignment=ft.Alignment.CENTER,
                content=foto or ft.Icon(ft.Icons.PERSON, size=34, color="#F3E5C0"),
            ),
            ft.Container(
                right=2,
                bottom=2,
                width=22,
                height=22,
                border_radius=11,
                bgcolor=GOLD_RING,
                border=ft.Border.all(2, ORDER_GREEN),
                alignment=ft.Alignment.CENTER,
                content=ft.Icon(ft.Icons.VERIFIED, size=12, color=CARD_BG),
            ),
        ],
    )


def _toggle_pill(aktif: bool, on_click) -> ft.Container:
    return ft.Container(
        width=52,
        height=30,
        border_radius=15,
        bgcolor=SWITCH_ON if aktif else SWITCH_OFF,
        padding=ft.Padding.all(3),
        on_click=on_click,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.END if aktif else ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=24,
                    height=24,
                    border_radius=12,
                    bgcolor=CARD_BG,
                    shadow=soft_shadow(),
                )
            ],
        ),
    )


def _setting_row(
    icon_name,
    judul: str,
    on_click,
    trailing_text: str | None = None,
    show_chevron: bool = True,
    is_last: bool = False,
) -> ft.Column:
    trailing = []
    if trailing_text:
        trailing.append(ft.Text(trailing_text, size=12.5, color=TEXT_MUTED))
    if show_chevron:
        trailing.append(ft.Icon(ft.Icons.CHEVRON_RIGHT, size=19, color="#8D9299"))

    row = ft.Container(
        padding=ft.Padding.symmetric(horizontal=14, vertical=13),
        on_click=on_click,
        content=ft.Row(
            spacing=14,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=42,
                    height=42,
                    border_radius=21,
                    bgcolor=ROW_ICON_BG,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(icon_name, size=20, color=ORDER_GREEN),
                ),
                ft.Text(
                    judul,
                    expand=True,
                    size=14.5,
                    weight=ft.FontWeight.W_500,
                    color=TEXT_DARK,
                ),
                ft.Row(tight=True, spacing=4, controls=trailing),
            ],
        ),
    )

    items = [row]
    if not is_last:
        items.append(
            ft.Container(
                padding=ft.Padding.only(left=70, right=14),
                content=ft.Divider(height=1, color=BORDER_LIGHT),
            )
        )
    return ft.Column(spacing=0, tight=True, controls=items)


def _switch_row(
    icon_name,
    judul: str,
    aktif: bool,
    on_click,
    is_last: bool = False,
) -> ft.Column:
    row = ft.Container(
        padding=ft.Padding.symmetric(horizontal=14, vertical=12),
        on_click=on_click,
        content=ft.Row(
            spacing=14,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=42,
                    height=42,
                    border_radius=21,
                    bgcolor=ROW_ICON_BG,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(icon_name, size=20, color=ORDER_GREEN),
                ),
                ft.Text(
                    judul,
                    expand=True,
                    size=14.5,
                    weight=ft.FontWeight.W_500,
                    color=TEXT_DARK,
                ),
                _toggle_pill(aktif, on_click),
            ],
        ),
    )

    items = [row]
    if not is_last:
        items.append(
            ft.Container(
                padding=ft.Padding.only(left=70, right=14),
                content=ft.Divider(height=1, color=BORDER_LIGHT),
            )
        )
    return ft.Column(spacing=0, tight=True, controls=items)


def _section_label(judul: str) -> ft.Container:
    return ft.Container(
        padding=ft.Padding.only(left=4, top=4),
        content=ft.Text(
            judul.upper(),
            size=11.5,
            weight=ft.FontWeight.BOLD,
            color="#5A625E",
        ),
    )


def _group_card(rows: list) -> ft.Container:
    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(vertical=4),
        content=ft.Column(spacing=0, tight=True, controls=rows),
    )


def build_pengaturan_view(
    state: dict,
    info_area: ft.Container,
    nama_field: ft.TextField,
    callbacks: dict,
) -> list:
    alamat_aktif = next(
        (a for a in ALAMAT_LIST if a["id"] == state["alamat_id"]),
        ALAMAT_LIST[0],
    )
    sec = state.get("pengaturan_section")

    top_bar = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_pengaturan"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
        ],
    )

    hero_card = ft.Container(
        bgcolor=ORDER_GREEN,
        border_radius=22,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=18),
        content=ft.Row(
            spacing=14,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                _avatar_pengaturan(),
                ft.Column(
                    expand=True,
                    spacing=4,
                    tight=True,
                    controls=[
                        ft.Text(
                            state["profile_nama"],
                            font_family=FONT_HEADER,
                            size=19,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                            max_lines=1,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                        ft.Row(
                            spacing=4,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.LOCATION_ON_OUTLINED,
                                    size=14,
                                    color="#DCE4DF",
                                ),
                                ft.Text(
                                    alamat_aktif["alamat"],
                                    expand=True,
                                    size=11.5,
                                    color="#DCE4DF",
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                            ],
                        ),
                        ft.Container(height=2),
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=12, vertical=5),
                            border_radius=12,
                            bgcolor="#234534",
                            border=ft.Border.all(1, GOLD_RING),
                            on_click=lambda e: callbacks["toggle_pengaturan_section"](
                                "edit_profil"
                            ),
                            content=ft.Row(
                                tight=True,
                                spacing=6,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.EDIT_OUTLINED,
                                        size=13,
                                        color="#F3D37A",
                                    ),
                                    ft.Text(
                                        "Ubah Profile",
                                        size=11.5,
                                        weight=ft.FontWeight.W_600,
                                        color="#F3D37A",
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    extra_panels = []
    if sec == "edit_profil":
        extra_panels.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=16,
                shadow=soft_shadow(),
                padding=ft.Padding.all(14),
                content=ft.Column(
                    spacing=10,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Ubah Nama Tampilan",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                        ),
                        ft.Container(
                            bgcolor="#F7F5F0",
                            border_radius=12,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=2),
                            content=nama_field,
                        ),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.END,
                            spacing=8,
                            controls=[
                                ft.Container(
                                    padding=ft.Padding.symmetric(horizontal=12, vertical=7),
                                    border_radius=10,
                                    bgcolor="#EFECE6",
                                    on_click=lambda e: callbacks["toggle_pengaturan_section"](
                                        "edit_profil"
                                    ),
                                    content=ft.Text("Batal", size=12, color=TEXT_DARK),
                                ),
                                ft.Container(
                                    padding=ft.Padding.symmetric(horizontal=14, vertical=7),
                                    border_radius=10,
                                    bgcolor=PRIMARY_GREEN,
                                    on_click=callbacks["simpan_profile"],
                                    content=ft.Text(
                                        "Simpan",
                                        size=12,
                                        weight=ft.FontWeight.BOLD,
                                        color=CARD_BG,
                                    ),
                                ),
                            ],
                        ),
                    ],
                ),
            )
        )
    elif sec == "alamat":
        extra_panels.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=16,
                shadow=soft_shadow(),
                padding=ft.Padding.all(12),
                content=ft.Column(
                    spacing=8,
                    tight=True,
                    controls=[
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=12, vertical=9),
                            border_radius=12,
                            bgcolor="#EAF2EE" if a["id"] == state["alamat_id"] else "#F7F5F0",
                            on_click=lambda e, aid=a["id"]: callbacks["pilih_alamat"](aid),
                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Column(
                                        expand=True,
                                        spacing=1,
                                        tight=True,
                                        controls=[
                                            ft.Text(
                                                a["label"],
                                                size=12.5,
                                                weight=ft.FontWeight.BOLD,
                                                color=TEXT_DARK,
                                            ),
                                            ft.Text(
                                                a["alamat"],
                                                size=11,
                                                color=TEXT_MUTED,
                                            ),
                                        ],
                                    ),
                                    ft.Icon(
                                        ft.Icons.CHECK_CIRCLE
                                        if a["id"] == state["alamat_id"]
                                        else ft.Icons.RADIO_BUTTON_UNCHECKED,
                                        size=18,
                                        color=PRIMARY_GREEN
                                        if a["id"] == state["alamat_id"]
                                        else TEXT_MUTED,
                                    ),
                                ],
                            ),
                        )
                        for a in ALAMAT_LIST
                    ],
                ),
            )
        )
    elif sec == "pembayaran":
        extra_panels.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=16,
                shadow=soft_shadow(),
                padding=ft.Padding.all(12),
                content=ft.Column(
                    spacing=6,
                    tight=True,
                    controls=[
                        ft.Text(
                            f"• {m['nama']} — {m['desc']}",
                            size=12,
                            color=TEXT_DARK,
                        )
                        for m in METODE_BAYAR_LIST
                    ],
                ),
            )
        )

    akun_card = _group_card(
        [
            _setting_row(
                ft.Icons.PERSON_OUTLINE,
                "Ubah Profil",
                lambda e: callbacks["toggle_pengaturan_section"]("edit_profil"),
            ),
            _setting_row(
                ft.Icons.LOCK_OUTLINE,
                "Ganti Kata Sandi",
                lambda e: callbacks["info_bantuan"]("Ganti Kata Sandi"),
            ),
            _setting_row(
             ft.Icons.LOCATION_ON_OUTLINED,
             "Alamat Tersimpan",
             callbacks["buka_alamat"],
             trailing_text=f"{len(state.get('alamat_list', ALAMAT_LIST))} Lokasi",
            ),
            _setting_row(
                ft.Icons.CREDIT_CARD,
                "Metode Pembayaran",
                lambda e: callbacks["toggle_pengaturan_section"]("pembayaran"),
                is_last=True,
            ),
        ]
    )

    notif_card = _group_card(
        [
            _switch_row(
                ft.Icons.NOTIFICATIONS_OUTLINED,
                "Status Pesanan",
                state.get("notif_pesanan", True),
                lambda e: callbacks["toggle_pengaturan_switch"]("notif_pesanan"),
            ),
            _switch_row(
                ft.Icons.LOCAL_OFFER_OUTLINED,
                "Promo dan Penawaran",
                state.get("notif_promo", True),
                lambda e: callbacks["toggle_pengaturan_switch"]("notif_promo"),
            ),
            _switch_row(
                ft.Icons.MAIL_OUTLINE,
                "Email Pemberitahuan",
                state.get("notif_email", False),
                lambda e: callbacks["toggle_pengaturan_switch"]("notif_email"),
                is_last=True,
            ),
        ]
    )

    tampilan_card = _group_card(
        [
            _setting_row(
                ft.Icons.LANGUAGE,
                "Bahasa",
                callbacks["toggle_bahasa"],
                trailing_text=state.get("bahasa", "Indonesia"),
            ),
            _setting_row(
                ft.Icons.FORMAT_SIZE,
                "Ukuran Teks",
                callbacks["toggle_ukuran_teks"],
                trailing_text=state.get("ukuran_teks", "Sedang"),
                is_last=True,
            ),
        ]
    )

    privasi_card = _group_card(
        [
            _switch_row(
                ft.Icons.NEAR_ME_OUTLINED,
                "Izin Lokasi",
                state.get("izin_lokasi", True),
                lambda e: callbacks["toggle_pengaturan_switch"]("izin_lokasi"),
            ),
            _setting_row(
                ft.Icons.SHIELD_OUTLINED,
                "Kebijakan Privasi",
                lambda e: callbacks["info_bantuan"]("Kebijakan Privasi"),
            ),
            _setting_row(
                ft.Icons.DESCRIPTION_OUTLINED,
                "Syarat dan Ketentuan",
                lambda e: callbacks["info_bantuan"]("Syarat & Ketentuan"),
                is_last=True,
            ),
        ]
    )

    lainnya_card = _group_card(
        [
            _setting_row(
                ft.Icons.CHAT_OUTLINED,
                "Hubungi Kami",
                lambda e: callbacks["info_bantuan"]("Hubungi Kami"),
            ),
            _setting_row(
                ft.Icons.STAR_BORDER,
                "Beri Nilai Aplikasi",
                lambda e: callbacks["info_bantuan"]("Beri Nilai Aplikasi"),
            ),
            _setting_row(
                ft.Icons.INFO_OUTLINE,
                "Tentang K5FooD",
                lambda e: callbacks["info_bantuan"]("Tentang K5FooD"),
                trailing_text="v1.0.0",
                show_chevron=False,
                is_last=True,
            ),
        ]
    )

    hapus_card = ft.Container(
        bgcolor=DANGER_CARD_BG,
        border_radius=20,
        border=ft.Border.all(1, "#F0E0DF"),
        padding=ft.Padding.symmetric(horizontal=14, vertical=15),
        on_click=lambda e: callbacks["toggle_pengaturan_section"]("hapus_akun"),
        content=ft.Column(
            spacing=6,
            tight=True,
            controls=[
                ft.Row(
                    spacing=14,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=42,
                            height=42,
                            border_radius=21,
                            bgcolor=DANGER_ICON_BG,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                ft.Icons.DELETE_OUTLINE,
                                size=20,
                                color=DANGER_RED,
                            ),
                        ),
                        ft.Text(
                            "Hapus Akun",
                            expand=True,
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color=DANGER_RED,
                        ),
                        ft.Icon(
                            ft.Icons.CHEVRON_RIGHT,
                            size=19,
                            color=DANGER_RED,
                        ),
                    ],
                ),
                ft.Row(
                    spacing=14,
                    controls=[
                        ft.Container(width=42),
                        ft.Text(
                            "Semua data dan riwayat pesananmu akan dihapus permanen.",
                            expand=True,
                            size=11.5,
                            color="#5A5554",
                        ),
                    ],
                ),
            ],
        ),
    )

    hapus_panel = []
    if sec == "hapus_akun":
        hapus_panel.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=16,
                border=ft.Border.all(1, "#EBCAC8"),
                padding=ft.Padding.all(14),
                content=ft.Column(
                    spacing=10,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Yakin hapus semua data lokal & riwayat pesanan di sesi ini?",
                            size=12.5,
                            weight=ft.FontWeight.W_600,
                            color=TEXT_DARK,
                        ),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.END,
                            spacing=8,
                            controls=[
                                ft.Container(
                                    padding=ft.Padding.symmetric(horizontal=12, vertical=7),
                                    border_radius=10,
                                    bgcolor="#EFECE6",
                                    on_click=lambda e: callbacks["toggle_pengaturan_section"](
                                        "hapus_akun"
                                    ),
                                    content=ft.Text("Batal", size=12, color=TEXT_DARK),
                                ),
                                ft.Container(
                                    padding=ft.Padding.symmetric(horizontal=14, vertical=7),
                                    border_radius=10,
                                    bgcolor=DANGER_RED,
                                    on_click=callbacks["hapus_akun_konfirmasi"],
                                    content=ft.Text(
                                        "Hapus Permanen",
                                        size=12,
                                        weight=ft.FontWeight.BOLD,
                                        color=CARD_BG,
                                    ),
                                ),
                            ],
                        ),
                    ],
                ),
            )
        )

    footer = ft.Container(
        padding=ft.Padding.only(top=14, bottom=16),
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            spacing=4,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    tight=True,
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.RESTAURANT, size=15, color=GOLD_RING),
                        ft.Text(
                            "K5FooD Indonesia",
                            font_family=FONT_HEADER,
                            size=13.5,
                            weight=ft.FontWeight.W_600,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
                ft.Text(
                    "Sajian Istimewa untuk Pengalaman Kuliner Terbaik",
                    size=11,
                    color=TEXT_MUTED,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        ),
    )

    return [
        top_bar,
        hero_card,
        *extra_panels,
        info_area,
        _section_label("Akun"),
        akun_card,
        _section_label("Notifikasi"),
        notif_card,
        _section_label("Tampilan dan Bahasa"),
        tampilan_card,
        _section_label("Privasi dan Keamanan"),
        privasi_card,
        _section_label("Lainnya"),
        lainnya_card,
        ft.Container(height=6),
        hapus_card,
        *hapus_panel,
        footer,
    ]