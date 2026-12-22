import os
import flet as ft

from gui.theme import (
    ALAMAT_LIST,
    ASSETS_DIR,
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    GOLD_ACCENT,
    METODE_BAYAR_LIST,
    ORDER_GREEN,
    PROMO_PERSEN,
    TEXT_DARK,
    TEXT_MUTED,
    format_rp,
    soft_shadow,
)

MINT_BG = "#DDF0E4"
GOLD_PILL_BG = "#FCE9B7"
GOLD_DARK = "#8C6518"
LOGOUT_RED = "#C62828"


def _avatar_profile():
    foto = None
    for nama in ("image/avatar.jpg", "image/avatar.png"):
        if os.path.exists(os.path.join(ASSETS_DIR, nama)):
            foto = ft.Image(src=nama, width=68, height=68, fit=ft.BoxFit.COVER)
            break

    lingkaran_foto = ft.Container(
        width=68,
        height=68,
        border_radius=34,
        bgcolor="#2B4C3B",
        border=ft.Border.all(2.5, "#D4AF5A"),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        alignment=ft.Alignment.CENTER,
        content=foto or ft.Icon(ft.Icons.PERSON, size=36, color="#F3E5C0"),
    )

    badge_verified = ft.Container(
        right=0,
        bottom=0,
        width=22,
        height=22,
        border_radius=11,
        bgcolor="#6E551C",
        border=ft.Border.all(1.5, "#E8C97A"),
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(ft.Icons.VERIFIED_OUTLINED, size=13, color="#FFF6DC"),
    )

    return ft.Stack(
        width=72,
        height=72,
        controls=[lingkaran_foto, badge_verified],
    )


def _stat_card(angka: str, label: str, on_click=None):
    return ft.Container(
        expand=True,
        bgcolor=CARD_BG,
        border_radius=18,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(vertical=14, horizontal=8),
        on_click=on_click,
        content=ft.Column(
            spacing=3,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    angka,
                    font_family=FONT_HEADER,
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Text(label, size=12, color=TEXT_MUTED),
            ],
        ),
    )


def _menu_row(
    icon_name,
    title: str,
    trailing=None,
    on_click=None,
    show_chevron: bool = True,
):
    kanan = []
    if trailing is not None:
        kanan.append(trailing)
    if show_chevron:
        kanan.append(ft.Icon(ft.Icons.CHEVRON_RIGHT, size=18, color="#B0ABA2"))

    return ft.Container(
        padding=ft.Padding.symmetric(horizontal=14, vertical=11),
        on_click=on_click,
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=36,
                    height=36,
                    border_radius=18,
                    bgcolor=MINT_BG,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(icon_name, size=18, color=ORDER_GREEN),
                ),
                ft.Text(
                    title,
                    size=14,
                    weight=ft.FontWeight.W_500,
                    color=TEXT_DARK,
                    expand=True,
                ),
                *kanan,
            ],
        ),
    )


def _pill_switch(aktif: bool, on_toggle):
    return ft.Container(
        width=46,
        height=26,
        border_radius=13,
        bgcolor=ORDER_GREEN if aktif else "#D5D0C6",
        padding=ft.Padding.all(3),
        alignment=ft.Alignment.CENTER_RIGHT if aktif else ft.Alignment.CENTER_LEFT,
        on_click=on_toggle,
        content=ft.Container(
            width=20,
            height=20,
            border_radius=10,
            bgcolor=CARD_BG,
        ),
    )


