import flet as ft

from gui.theme import (
    BORDER_LIGHT,
    CARD_BG,
    DEFAULT_ADDONS,
    FONT_HEADER,
    GOLD_ACCENT,
    ORDER_GREEN,
    PROMO_PERSEN,
    TEXT_DARK,
    TEXT_MUTED,
    cari_menu_by_id,
    format_rp,
    harga_satuan,
    hitung_ringkasan,
    load_gambar_atau_placeholder,
    soft_shadow,
)


def _buat_kartu_cart(idx: int, line: dict, callbacks: dict):
    menu = cari_menu_by_id(line["id"])
    addons = DEFAULT_ADDONS.get(menu["kategori"], [])
    nama_addon = [a["nama"] for a in addons if a["id"] in line["addons"]]
    sub = ", ".join(nama_addon) if nama_addon else menu["deskripsi_singkat"]
    icon_default = (
        ft.Icons.LOCAL_CAFE_OUTLINED
        if menu["kategori"] == "Minuman"
        else ft.Icons.FASTFOOD_OUTLINED
    )
    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        padding=12,
        shadow=soft_shadow(),
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=76,
                    content=load_gambar_atau_placeholder(
                        menu["gambar"], height=76, icon_name=icon_default, border_radius=16
                    ),
                ),
                ft.Column(
                    expand=True,
                    spacing=3,
                    tight=True,
                    controls=[
                        ft.Text(
                            menu["nama"],
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                            max_lines=1,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                        ft.Text(
                            sub,
                            size=10,
                            color=TEXT_MUTED,
                            max_lines=1,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                        ft.Text(
                            format_rp(harga_satuan(line) * line["qty"]),
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
                ft.Row(
                    tight=True,
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=30,
                            height=30,
                            border_radius=15,
                            bgcolor="#F0EDE6",
                            alignment=ft.Alignment.CENTER,
                            on_click=lambda e, i=idx: callbacks["ubah_qty_cart"](i, -1),
                            content=ft.Icon(ft.Icons.REMOVE, size=16, color=TEXT_MUTED),
                        ),
                        ft.Text(str(line["qty"]), size=14, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                        ft.Container(
                            width=30,
                            height=30,
                            border_radius=15,
                            bgcolor=ORDER_GREEN,
                            alignment=ft.Alignment.CENTER,
                            on_click=lambda e, i=idx: callbacks["ubah_qty_cart"](i, 1),
                            content=ft.Icon(ft.Icons.ADD, size=16, color=CARD_BG),
                        ),
                    ],
                ),
            ],
        ),
    )


def _baris_ringkasan(label: str, nilai: str):
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.Text(label, size=13, color=TEXT_MUTED),
            ft.Text(nilai, size=13, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
        ],
    )


def build_cart_view(
    state: dict,
    info_area: ft.Container,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    cart = state["cart"]
    subtotal, ongkir, diskon, total = hitung_ringkasan(cart, state["promo"])

    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Row(
                spacing=14,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=40,
                        height=40,
                        border_radius=20,
                        bgcolor=CARD_BG,
                        shadow=soft_shadow(),
                        alignment=ft.Alignment.CENTER,
                        on_click=callbacks["tutup_keranjang"],
                        content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
                    ),
                    ft.Text(
                        "Keranjang",
                        font_family=FONT_HEADER,
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=ORDER_GREEN,
                    ),
                ],
            ),
            ft.Container(
                width=40,
                height=40,
                border_radius=20,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["kosongkan_cart"],
                content=ft.Icon(ft.Icons.DELETE_OUTLINE, size=20, color=TEXT_DARK),
            ),
        ],
    )

    controls = [header, info_area]

    if not cart:
        controls.append(
            ft.Container(
                height=300,
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED, size=48, color=TEXT_MUTED),
                        ft.Text("Keranjang masih kosong", size=13, color=TEXT_MUTED),
                    ],
                ),
            )
        )
    else:
        controls.extend(_buat_kartu_cart(i, l, callbacks) for i, l in enumerate(cart))

        controls.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=16,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=12, vertical=10),
                content=ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=12,
                    controls=[
                        ft.Container(
                            width=36,
                            height=36,
                            border_radius=10,
                            bgcolor="#FBF3E3",
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.CONFIRMATION_NUMBER_OUTLINED, size=18, color=GOLD_ACCENT),
                        ),
                        ft.Text(
                            f"Promo {PROMO_PERSEN}% aktif" if state["promo"] else "Kode promo",
                            size=14,
                            color=TEXT_DARK,
                            expand=True,
                        ),
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=22, vertical=9),
                            border_radius=20,
                            bgcolor=ORDER_GREEN,
                            on_click=callbacks["toggle_promo"],
                            content=ft.Text(
                                "Lepas" if state["promo"] else "Pakai",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color=CARD_BG,
                            ),
                        ),
                    ],
                ),
            )
        )

        ringkasan = [
            _baris_ringkasan("Subtotal", format_rp(subtotal)),
            _baris_ringkasan("Ongkos Kirim", format_rp(ongkir)),
        ]
        if diskon:
            ringkasan.append(_baris_ringkasan(f"Diskon {PROMO_PERSEN}%", f"-{format_rp(diskon)}"))
        ringkasan.append(ft.Divider(height=1, color=BORDER_LIGHT))
        ringkasan.append(
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text("Total", size=15, weight=ft.FontWeight.BOLD, color=TEXT_DARK),
                    ft.Text(format_rp(total), size=20, weight=ft.FontWeight.BOLD, color=GOLD_ACCENT),
                ],
            )
        )
        controls.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=20,
                shadow=soft_shadow(),
                padding=16,
                content=ft.Column(spacing=10, controls=ringkasan),
            )
        )

    aktif = bool(cart)
    detail_bottom_area.content = ft.Container(
        height=50,
        border_radius=25,
        bgcolor=ORDER_GREEN if aktif else ft.Colors.with_opacity(0.39, ORDER_GREEN),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["checkout"] if aktif else None,
        content=ft.Row(
            tight=True,
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Pembayaran",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG if aktif else TEXT_DARK,
                ),
                ft.Icon(
                    ft.Icons.ARROW_FORWARD,
                    size=18,
                    color=CARD_BG if aktif else TEXT_DARK,
                ),
            ],
        ),
    )
    return controls