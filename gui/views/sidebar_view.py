import os
import flet as ft

from gui.theme import (
    ALAMAT_LIST,
    ASSETS_DIR,
    CARD_BG,
    FONT_HEADER,
    format_rp,
)

HEADER_GREEN = "#456451"
DARK_PILL_GREEN = "#1D3B2A"
GOLD_CARD = "#C99D2B"
GOLD_CREAM_TEXT = "#FFF2CF"
GOLD_LINE = "#F2E2B6"
SWITCH_PILL_BG = "#F0EBE0"
SWITCH_GOLD_TEXT = "#7A5616"
LOGOUT_RED = "#B8281D"
VERSION_GRAY = "#B0B7BF"


def _avatar_sidebar():
    foto = None
    for nama in ("image/avatar.jpg", "image/avatar.png"):
        if os.path.exists(os.path.join(ASSETS_DIR, nama)):
            foto = ft.Image(src=nama, width=64, height=64, fit=ft.BoxFit.COVER)
            break

    return ft.Container(
        width=64,
        height=64,
        border_radius=32,
        bgcolor="#2B4C3B",
        border=ft.Border.all(2.5, CARD_BG),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        alignment=ft.Alignment.CENTER,
        content=foto or ft.Icon(ft.Icons.PERSON, size=34, color="#F3E5C0"),
    )


def _drawer_menu_item(icon_name, label: str, on_click):
    return ft.Container(
        padding=ft.Padding.symmetric(horizontal=14, vertical=9),
        border_radius=12,
        on_click=on_click,
        content=ft.Row(
            spacing=14,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(icon_name, size=20, color="#1F1F1F"),
                ft.Text(
                    label,
                    size=14,
                    weight=ft.FontWeight.W_500,
                    color="#1F1F1F",
                ),
            ],
        ),
    )


