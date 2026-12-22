import os
import flet as ft

from gui.theme import (
    ASSETS_DIR,
    BORDER_LIGHT,
    CARD_BG,
    DEFAULT_ADDONS,
    FONT_HEADER,
    GOLD_ACCENT,
    HEART_LIKED,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    buat_ikon_keranjang_badge,
    format_rp,
    load_gambar_atau_placeholder,
    soft_shadow,
)


def build_detail_view(
    state: dict,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    item = state["detail_item"]
    if not item:
        return []

    addons = DEFAULT_ADDONS.get(item["kategori"], [])
    harga_addon_satuan = sum(
        a["harga"] for a in addons if a["id"] in state["detail_addons"]
    )
    qty = state["detail_qty"]
    harga_tampil = (item["harga"] + harga_addon_satuan) * (qty if qty > 0 else 1)
    is_fav = item["id"] in state["favorit"]
    icon_default = (
        ft.Icons.LOCAL_CAFE_OUTLINED
        if item["kategori"] == "Minuman"
        else ft.Icons.FASTFOOD_OUTLINED
    )

    fav_icon = ft.Icon(
        ft.Icons.FAVORITE,
        size=20,
        color=HEART_LIKED if is_fav else ORDER_GREEN,
    )
    fav_btn = ft.Container(
        right=16,
        bottom=0,
        width=40,
        height=40,
        border_radius=20,
        bgcolor=CARD_BG,
        shadow=soft_shadow(),
        alignment=ft.Alignment.CENTER,
        scale=1.0,
        animate_scale=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        content=fav_icon,
    )
    fav_btn.on_click = (
        lambda e, mid=item["id"], ic=fav_icon, bt=fav_btn: callbacks["toggle_favorit"](mid, ic, bt)
    )

    hero = ft.Stack(
        height=275,
        controls=[
            ft.Container(
                height=256,
                border_radius=ft.BorderRadius.only(bottom_left=24, bottom_right=24),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=load_gambar_atau_placeholder(
                    item["gambar"],
                    height=256,
                    icon_name=icon_default,
                    border_radius=0,
                ),
            ),
            ft.Container(
                left=16,
                top=14,
                width=38,
                height=38,
                border_radius=19,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_detail"],
                content=ft.Icon(ft.Icons.CHEVRON_LEFT, size=24, color=TEXT_DARK),
            ),
            ft.Container(
                right=16,
                top=14,
                width=40,
                height=40,
                border_radius=20,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=lambda e: callbacks["pindah_tab"]("keranjang"),
                content=buat_ikon_keranjang_badge(
                    state["cart"],
                    TEXT_DARK,
                    size=20,
                    badge_bg="#F2D37E",
                    badge_fg=TEXT_DARK,
                ),
            ),
            ft.Container(
                bottom=30,
                left=0,
                right=0,
                alignment=ft.Alignment.CENTER,
                content=ft.Row(
                    tight=True,
                    spacing=6,
                    controls=[
                        ft.Container(width=7, height=7, border_radius=4, bgcolor=CARD_BG),
                        ft.Container(width=7, height=7, border_radius=4, bgcolor=ft.Colors.with_opacity(0.45, CARD_BG)),
                        ft.Container(width=7, height=7, border_radius=4, bgcolor=ft.Colors.with_opacity(0.45, CARD_BG)),
                    ],
                ),
            ),
            ft.Container(
                left=16,
                bottom=4,
                bgcolor=CARD_BG,
                border_radius=16,
                padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                shadow=soft_shadow(),
                content=ft.Row(
                    tight=True,
                    spacing=4,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.STAR, size=14, color=GOLD_ACCENT),
                        ft.Text(item["rating"], size=12, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                        ft.Text(f"({item['ulasan']})", size=11, color=TEXT_MUTED),
                    ],
                ),
            ),
            fav_btn,
        ],
    )

    harga_num = f"{harga_tampil:,.0f}".replace(",", ".")
    baris_harga_qty = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.END,
        controls=[
            ft.Column(
                spacing=2,
                tight=True,
                controls=[
                    ft.Text("HARGA", size=10, color=TEXT_MUTED, weight=ft.FontWeight.W_600),
                    ft.Text(
                        spans=[
                            ft.TextSpan(
                                "Rp ",
                                style=ft.TextStyle(size=16, color=GOLD_ACCENT, weight=ft.FontWeight.BOLD),
                            ),
                            ft.TextSpan(
                                harga_num,
                                style=ft.TextStyle(size=28, color=ORDER_GREEN, weight=ft.FontWeight.BOLD),
                            ),
                        ],
                    ),
                ],
            ),
            ft.Column(
                spacing=4,
                horizontal_alignment=ft.CrossAxisAlignment.END,
                tight=True,
                controls=[
                    ft.Text("JUMLAH", size=10, color=TEXT_MUTED, weight=ft.FontWeight.W_600),
                    ft.Container(
                        bgcolor=CARD_BG,
                        border_radius=24,
                        padding=ft.Padding.symmetric(horizontal=6, vertical=4),
                        border=ft.Border.all(1, BORDER_LIGHT),
                        content=ft.Row(
                            tight=True,
                            spacing=12,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    width=28,
                                    height=28,
                                    border_radius=14,
                                    bgcolor="#F0EDE6",
                                    alignment=ft.Alignment.CENTER,
                                    on_click=lambda e: callbacks["ubah_qty"](-1),
                                    content=ft.Icon(ft.Icons.REMOVE, size=16, color=TEXT_DARK),
                                ),
                                ft.Text(str(qty), size=14, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                                ft.Container(
                                    width=28,
                                    height=28,
                                    border_radius=14,
                                    bgcolor=ORDER_GREEN,
                                    alignment=ft.Alignment.CENTER,
                                    on_click=lambda e: callbacks["ubah_qty"](1),
                                    content=ft.Icon(ft.Icons.ADD, size=16, color=CARD_BG),
                                ),
                            ],
                        ),
                    ),
                ],
            ),
        ],
    )

    addon_cards = []
    for add in addons:
        dipilih = add["id"] in state["detail_addons"]
        addon_cards.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=16,
                padding=ft.Padding.symmetric(horizontal=12, vertical=10),
                border=ft.Border.all(1.5 if dipilih else 1, ORDER_GREEN if dipilih else BORDER_LIGHT),
                on_click=lambda e, aid=add["id"]: callbacks["toggle_addon"](aid),
                content=ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=12,
                    controls=[
                        ft.Container(
                            width=46,
                            height=46,
                            border_radius=23,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            bgcolor="#EFEAE0",
                            alignment=ft.Alignment.CENTER,
                            content=(
                                ft.Image(src=add["gambar"], width=46, height=46, fit=ft.BoxFit.COVER)
                                if os.path.exists(os.path.join(ASSETS_DIR, add["gambar"]))
                                else ft.Icon(ft.Icons.RESTAURANT_MENU, size=20, color=TEXT_MUTED)
                            ),
                        ),
                        ft.Column(
                            expand=True,
                            spacing=2,
                            tight=True,
                            controls=[
                                ft.Text(add["nama"], size=13, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                                ft.Text(f"+{format_rp(add['harga'])}", size=11, color=TEXT_MUTED),
                            ],
                        ),
                        ft.Container(
                            width=22,
                            height=22,
                            border_radius=11,
                            bgcolor=ORDER_GREEN if dipilih else CARD_BG,
                            border=ft.Border.all(1.5, ORDER_GREEN if dipilih else "#C8C8C8"),
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.CHECK, size=14, color=CARD_BG) if dipilih else None,
                        ),
                    ],
                ),
            )
        )

    body_detail = ft.Container(
        padding=ft.Padding.only(left=16, right=16, top=8, bottom=16),
        content=ft.Column(
            spacing=12,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Text(
                    item["nama"],
                    font_family=FONT_HEADER,
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Text(
                    item.get("deskripsi_lengkap", item["deskripsi_singkat"]),
                    size=12,
                    color=TEXT_MUTED,
                ),
                baris_harga_qty,
                ft.Container(height=2),
                ft.Text("Pilihan Tambahan", size=14, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                ft.Column(spacing=10, controls=addon_cards),
            ],
        ),
    )

    order_aktif = qty > 0
    detail_bottom_area.content = ft.Container(
        height=50,
        border_radius=25,
        bgcolor=ORDER_GREEN if order_aktif else ft.Colors.with_opacity(0.39, ORDER_GREEN),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["submit_order"] if order_aktif else None,
        content=ft.Row(
            tight=True,
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Order",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG if order_aktif else TEXT_DARK,
                ),
                ft.Icon(
                    ft.Icons.ARROW_FORWARD,
                    size=18,
                    color=CARD_BG if order_aktif else TEXT_DARK,
                ),
            ],
        ),
    )

    return [hero, body_detail]