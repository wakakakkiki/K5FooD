import flet as ft

from gui.theme import (
    ALAMAT_LIST,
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
    hitung_ringkasan,
    soft_shadow,
    total_item_cart,
)


def _ambil_alamat(alamat_id: str) -> dict:
    return next((a for a in ALAMAT_LIST if a["id"] == alamat_id), ALAMAT_LIST[0])


def _buat_kartu_metode(metode: dict, dipilih: bool, on_pilih):
    baris_judul = [
        ft.Text(metode["nama"], size=14, weight=ft.FontWeight.BOLD, color=TEXT_DARK)
    ]
    if metode.get("badge"):
        baris_judul.append(
            ft.Container(
                bgcolor="#FCE9B7",
                border_radius=8,
                padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                content=ft.Text(
                    metode["badge"],
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color="#3A2E0F",
                ),
            )
        )

    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=16,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=14, vertical=12),
        on_click=lambda e, mid=metode["id"]: on_pilih(mid),
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=44,
                    height=44,
                    border_radius=12,
                    bgcolor="#F3F1ED",
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(metode["icon"], size=22, color=TEXT_DARK),
                ),
                ft.Column(
                    expand=True,
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Row(
                            spacing=6,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=baris_judul,
                        ),
                        ft.Text(metode["sub"], size=11, color=TEXT_MUTED),
                    ],
                ),
                # Indikator radio donat (tebal hijau tua saat dipilih, abu lembut saat belum)
                ft.Container(
                    width=22,
                    height=22,
                    border_radius=11,
                    bgcolor=CARD_BG,
                    border=ft.Border.all(
                        6 if dipilih else 5,
                        ORDER_GREEN if dipilih else "#EBE7DF",
                    ),
                ),
            ],
        ),
    )


def build_pembayaran_view(
    state: dict,
    info_area: ft.Container,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    cart = state["cart"]
    alamat = _ambil_alamat(state["alamat_id"])
    jml_item = total_item_cart(cart)
    subtotal, ongkir, diskon, total = hitung_ringkasan(cart, state["promo"])
    metode_aktif = state["metode_bayar"]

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
                        on_click=callbacks["tutup_pembayaran"],
                        content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
                    ),
                    ft.Text(
                        "Pembayaran",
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

    # Isi kartu Alamat Pengiriman (+ pilihan alamat kalau klik "Ubah")
    isi_alamat = [
        ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=36,
                            height=36,
                            border_radius=18,
                            bgcolor="#F6EFE1",
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                ft.Icons.LOCATION_ON_OUTLINED,
                                size=18,
                                color=GOLD_ACCENT,
                            ),
                        ),
                        ft.Text("Alamat Pengiriman", size=14, color=TEXT_DARK),
                    ],
                ),
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=6, vertical=4),
                    on_click=callbacks["toggle_ubah_alamat"],
                    content=ft.Text(
                        "Tutup" if state["show_ubah_alamat"] else "Ubah",
                        size=13,
                        weight=ft.FontWeight.BOLD,
                        color=ORDER_GREEN,
                    ),
                ),
            ],
        ),
        ft.Text(alamat["label"], size=15, weight=ft.FontWeight.BOLD, color=ORDER_GREEN),
        ft.Text(alamat["alamat"], size=13, color=TEXT_MUTED),
        ft.Row(
            spacing=6,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.ACCESS_TIME, size=14, color=TEXT_MUTED),
                ft.Text(alamat["estimasi"], size=12, color=TEXT_MUTED),
            ],
        ),
    ]

    if state["show_ubah_alamat"]:
        chips = [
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
                    a["label"],
                    size=12,
                    color=GOLD_ACCENT if state["alamat_id"] == a["id"] else TEXT_DARK,
                    weight=ft.FontWeight.W_600,
                ),
            )
            for a in ALAMAT_LIST
        ]
        isi_alamat.append(ft.Divider(height=1, color=BORDER_LIGHT))
        isi_alamat.append(ft.Row(scroll=ft.ScrollMode.AUTO, spacing=8, controls=chips))

    kartu_alamat = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=16,
        content=ft.Column(spacing=6, controls=isi_alamat),
    )

    header_metode = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(
                "Metode Pembayaran",
                size=15,
                weight=ft.FontWeight.W_600,
                color=ORDER_GREEN,
            ),
            ft.Text(
                "PILIH SATU",
                size=11,
                weight=ft.FontWeight.BOLD,
                color=GOLD_ACCENT,
            ),
        ],
    )

    daftar_metode = [
        _buat_kartu_metode(
            m,
            metode_aktif == m["id"],
            callbacks["pilih_metode_bayar"],
        )
        for m in METODE_BAYAR_LIST
    ]

    kartu_promo = ft.Container(
        bgcolor=CARD_BG,
        border_radius=16,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=12, vertical=10),
        content=ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12,
            controls=[
                ft.Container(
                    width=38,
                    height=38,
                    border_radius=19,
                    bgcolor="#FBF3E3",
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(
                        ft.Icons.CONFIRMATION_NUMBER_OUTLINED,
                        size=18,
                        color=GOLD_ACCENT,
                    ),
                ),
                ft.Column(
                    expand=True,
                    spacing=1,
                    tight=True,
                    controls=[
                        ft.Text("Kode promo", size=14, color=TEXT_DARK),
                        ft.Text(
                            f"Kupon diskon {PROMO_PERSEN}% aktif"
                            if state["promo"]
                            else f"Tersedia kupon diskon {PROMO_PERSEN}%",
                            size=11,
                            color=TEXT_MUTED,
                        ),
                    ],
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

    kartu_ringkasan = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=16,
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Text(
                    "Ringkasan Pesanan",
                    size=15,
                    weight=ft.FontWeight.W_600,
                    color=ORDER_GREEN,
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(f"Subtotal ({jml_item} item)", size=13, color=TEXT_MUTED),
                        ft.Text(
                            format_rp(subtotal),
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Row(
                            spacing=5,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text("Ongkos Kirim", size=13, color=TEXT_MUTED),
                                ft.Container(
                                    on_click=callbacks["info_ongkir"],
                                    content=ft.Icon(
                                        ft.Icons.HELP_OUTLINE,
                                        size=14,
                                        color=TEXT_MUTED,
                                    ),
                                ),
                            ],
                        ),
                        ft.Text(
                            format_rp(ongkir),
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("Diskon", size=13, color=TEXT_MUTED),
                        ft.Text(
                            f"-{format_rp(diskon)}" if diskon else "Rp 0",
                            size=13,
                            weight=ft.FontWeight.BOLD if diskon else ft.FontWeight.NORMAL,
                            color=ORDER_GREEN if diskon else TEXT_MUTED,
                        ),
                    ],
                ),
                ft.Divider(height=1, color=BORDER_LIGHT),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            "Total Pembayaran",
                            size=15,
                            weight=ft.FontWeight.W_600,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            format_rp(total),
                            font_family=FONT_HEADER,
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=GOLD_ACCENT,
                        ),
                    ],
                ),
            ],
        ),
    )

    # Tombol sticky bawah: redup 39% sampai metode bayar dipilih
    aktif = bool(cart) and bool(metode_aktif)
    detail_bottom_area.content = ft.Container(
        height=50,
        border_radius=25,
        bgcolor=ORDER_GREEN if aktif else ft.Colors.with_opacity(0.39, ORDER_GREEN),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["konfirmasi_pembayaran"] if aktif else None,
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

    return [
        header,
        info_area,
        kartu_alamat,
        header_metode,
        ft.Column(spacing=10, controls=daftar_metode),
        kartu_promo,
        kartu_ringkasan,
    ]