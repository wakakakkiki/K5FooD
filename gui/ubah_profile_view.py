import os
import flet as ft

from gui.theme import (
    ALAMAT_LIST,
    ASSETS_DIR,
    CARD_BG,
    ORDER_GREEN,
    PRIMARY_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)

GOLD_RING = "#B6933A"
GOLD_DOT = "#E9DD79"
GOLD_STAR_BG = "#F8E39E"
GOLD_DARK = "#8B6718"
VIP_CARD_BG = "#F3F1EB"
INFO_CARD_BG = "#ECEAE4"
BADGE_MUTED_BG = "#EFECE6"
BADGE_MUTED_TEXT = "#6E6C66"


def _resolve_avatar_src(state: dict) -> str | None:
    for key in ("temp_avatar_path", "profile_avatar_path"):
        path = state.get(key)
        if path and os.path.exists(path):
            return path
    for nama in ("image/avatar.jpg", "image/avatar.png"):
        if os.path.exists(os.path.join(ASSETS_DIR, nama)):
            return nama
    return None


def _sub_alamat(alamat_str: str) -> str:
    if "Asia Afrika" in alamat_str:
        return "Kec. Sumur Bandung, Kota Bandung, Jawa Barat"
    return "Kota Bandung, Jawa Barat"


def _avatar_picker_section(state: dict, callbacks: dict) -> ft.Column:
    src = _resolve_avatar_src(state)
    foto = (
        ft.Image(src=src, width=102, height=102, fit=ft.BoxFit.COVER)
        if src
        else ft.Icon(ft.Icons.PERSON, size=48, color="#F3E5C0")
    )

    lingkaran_foto = ft.Stack(
        width=116,
        height=116,
        controls=[
            ft.Container(
                width=112,
                height=112,
                border_radius=56,
                border=ft.Border.all(3, GOLD_RING),
                padding=ft.Padding.all(3),
                bgcolor=CARD_BG,
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["pilih_foto_profile"],
                content=ft.Container(
                    width=102,
                    height=102,
                    border_radius=51,
                    bgcolor="#2B4C3B",
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    alignment=ft.Alignment.CENTER,
                    content=foto,
                ),
            ),
            ft.Container(
                right=2,
                bottom=4,
                width=32,
                height=32,
                border_radius=16,
                bgcolor=ORDER_GREEN,
                border=ft.Border.all(2.5, CARD_BG),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["pilih_foto_profile"],
                content=ft.Icon(
                    ft.Icons.CAMERA_ALT_OUTLINED,
                    size=16,
                    color=CARD_BG,
                ),
            ),
        ],
    )

    return ft.Column(
        spacing=4,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            lingkaran_foto,
            ft.Container(height=4),
            ft.Container(
                on_click=callbacks["pilih_foto_profile"],
                content=ft.Text(
                    "Ganti foto",
                    size=13.5,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
            ),
            ft.Text(
                "Format JPG atau PNG, maks. 5MB",
                size=11.5,
                color=TEXT_MUTED,
            ),
        ],
    )


def _label_bar(judul: str, right_control=None) -> ft.Row:
    controls = [
        ft.Text(
            judul.upper(),
            size=11,
            weight=ft.FontWeight.BOLD,
            color="#737672",
        )
    ]
    if right_control is not None:
        controls.append(right_control)
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=controls,
    )


def _input_card(
    label: str,
    leading_icon,
    field: ft.TextField,
    trailing=None,
    active_accent: bool = False,
) -> ft.Column:
    row_controls = []
    if active_accent:
        row_controls.append(
            ft.Container(width=4, height=54, bgcolor=ORDER_GREEN)
        )
    row_controls.append(
        ft.Container(
            padding=ft.Padding.only(left=12 if active_accent else 16, right=8),
            content=ft.Icon(leading_icon, size=20, color=ORDER_GREEN if active_accent else TEXT_DARK),
        )
    )
    row_controls.append(ft.Container(expand=True, content=field))
    if trailing is not None:
        row_controls.append(
            ft.Container(padding=ft.Padding.only(left=8, right=14), content=trailing)
        )

    return ft.Column(
        spacing=6,
        tight=True,
        controls=[
            _label_bar(label),
            ft.Container(
                height=54,
                bgcolor=CARD_BG,
                border_radius=16,
                shadow=soft_shadow(),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.Row(
                    spacing=0,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=row_controls,
                ),
            ),
        ],
    )