def build_profile_view(
    state: dict,
    info_area: ft.Container,
    nama_field: ft.TextField,
    callbacks: dict,
) -> list:
    alamat_aktif = next(
        (a for a in ALAMAT_LIST if a["id"] == state["alamat_id"]),
        ALAMAT_LIST[0],
    )
    metode_aktif = next(
        (m for m in METODE_BAYAR_LIST if m["id"] == state["metode_bayar"]),
        None,
    )
    is_vip = state["is_vip"]
    section_buka = state["profile_section"]

    jml_pesanan = 12 + state["order_count"]
    jml_favorit = 8 + len(state["favorit"])
    jml_voucher = 3

    top_bar = ft.Row(
        controls=[
            ft.Container(
                width=40,
                height=40,
                border_radius=20,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_profile"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
        ],
    )

    hero_card = ft.Container(
        bgcolor=ORDER_GREEN,
        border_radius=20,
        shadow=soft_shadow(),
        padding=18,
        content=ft.Row(
            spacing=14,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                _avatar_profile(),
                ft.Column(
                    expand=True,
                    spacing=6,
                    tight=True,
                    controls=[
                        ft.Text(
                            state["profile_nama"],
                            font_family=FONT_HEADER,
                            size=18,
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
                                    size=13,
                                    color="#D4AF5A",
                                ),
                                ft.Text(
                                    alamat_aktif["alamat"],
                                    size=11,
                                    color="#D5DDD8",
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                    expand=True,
                                ),
                            ],
                        ),
                        ft.Row(
                            controls=[
                                ft.Container(
                                    bgcolor="#264736",
                                    border=ft.Border.all(1, "#B89342"),
                                    border_radius=16,
                                    padding=ft.Padding.symmetric(horizontal=12, vertical=5),
                                    on_click=callbacks["toggle_edit_profile"],
                                    content=ft.Row(
                                        tight=True,
                                        spacing=5,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Icon(
                                                ft.Icons.EDIT_OUTLINED,
                                                size=13,
                                                color="#E8C97A",
                                            ),
                                            ft.Text(
                                                "Tutup" if state["edit_profile"] else "Ubah Profile",
                                                size=11,
                                                weight=ft.FontWeight.W_600,
                                                color="#F3DF9E",
                                            ),
                                        ],
                                    ),
                                )
                            ]
                        ),
                    ],
                ),
            ],
        ),
    )

    controls = [top_bar, hero_card, info_area]

    if state["edit_profile"]:
        controls.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=18,
                shadow=soft_shadow(),
                padding=14,
                content=ft.Column(
                    spacing=10,
                    controls=[
                        ft.Text(
                            "Ubah Nama Tampilan",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Container(
                            bgcolor="#F7F4EE",
                            border_radius=12,
                            padding=ft.Padding.symmetric(horizontal=12, vertical=2),
                            border=ft.Border.all(1, BORDER_LIGHT),
                            content=nama_field,
                        ),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.END,
                            spacing=8,
                            controls=[
                                ft.Container(
                                    padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                                    border_radius=16,
                                    bgcolor="#EFECE6",
                                    on_click=callbacks["toggle_edit_profile"],
                                    content=ft.Text("Batal", size=12, color=TEXT_DARK),
                                ),
                                ft.Container(
                                    padding=ft.Padding.symmetric(horizontal=16, vertical=8),
                                    border_radius=16,
                                    bgcolor=ORDER_GREEN,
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

    vip_card = ft.Container(
        bgcolor="#FBE9C3",
        border_radius=18,
        padding=ft.Padding.symmetric(horizontal=14, vertical=12),
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=42,
                    height=42,
                    border_radius=21,
                    bgcolor="#F7D388",
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(
                        ft.Icons.WORKSPACE_PREMIUM_OUTLINED,
                        size=22,
                        color=GOLD_DARK,
                    ),
                ),
                ft.Column(
                    expand=True,
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Member VIP Aktif" if is_vip else "Upgrade ke VIP",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            "Gratis ongkir & promo spesial sudah aktif"
                            if is_vip
                            else "Dapat gratis ongkir & promo spesial",
                            size=11,
                            color="#6E624A",
                            max_lines=1,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                    ],
                ),
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=18, vertical=9),
                    border_radius=20,
                    bgcolor="#6E551C" if is_vip else ORDER_GREEN,
                    on_click=callbacks["toggle_vip"],
                    content=ft.Text(
                        "Aktif" if is_vip else "Upgrade",
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=CARD_BG,
                    ),
                ),
            ],
        ),
    )
    controls.append(vip_card)

    stats_row = ft.Row(
        spacing=12,
        controls=[
            _stat_card(
                str(jml_pesanan),
                "Pesanan",
                on_click=lambda e: callbacks["toggle_profile_section"]("riwayat"),
            ),
            _stat_card(
                str(jml_favorit),
                "Favorit",
                on_click=callbacks["info_favorit"],
            ),
            _stat_card(
                str(jml_voucher),
                "Voucher",
                on_click=lambda e: callbacks["toggle_profile_section"]("voucher"),
            ),
        ],
    )
    controls.append(stats_row)

    # --- SECTION: AKUN ---
    controls.append(
        ft.Container(
            padding=ft.Padding.only(left=2, top=4),
            content=ft.Text(
                "AKUN",
                size=11,
                weight=ft.FontWeight.BOLD,
                color=TEXT_MUTED,
            ),
        )
    )

    akun_items = [
        _menu_row(
            ft.Icons.LOCATION_ON_OUTLINED,
            "Alamat Saya",
            on_click=lambda e: callbacks["toggle_profile_section"]("alamat"),
        ),
    ]
    if section_buka == "alamat":
        akun_items.append(
            ft.Container(
                padding=ft.Padding.only(left=14, right=14, bottom=12),
                content=ft.Row(
                    scroll=ft.ScrollMode.AUTO,
                    spacing=8,
                    controls=[
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                            border_radius=16,
                            bgcolor=ORDER_GREEN if state["alamat_id"] == a["id"] else "#F5F2EC",
                            border=ft.Border.all(
                                1,
                                GOLD_ACCENT if state["alamat_id"] == a["id"] else BORDER_LIGHT,
                            ),
                            on_click=lambda e, aid=a["id"]: callbacks["pilih_alamat"](aid),
                            content=ft.Text(
                                f"{a['label']} • {a['alamat'].split(',')[0]}",
                                size=11,
                                color=GOLD_ACCENT if state["alamat_id"] == a["id"] else TEXT_DARK,
                                weight=ft.FontWeight.W_600,
                            ),
                        )
                        for a in ALAMAT_LIST
                    ],
                ),
            )
        )

    akun_items.append(
        _menu_row(
            ft.Icons.CREDIT_CARD_OUTLINED,
            "Metode Pembayaran",
            trailing=(
                ft.Text(metode_aktif["nama"], size=11, color=TEXT_MUTED)
                if metode_aktif
                else None
            ),
            on_click=lambda e: callbacks["toggle_profile_section"]("metode"),
        )
    )
    if section_buka == "metode":
        akun_items.append(
            ft.Container(
                padding=ft.Padding.only(left=14, right=14, bottom=12),
                content=ft.Row(
                    scroll=ft.ScrollMode.AUTO,
                    spacing=8,
                    controls=[
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                            border_radius=16,
                            bgcolor=ORDER_GREEN if state["metode_bayar"] == m["id"] else "#F5F2EC",
                            border=ft.Border.all(
                                1,
                                GOLD_ACCENT if state["metode_bayar"] == m["id"] else BORDER_LIGHT,
                            ),
                            on_click=lambda e, mid=m["id"]: callbacks["pilih_metode_bayar"](mid),
                            content=ft.Text(
                                m["nama"],
                                size=11,
                                color=GOLD_ACCENT if state["metode_bayar"] == m["id"] else TEXT_DARK,
                                weight=ft.FontWeight.W_600,
                            ),
                        )
                        for m in METODE_BAYAR_LIST
                    ],
                ),
            )
        )

    akun_items.append(
        _menu_row(
            ft.Icons.CONFIRMATION_NUMBER_OUTLINED,
            "Voucher Saya",
            trailing=ft.Container(
                bgcolor=GOLD_PILL_BG,
                border_radius=12,
                padding=ft.Padding.symmetric(horizontal=10, vertical=3),
                content=ft.Text(
                    "3 Aktif",
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color="#3A2E0F",
                ),
            ),
            on_click=lambda e: callbacks["toggle_profile_section"]("voucher"),
        )
    )
    if section_buka == "voucher":
        akun_items.append(
            ft.Container(
                padding=ft.Padding.only(left=14, right=14, bottom=12),
                content=ft.Container(
                    bgcolor="#FBF6EA",
                    border_radius=12,
                    padding=10,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Column(
                                spacing=2,
                                tight=True,
                                expand=True,
                                controls=[
                                    ft.Text(
                                        f"K5HEMAT{PROMO_PERSEN} • Diskon {PROMO_PERSEN}%",
                                        size=12,
                                        weight=ft.FontWeight.BOLD,
                                        color=ORDER_GREEN,
                                    ),
                                    ft.Text(
                                        "Berlaku untuk semua menu di keranjang",
                                        size=10,
                                        color=TEXT_MUTED,
                                    ),
                                ],
                            ),
                            ft.Container(
                                padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                                border_radius=14,
                                bgcolor=ORDER_GREEN,
                                on_click=callbacks["toggle_promo"],
                                content=ft.Text(
                                    "Dipakai" if state["promo"] else "Pakai",
                                    size=11,
                                    weight=ft.FontWeight.BOLD,
                                    color=CARD_BG,
                                ),
                            ),
                        ],
                    ),
                ),
            )
        )

    akun_items.append(
        _menu_row(
            ft.Icons.RECEIPT_LONG_OUTLINED,
            "Riwayat Pesanan",
            on_click=lambda e: callbacks["toggle_profile_section"]("riwayat"),
        )
    )
    if section_buka == "riwayat":
        daftar_riwayat = []
        if state.get("last_order"):
            lo = state["last_order"]
            daftar_riwayat.append((lo["kode"], lo["metode_nama"], format_rp(lo["total"]), "Diproses"))
        daftar_riwayat.extend([
            ("K5F-240812", "QRIS", "Rp 54.000", "Selesai"),
            ("K5F-240799", "E-Wallet", "Rp 38.000", "Selesai"),
        ])
        akun_items.append(
            ft.Container(
                padding=ft.Padding.only(left=14, right=14, bottom=12),
                content=ft.Column(
                    spacing=6,
                    controls=[
                        ft.Container(
                            bgcolor="#F7F4EE",
                            border_radius=10,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=8),
                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        f"{kode} • {met}",
                                        size=11,
                                        weight=ft.FontWeight.W_600,
                                        color=TEXT_DARK,
                                    ),
                                    ft.Text(
                                        f"{tot} ({st})",
                                        size=11,
                                        weight=ft.FontWeight.BOLD,
                                        color=ORDER_GREEN,
                                    ),
                                ],
                            ),
                        )
                        for kode, met, tot, st in daftar_riwayat
                    ],
                ),
            )
        )

    controls.append(
        ft.Container(
            bgcolor=CARD_BG,
            border_radius=20,
            shadow=soft_shadow(),
            padding=ft.Padding.symmetric(vertical=4),
            content=ft.Column(spacing=0, controls=akun_items),
        )
    )

    # --- SECTION: PREFERENSI ---
    controls.append(
        ft.Container(
            padding=ft.Padding.only(left=2, top=4),
            content=ft.Text(
                "PREFERENSI",
                size=11,
                weight=ft.FontWeight.BOLD,
                color=TEXT_MUTED,
            ),
        )
    )
    controls.append(
        ft.Container(
            bgcolor=CARD_BG,
            border_radius=20,
            shadow=soft_shadow(),
            padding=ft.Padding.symmetric(vertical=4),
            content=ft.Column(
                spacing=0,
                controls=[
                    _menu_row(
                        ft.Icons.NOTIFICATIONS_OUTLINED,
                        "Notifikasi",
                        trailing=_pill_switch(
                            state["notif_aktif"],
                            callbacks["toggle_notif_setting"],
                        ),
                        on_click=callbacks["toggle_notif_setting"],
                        show_chevron=False,
                    ),
                    _menu_row(
                        ft.Icons.LANGUAGE,
                        "Bahasa",
                        trailing=ft.Text(
                            state["bahasa"],
                            size=12,
                            color=TEXT_MUTED,
                        ),
                        on_click=callbacks["toggle_bahasa"],
                    ),
                ],
            ),
        )
    )

    # --- SECTION: BANTUAN ---
    controls.append(
        ft.Container(
            padding=ft.Padding.only(left=2, top=4),
            content=ft.Text(
                "BANTUAN",
                size=11,
                weight=ft.FontWeight.BOLD,
                color=TEXT_MUTED,
            ),
        )
    )
    controls.append(
        ft.Container(
            bgcolor=CARD_BG,
            border_radius=20,
            shadow=soft_shadow(),
            padding=ft.Padding.symmetric(vertical=4),
            content=ft.Column(
                spacing=0,
                controls=[
                    _menu_row(
                        ft.Icons.HELP_OUTLINE,
                        "Pusat Bantuan",
                        on_click=lambda e: callbacks["info_bantuan"]("Pusat Bantuan"),
                    ),
                    _menu_row(
                        ft.Icons.DESCRIPTION_OUTLINED,
                        "Syarat & Ketentuan",
                        on_click=lambda e: callbacks["info_bantuan"]("Syarat & Ketentuan"),
                    ),
                    _menu_row(
                        ft.Icons.INFO_OUTLINE,
                        "Tentang K5FooD",
                        on_click=lambda e: callbacks["info_bantuan"]("Tentang K5FooD"),
                    ),
                ],
            ),
        )
    )

    # --- TOMBOL KELUAR ---
    controls.append(
        ft.Container(
            height=46,
            alignment=ft.Alignment.CENTER,
            on_click=callbacks["keluar_akun"],
            content=ft.Row(
                tight=True,
                spacing=6,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.LOGOUT, size=18, color=LOGOUT_RED),
                    ft.Text(
                        "Keluar",
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color=LOGOUT_RED,
                    ),
                ],
            ),
        )
    )

    return controls