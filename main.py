import flet as ft
from gui.customer import customer_page
from gui.theme import (
    BG_COLOR,
    CARD_BG,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_MUTED,
    soft_shadow,
)
from gui.views import auth_page

GOLD_TITLE = "#F3D37A"
CREAM_ICON_BG = "#FAF1D6"
MINT_ICON_BG = "#F2EFE9"
GOLD_ICON_DARK = "#8C6518"


def _role_card(
    icon_name,
    icon_bg: str,
    icon_color: str,
    title: str,
    subtitle: str,
    on_click,
) -> ft.Container:
    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=18,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=16, vertical=15),
        on_click=on_click,
        content=ft.Row(
            spacing=14,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=44,
                    height=44,
                    border_radius=22,
                    bgcolor=icon_bg,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(icon_name, size=22, color=icon_color),
                ),
                ft.Column(
                    expand=True,
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text(
                            title,
                            size=14.5,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            subtitle,
                            size=11.5,
                            color=TEXT_MUTED,
                        ),
                    ],
                ),
                ft.Icon(
                    ft.Icons.CHEVRON_RIGHT,
                    size=20,
                    color="#7B7E82",
                ),
            ],
        ),
    )


def _header_hero() -> ft.Container:
    ring_luar = ft.Container(
        width=250,
        height=250,
        border_radius=125,
        border=ft.Border.all(1, "#2A5A42"),
    )
    ring_dalam = ft.Container(
        width=180,
        height=180,
        border_radius=90,
        border=ft.Border.all(1, "#33684C"),
    )

    divider_emas = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=8,
        controls=[
            ft.Container(width=82, height=1, bgcolor="#5C7A68"),
            ft.Container(width=7, height=7, border_radius=4, bgcolor=GOLD_TITLE),
            ft.Container(width=82, height=1, bgcolor="#5C7A68"),
        ],
    )

    konten = ft.Column(
        spacing=8,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=36,
                height=36,
                border_radius=18,
                bgcolor="#224433",
                alignment=ft.Alignment.CENTER,
                content=ft.Icon(
                    ft.Icons.RESTAURANT_MENU,
                    size=18,
                    color=GOLD_TITLE,
                ),
            ),
            ft.Text(
                "K5FooD",
                font_family=FONT_HEADER,
                size=32,
                weight=ft.FontWeight.BOLD,
                color=GOLD_TITLE,
            ),
            divider_emas,
            ft.Text(
                "Pesan makanan favoritmu dengan mudah",
                size=12,
                color="#DCE4DF",
                text_align=ft.TextAlign.CENTER,
            ),
        ],
    )

    return ft.Container(
        height=205,
        bgcolor=ORDER_GREEN,
        border_radius=ft.BorderRadius.only(bottom_left=32, bottom_right=32),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=soft_shadow(),
        content=ft.Stack(
            expand=True,
            controls=[
                ft.Container(alignment=ft.Alignment.CENTER, content=ring_luar),
                ft.Container(alignment=ft.Alignment.CENTER, content=ring_dalam),
                ft.Container(
                    alignment=ft.Alignment.CENTER,
                    padding=ft.Padding.only(top=14, left=20, right=20, bottom=14),
                    content=konten,
                ),
            ],
        ),
    )


def main(page: ft.Page):
    page.title = "K5FooD"
    page.window.width = 400
    page.window.height = 800
    page.bgcolor = BG_COLOR
    page.padding = ft.Padding.all(0)
    page.spacing = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

    info_area = ft.Container(visible=False)

    def buka_login_pembeli(e=None):
        def masuk_customer(user_data=None):
            customer_page(
                page,
                on_back=lambda: main(page),
                user_data=user_data,
            )

        auth_page(
            page,
            on_success=masuk_customer,
            on_guest=lambda: masuk_customer(None),
            on_back=lambda: main(page),
        )

    def buka_penjual(e=None):
        info_area.visible = True
        info_area.content = ft.Container(
            bgcolor="#EAF2EE",
            border_radius=12,
            padding=ft.Padding.symmetric(horizontal=14, vertical=10),
            content=ft.Text(
                "Dashboard Penjual belum terhubung, siap dilanjut next step.",
                size=12,
                color=ORDER_GREEN,
                text_align=ft.TextAlign.CENTER,
            ),
        )
        page.update()

    page.clean()
    page.add(
        ft.Column(
            expand=True,
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                _header_hero(),
                ft.Container(
                    expand=True,
                    padding=ft.Padding.symmetric(horizontal=22, vertical=28),
                    content=ft.Column(
                        spacing=0,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=[
                            ft.Column(
                                spacing=8,
                                tight=True,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Container(
                                        width=54,
                                        height=54,
                                        border_radius=27,
                                        bgcolor=CREAM_ICON_BG,
                                        alignment=ft.Alignment.CENTER,
                                        content=ft.Icon(
                                            ft.Icons.ROOM_SERVICE_OUTLINED,
                                            size=26,
                                            color=GOLD_ICON_DARK,
                                        ),
                                    ),
                                    ft.Text(
                                        "K5FooD",
                                        font_family=FONT_HEADER,
                                        size=22,
                                        weight=ft.FontWeight.BOLD,
                                        color=ORDER_GREEN,
                                    ),
                                    ft.Text(
                                        "Pesan makanan dengan mudah",
                                        size=12.5,
                                        color=TEXT_MUTED,
                                    ),
                                ],
                            ),
                            ft.Container(height=28),
                            ft.Text(
                                "Masuk sebagai siapa?",
                                font_family=FONT_HEADER,
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=ORDER_GREEN,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Container(height=20),
                            _role_card(
                                icon_name=ft.Icons.SHOPPING_BAG_OUTLINED,
                                icon_bg=MINT_ICON_BG,
                                icon_color=ORDER_GREEN,
                                title="Saya Pembeli",
                                subtitle="Pilih menu dan pesan makanan",
                                on_click=buka_login_pembeli,
                            ),
                            ft.Container(height=14),
                            _role_card(
                                icon_name=ft.Icons.STOREFRONT_OUTLINED,
                                icon_bg=CREAM_ICON_BG,
                                icon_color=GOLD_ICON_DARK,
                                title="Saya Penjual",
                                subtitle="Kelola antrean dan menu",
                                on_click=buka_penjual,
                            ),
                            ft.Container(height=16),
                            info_area,
                        ],
                    ),
                ),
            ],
        )
    )


ft.run(main)