def build_ubah_profile_view(
    state: dict,
    info_area: ft.Container,
    nama_field: ft.TextField,
    email_field: ft.TextField,
    hp_field: ft.TextField,
    nama_check_icon: ft.Icon,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    alamat_aktif = next(
        (a for a in ALAMAT_LIST if a["id"] == state["alamat_id"]),
        ALAMAT_LIST[0],
    )
    is_vip = state.get("is_vip", True)
    poin_fmt = f"{state.get('profile_poin', 1250):,}".replace(",", ".")

    # Sticky bottom bar khusus halaman Ubah Profile
    detail_bottom_area.bgcolor = CARD_BG
    detail_bottom_area.padding = ft.Padding.only(left=22, right=22, top=12, bottom=14)
    detail_bottom_area.content = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Container(
                height=50,
                border_radius=25,
                bgcolor=ORDER_GREEN,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["simpan_ubah_profile"],
                content=ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=6,
                            height=6,
                            border_radius=3,
                            bgcolor=GOLD_DOT,
                        ),
                        ft.Text(
                            "Simpan Perubahan",
                            size=14.5,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                    ],
                ),
            ),
            ft.Container(
                alignment=ft.Alignment.CENTER,
                padding=ft.Padding.symmetric(vertical=2),
                on_click=callbacks["tutup_ubah_profile"],
                content=ft.Text(
                    "Batal",
                    size=13,
                    weight=ft.FontWeight.W_500,
                    color=TEXT_MUTED,
                ),
            ),
        ],
    )

    top_bar = ft.Row(
        alignment=ft.MainAxisAlignment.START,
        controls=[
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_ubah_profile"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
        ],
    )

    badge_verif = ft.Container(
        padding=ft.Padding.symmetric(horizontal=10, vertical=4),
        border_radius=12,
        bgcolor=BADGE_MUTED_BG,
        content=ft.Text(
            "Terverifikasi",
            size=10.5,
            weight=ft.FontWeight.W_600,
            color=BADGE_MUTED_TEXT,
        ),
    )

    kelola_btn = ft.Container(
        on_click=callbacks["toggle_kelola_alamat_profile"],
        content=ft.Row(
            tight=True,
            spacing=3,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Kelola Alamat",
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Icon(ft.Icons.ARROW_FORWARD, size=14, color=ORDER_GREEN),
            ],
        ),
    )

    alamat_controls = [
        _label_bar("Alamat Utama", right_control=kelola_btn),
        ft.Container(
            bgcolor=CARD_BG,
            border_radius=16,
            shadow=soft_shadow(),
            padding=ft.Padding.symmetric(horizontal=14, vertical=13),
            on_click=callbacks["toggle_kelola_alamat_profile"],
            content=ft.Row(
                spacing=12,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.LOCATION_ON_OUTLINED, size=20, color=TEXT_DARK),
                    ft.Column(
                        expand=True,
                        spacing=2,
                        tight=True,
                        controls=[
                            ft.Text(
                                alamat_aktif["alamat"],
                                size=13.5,
                                weight=ft.FontWeight.BOLD,
                                color=TEXT_DARK,
                            ),
                            ft.Text(
                                _sub_alamat(alamat_aktif["alamat"]),
                                size=11,
                                color=TEXT_MUTED,
                            ),
                        ],
                    ),
                ],
            ),
        ),
    ]

    if state.get("show_kelola_alamat_profile"):
        alamat_controls.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=16,
                shadow=soft_shadow(),
                padding=ft.Padding.all(10),
                content=ft.Column(
                    spacing=6,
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
                                                size=12,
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

    vip_card = ft.Container(
        bgcolor=VIP_CARD_BG,
        border_radius=16,
        padding=ft.Padding.symmetric(horizontal=14, vertical=12),
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=40,
                    height=40,
                    border_radius=20,
                    bgcolor=GOLD_STAR_BG,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.STAR, size=20, color=GOLD_DARK),
                ),
                ft.Column(
                    expand=True,
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Member K5 Kuliner VIP",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                        ),
                        ft.Text(
                            f"Terkumpul {poin_fmt} Poin Gurih",
                            size=11.5,
                            color=TEXT_MUTED,
                        ),
                    ],
                ),
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=12, vertical=5),
                    border_radius=12,
                    bgcolor=CARD_BG,
                    content=ft.Text(
                        "Aktif" if is_vip else "Nonaktif",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color=GOLD_DARK if is_vip else TEXT_MUTED,
                    ),
                ),
            ],
        ),
    )

    info_sandi_card = ft.Container(
        bgcolor=INFO_CARD_BG,
        border_radius=16,
        padding=ft.Padding.all(14),
        on_click=callbacks["buka_pengaturan"],
        content=ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Container(
                    padding=ft.Padding.only(top=2),
                    content=ft.Icon(ft.Icons.INFO_OUTLINE, size=18, color="#737672"),
                ),
                ft.Text(
                    expand=True,
                    size=11.5,
                    color="#555854",
                    spans=[
                        ft.TextSpan("Mau ganti kata sandi? Buka "),
                        ft.TextSpan(
                            "Pengaturan",
                            style=ft.TextStyle(weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                        ),
                        ft.TextSpan(", lalu pilih "),
                        ft.TextSpan(
                            "Ganti Kata Sandi",
                            style=ft.TextStyle(weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                        ),
                        ft.TextSpan(" demi keamanan akun Anda."),
                    ],
                ),
            ],
        ),
    )

    return [
        top_bar,
        _avatar_picker_section(state, callbacks),
        info_area,
        ft.Container(height=2),
        _input_card(
            "Nama Lengkap",
            ft.Icons.PERSON_OUTLINE,
            nama_field,
            trailing=nama_check_icon,
            active_accent=True,
        ),
        _input_card(
            "Email",
            ft.Icons.MAIL_OUTLINE,
            email_field,
            trailing=badge_verif,
        ),
        _input_card(
            "No. HP",
            ft.Icons.PHONE_OUTLINED,
            hp_field,
            trailing=ft.Icon(ft.Icons.EDIT_OUTLINED, size=18, color="#8D9299"),
        ),
        ft.Column(spacing=6, tight=True, controls=alamat_controls),
        ft.Container(height=2),
        vip_card,
        info_sandi_card,
        ft.Container(height=8),
    ]