def _activity_row(entry: dict, is_last: bool):
    dot = ft.Container(
        width=12,
        height=12,
        border_radius=6,
        bgcolor=GOLD_CARD,
        border=ft.Border.all(2.5, CARD_BG),
    )
    line = ft.Container(
        width=2.5,
        height=18 if is_last else 38,
        bgcolor=GOLD_LINE,
    )

    return ft.Row(
        spacing=12,
        vertical_alignment=ft.CrossAxisAlignment.START,
        controls=[
            ft.Column(
                spacing=0,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(height=4),
                    dot,
                    line,
                ],
            ),
            ft.Column(
                expand=True,
                spacing=1,
                tight=True,
                controls=[
                    ft.Text(
                        entry["waktu"],
                        size=10.5,
                        color=GOLD_CREAM_TEXT,
                    ),
                    ft.Text(
                        entry["nama"],
                        size=13,
                        weight=ft.FontWeight.BOLD,
                        color=CARD_BG,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Text(
                        f"{entry['qty']}pcs",
                        size=11,
                        color=GOLD_CREAM_TEXT,
                    ),
                ],
            ),
            ft.Container(
                padding=ft.Padding.only(top=14),
                content=ft.Text(
                    format_rp(entry["total"]),
                    size=12.5,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
            ),
        ],
    )


def build_sidebar_view(state: dict, callbacks: dict) -> ft.Container:
    alamat_aktif = next(
        (a for a in ALAMAT_LIST if a["id"] == state["alamat_id"]),
        ALAMAT_LIST[0],
    )
    is_vip = state["is_vip"]
    history = state.get("order_history", [])[:2]

    header_section = ft.Container(
        bgcolor=HEADER_GREEN,
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    padding=ft.Padding.only(left=18, right=18, top=16, bottom=12),
                    content=ft.Column(
                        spacing=10,
                        tight=True,
                        controls=[
                            ft.Text(
                                "K5FooD",
                                font_family=FONT_HEADER,
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=CARD_BG,
                            ),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    _avatar_sidebar(),
                                    ft.Container(
                                        padding=ft.Padding.symmetric(horizontal=14, vertical=7),
                                        border_radius=10,
                                        bgcolor=DARK_PILL_GREEN,
                                        border=ft.Border.all(1, CARD_BG),
                                        on_click=callbacks["drawer_ubah_profile"],
                                        content=ft.Row(
                                            tight=True,
                                            spacing=6,
                                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                            controls=[
                                                ft.Icon(
                                                    ft.Icons.EDIT_OUTLINED,
                                                    size=14,
                                                    color=CARD_BG,
                                                ),
                                                ft.Text(
                                                    "Ubah",
                                                    size=12.5,
                                                    weight=ft.FontWeight.W_600,
                                                    color=CARD_BG,
                                                ),
                                            ],
                                        ),
                                    ),
                                ],
                            ),
                            ft.Row(
                                controls=[
                                    ft.Container(
                                        padding=ft.Padding.symmetric(horizontal=12, vertical=4),
                                        border_radius=16,
                                        bgcolor=DARK_PILL_GREEN,
                                        border=ft.Border.all(
                                            1,
                                            "#E8C97A" if is_vip else "#B7C7BC",
                                        ),
                                        on_click=callbacks["drawer_pengaturan"],
                                        content=ft.Row(
                                            tight=True,
                                            spacing=6,
                                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                            controls=[
                                                ft.Icon(
                                                    ft.Icons.WORKSPACE_PREMIUM_OUTLINED,
                                                    size=13,
                                                    color="#E8C97A" if is_vip else "#C9D6CE",
                                                ),
                                                ft.Text(
                                                    "VIP" if is_vip else "Member",
                                                    size=11,
                                                    weight=ft.FontWeight.W_600,
                                                    color=CARD_BG,
                                                ),
                                            ],
                                        ),
                                    )
                                ]
                            ),
                            ft.Column(
                                spacing=2,
                                tight=True,
                                controls=[
                                    ft.Text(
                                        state["profile_nama"],
                                        font_family=FONT_HEADER,
                                        size=17,
                                        weight=ft.FontWeight.BOLD,
                                        color=CARD_BG,
                                        max_lines=1,
                                        overflow=ft.TextOverflow.ELLIPSIS,
                                    ),
                                    ft.Text(
                                        alamat_aktif["alamat"],
                                        size=11,
                                        color="#E1E8E3",
                                        max_lines=1,
                                        overflow=ft.TextOverflow.ELLIPSIS,
                                    ),
                                ],
                            ),
                        ],
                    ),
                ),
                ft.Container(
                    height=12,
                    bgcolor=CARD_BG,
                    border_radius=ft.BorderRadius.only(top_left=26, top_right=26),
                ),
            ],
        ),
    )

    switch_mode_btn = ft.Container(
        padding=ft.Padding.symmetric(horizontal=14, vertical=10),
        border_radius=12,
        bgcolor=SWITCH_PILL_BG,
        on_click=callbacks["drawer_ganti_penjual"],
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.SWAP_HORIZ, size=20, color=SWITCH_GOLD_TEXT),
                ft.Text(
                    "Ganti ke Mode Penjual",
                    size=13.5,
                    weight=ft.FontWeight.W_600,
                    color=SWITCH_GOLD_TEXT,
                ),
            ],
        ),
    )

    top_group = ft.Column(
        spacing=4,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            switch_mode_btn,
            _drawer_menu_item(
                ft.Icons.SETTINGS_OUTLINED,
                "Pengaturan",
                callbacks["drawer_pengaturan"],
            ),
            _drawer_menu_item(
                ft.Icons.HELP_OUTLINE,
                "Bantuan",
                callbacks["drawer_bantuan"],
            ),
        ],
    )

    activity_items = (
        [
            _activity_row(entry, idx == len(history) - 1)
            for idx, entry in enumerate(history)
        ]
        if history
        else [
            ft.Text(
                "Belum ada aktivitas pesanan.",
                size=12,
                color=GOLD_CREAM_TEXT,
            )
        ]
    )

    activity_card = ft.Container(
        bgcolor=GOLD_CARD,
        border_radius=16,
        padding=ft.Padding.all(14),
        content=ft.Column(
            spacing=10,
            tight=True,
            controls=[
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.HISTORY, size=19, color=CARD_BG),
                        ft.Text(
                            "Activity Information",
                            size=13.5,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                    ],
                ),
                ft.Column(spacing=0, tight=True, controls=activity_items),
            ],
        ),
    )

    sign_out_btn = ft.Container(
        height=44,
        border_radius=12,
        bgcolor=CARD_BG,
        border=ft.Border.all(1, "#E5E2DC"),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["drawer_sign_out"],
        content=ft.Row(
            tight=True,
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.LOGOUT, size=18, color=LOGOUT_RED),
                ft.Text(
                    "Sign Out",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color=LOGOUT_RED,
                ),
            ],
        ),
    )

    bottom_group = ft.Column(
        spacing=0,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            activity_card,
            ft.Container(height=12),
            sign_out_btn,
            ft.Container(height=6),
            ft.Text(
                "Version 1.0.0",
                size=11,
                color=VERSION_GRAY,
                text_align=ft.TextAlign.CENTER,
            ),
        ],
    )

    body_section = ft.Container(
        expand=True,
        bgcolor=CARD_BG,
        padding=ft.Padding.only(left=14, right=14, top=4, bottom=14),
        content=ft.Column(
            expand=True,
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                top_group,
                ft.Container(expand=True),
                bottom_group,
            ],
        ),
    )

    return ft.Container(
        expand=True,
        bgcolor=CARD_BG,
        border_radius=ft.BorderRadius.only(top_right=20, bottom_right=20),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=ft.BoxShadow(
            blur_radius=20,
            spread_radius=0,
            color="#40000000",
            offset=ft.Offset(4, 0),
        ),
        content=ft.Column(
            expand=True,
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[header_section, body_section],
        ),
    )