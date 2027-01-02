import flet as ft

from gui.theme import (
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)

GOLD_TEXT = "#8A6D22"
ONLINE_PILL_BG = "#FBF0C7"
OFFLINE_PILL_BG = "#E7F0EA"
ACTIVE_CIRCLE_BG = "#FBF0C7"
PENDING_CIRCLE_BG = "#F2EFE8"
PENDING_CIRCLE_BORDER = "#CBC6BB"
LINE_PENDING = "#DDD8CE"
DIVIDER_SOFT = "#ECE9E2"
DANGER_RED = "#B83933"
CANCEL_CONFIRM_BG = "#FDE8E6"
BTN_DISABLED_BG = "#85948B"

STATUS_STEPS = [
    ("baru", "Baru"),
    ("dimasak", "Dimasak"),
    ("siap", "Selesai"),
    ("selesai", "Diambil"),
]


def _format_rp_padat(angka: int) -> str:
    return f"Rp{int(angka):,}".replace(",", ".")


def _ambil_items(order: dict) -> list[dict]:
    raw_items = order.get("items")
    if isinstance(raw_items, list) and raw_items:
        hasil = []
        for idx, it in enumerate(raw_items):
            if isinstance(it, dict):
                nama = str(it.get("nama") or it.get("name") or f"Menu {idx + 1}")
                try:
                    qty = max(1, int(it.get("qty", it.get("jumlah", 1))))
                except (TypeError, ValueError):
                    qty = 1
                try:
                    harga_satuan = int(it.get("harga", it.get("price", 0)))
                except (TypeError, ValueError):
                    harga_satuan = 0
                try:
                    subtotal_item = int(it.get("subtotal", harga_satuan * qty))
                except (TypeError, ValueError):
                    subtotal_item = harga_satuan * qty
                hasil.append({"nama": nama, "qty": qty, "subtotal": subtotal_item})
            elif isinstance(it, str) and it.strip():
                hasil.append({"nama": it.strip(), "qty": 1, "subtotal": 0})
        if hasil:
            return hasil

    nama_fallback = str(
        order.get("menu")
        or order.get("nama_menu")
        or f"Pesanan #{order.get('id', '-')}"
    )
    try:
        qty_fb = max(1, int(order.get("jumlah_item", 1)))
    except (TypeError, ValueError):
        qty_fb = 1
    try:
        total_fb = int(order.get("total_harga", order.get("total", 0)))
    except (TypeError, ValueError):
        total_fb = 0
    return [{"nama": nama_fallback, "qty": qty_fb, "subtotal": total_fb}]


def _baris_info(label: str, konten_kanan: ft.Control) -> ft.Row:
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(label, size=12.5, color="#5F6662"),
            konten_kanan,
        ],
    )


def build_detail_pesanan_view(
    state: dict,
    callbacks: dict,
    bottom_nav_area: ft.Container,
) -> list:
    order_id = state.get("detail_order_id")
    daftar_pesanan = state.get("penjual_pesanan") or []
    order = next(
        (p for p in daftar_pesanan if str(p.get("id")) == str(order_id)),
        None,
    )

    if not order:
        bottom_nav_area.padding = ft.Padding.all(0)
        bottom_nav_area.bgcolor = CARD_BG
        bottom_nav_area.content = ft.Container(
            bgcolor=CARD_BG,
            border=ft.Border.all(1, BORDER_LIGHT),
            padding=ft.Padding.symmetric(horizontal=20, vertical=14),
            content=ft.Container(
                height=46,
                border_radius=23,
                bgcolor=ORDER_GREEN,
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["kembali_dari_detail"],
                content=ft.Text(
                    "Kembali",
                    size=13.5,
                    weight=ft.FontWeight.W_600,
                    color=CARD_BG,
                ),
            ),
        )
        return [
            ft.Container(height=12),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=20,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=20, vertical=28),
                content=ft.Column(
                    spacing=6,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.RECEIPT_LONG_OUTLINED, size=30, color=TEXT_MUTED),
                        ft.Text(
                            "Pesanan tidak ditemukan.",
                            size=13.5,
                            weight=ft.FontWeight.W_600,
                            color=TEXT_DARK,
                        ),
                    ],
                ),
            ),
        ]

    jam_masuk = str(order.get("jam_masuk") or order.get("waktu_masuk") or "-")
    channel_raw = str(order.get("channel") or order.get("sumber") or "online").strip().lower()
    is_online = channel_raw in ("online", "ojol", "delivery", "aplikasi")
    sumber_label = "Online" if is_online else "Offline"

    try:
        durasi_val = max(1, int(order.get("durasi", order.get("estimasi_menit", 12))))
    except (TypeError, ValueError):
        durasi_val = 12

    metode_bayar = str(
        order.get("metode_bayar")
        or order.get("pembayaran")
        or ("QRIS" if is_online else "Tunai")
    )
    is_qris = "qris" in metode_bayar.lower()

    # === 1. Kartu Info Ringkas ===
    card_info = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=18),
        content=ft.Column(
            spacing=14,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                _baris_info(
                    "Waktu masuk",
                    ft.Text(
                        jam_masuk,
                        size=13.5,
                        weight=ft.FontWeight.BOLD,
                        color=TEXT_DARK,
                    ),
                ),
                _baris_info(
                    "Sumber",
                    ft.Container(
                        bgcolor=ONLINE_PILL_BG if is_online else OFFLINE_PILL_BG,
                        border_radius=12,
                        padding=ft.Padding.symmetric(horizontal=12, vertical=4),
                        content=ft.Text(
                            sumber_label,
                            size=11.5,
                            weight=ft.FontWeight.W_600,
                            color=GOLD_TEXT if is_online else ORDER_GREEN,
                        ),
                    ),
                ),
                _baris_info(
                    "Estimasi persiapan",
                    ft.Text(
                        f"± {durasi_val} mnt",
                        size=13,
                        weight=ft.FontWeight.W_600,
                        color=TEXT_DARK,
                    ),
                ),
                _baris_info(
                    "Metode pembayaran",
                    ft.Row(
                        spacing=6,
                        tight=True,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.QR_CODE_2 if is_qris else ft.Icons.PAYMENTS_OUTLINED,
                                size=17,
                                color=ORDER_GREEN,
                            ),
                            ft.Text(
                                metode_bayar,
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color=ORDER_GREEN,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    # === 2. Kartu Rincian Pesanan ===
    items = _ambil_items(order)
    subtotal_items = sum(it["subtotal"] for it in items)
    try:
        subtotal = (
            subtotal_items
            if subtotal_items > 0
            else int(order.get("subtotal", order.get("total_harga", 0)))
        )
    except (TypeError, ValueError):
        subtotal = 0

    ongkir_raw = order.get("ongkos_kirim")
    if ongkir_raw is None:
        ongkos_kirim = 8000 if (is_online and subtotal > 0) else 0
    else:
        try:
            ongkos_kirim = max(0, int(ongkir_raw))
        except (TypeError, ValueError):
            ongkos_kirim = 0

    total = subtotal + ongkos_kirim

    baris_items = []
    for it in items:
        harga_label = _format_rp_padat(it["subtotal"]) if it["subtotal"] > 0 else "-"
        baris_items.append(
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Row(
                        expand=True,
                        spacing=6,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                it["nama"],
                                size=13,
                                weight=ft.FontWeight.W_500,
                                color=TEXT_DARK,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                f"x{it['qty']}",
                                size=11.5,
                                weight=ft.FontWeight.W_600,
                                color=TEXT_MUTED,
                            ),
                        ],
                    ),
                    ft.Container(width=8),
                    ft.Text(
                        harga_label,
                        size=13,
                        color=TEXT_DARK,
                    ),
                ],
            )
        )

    rincian_controls = [
        ft.Text(
            "Rincian Pesanan",
            font_family=FONT_HEADER,
            size=17,
            weight=ft.FontWeight.BOLD,
            color=ORDER_GREEN,
        ),
        ft.Column(spacing=11, tight=True, controls=baris_items),
        ft.Container(height=1, bgcolor=DIVIDER_SOFT),
        ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("Subtotal", size=12.5, color="#5F6662"),
                ft.Text(_format_rp_padat(subtotal), size=12.5, color=TEXT_DARK),
            ],
        ),
    ]

    if ongkos_kirim > 0:
        rincian_controls.append(
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text("Ongkos Kirim", size=12.5, color="#5F6662"),
                    ft.Text(_format_rp_padat(ongkos_kirim), size=12.5, color=TEXT_DARK),
                ],
            )
        )

    rincian_controls.append(
        ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Total",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_DARK,
                ),
                ft.Text(
                    _format_rp_padat(total),
                    font_family=FONT_HEADER,
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color=GOLD_TEXT,
                ),
            ],
        )
    )

    catatan = str(order.get("catatan") or "").strip()
    if catatan:
        rincian_controls.extend(
            [
                ft.Container(height=1, bgcolor=DIVIDER_SOFT),
                ft.Text(
                    f"Catatan: {catatan}",
                    size=11.5,
                    italic=True,
                    color=TEXT_MUTED,
                ),
            ]
        )

    card_rincian = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=18),
        content=ft.Column(
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=rincian_controls,
        ),
    )

    # === 3. Kartu Status Pesanan (Timeline) ===
    status_now = str(order.get("status", "baru")).strip().lower()
    step_ids = [s[0] for s in STATUS_STEPS]
    current_idx = step_ids.index(status_now) if status_now in step_ids else 0
    riwayat = order.get("riwayat_waktu") or {}
    is_final = current_idx >= len(STATUS_STEPS) - 1

    timeline_rows = []
    for idx, (sid, slabel) in enumerate(STATUS_STEPS):
        is_done = idx < current_idx
        is_active = idx == current_idx
        is_last = idx == len(STATUS_STEPS) - 1

        waktu_step = riwayat.get(sid)
        if not waktu_step:
            waktu_step = jam_masuk if (sid == "baru" and jam_masuk != "-") else "-"

        if is_done:
            lingkaran = ft.Container(
                width=26,
                height=26,
                border_radius=13,
                bgcolor=ORDER_GREEN,
                alignment=ft.Alignment.CENTER,
                content=ft.Icon(ft.Icons.CHECK, size=15, color=CARD_BG),
            )
        elif is_active:
            lingkaran = ft.Container(
                width=26,
                height=26,
                border_radius=13,
                bgcolor=ACTIVE_CIRCLE_BG,
                border=ft.Border.all(2, GOLD_TEXT),
                alignment=ft.Alignment.CENTER,
                content=ft.Container(
                    width=8,
                    height=8,
                    border_radius=4,
                    bgcolor=GOLD_TEXT,
                ),
            )
        else:
            lingkaran = ft.Container(
                width=26,
                height=26,
                border_radius=13,
                bgcolor=PENDING_CIRCLE_BG,
                border=ft.Border.all(1.2, PENDING_CIRCLE_BORDER),
            )

        node_controls = [lingkaran]
        if not is_last:
            node_controls.append(
                ft.Container(
                    width=2,
                    height=28,
                    bgcolor=ORDER_GREEN if is_done else LINE_PENDING,
                )
            )

        kolom_node = ft.Column(
            width=28,
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=node_controls,
        )

        teks_status = ft.Container(
            expand=True,
            height=26,
            alignment=ft.Alignment.CENTER_LEFT,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        slabel,
                        size=13.5,
                        weight=(
                            ft.FontWeight.BOLD
                            if is_active
                            else ft.FontWeight.W_600
                            if is_done
                            else ft.FontWeight.W_500
                        ),
                        color=(
                            GOLD_TEXT
                            if is_active
                            else TEXT_DARK
                            if is_done
                            else "#7E8480"
                        ),
                    ),
                    ft.Text(
                        str(waktu_step),
                        size=11.5,
                        weight=ft.FontWeight.W_600 if is_active else ft.FontWeight.NORMAL,
                        color=GOLD_TEXT if is_active else TEXT_MUTED,
                    ),
                ],
            ),
        )

        timeline_rows.append(
            ft.Row(
                spacing=0,
                vertical_alignment=ft.CrossAxisAlignment.START,
                controls=[kolom_node, ft.Container(width=12), teks_status],
            )
        )

    card_status = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=18),
        content=ft.Column(
            spacing=14,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Text(
                    "Status Pesanan",
                    font_family=FONT_HEADER,
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Column(spacing=0, tight=True, controls=timeline_rows),
            ],
        ),
    )

    # === Footer Sticky ===
    konfirmasi_batal = bool(state.get("detail_confirm_cancel", False))

    if konfirmasi_batal:
        footer_controls = [
            ft.Container(
                bgcolor=CANCEL_CONFIRM_BG,
                border_radius=14,
                padding=ft.Padding.symmetric(horizontal=14, vertical=10),
                content=ft.Column(
                    spacing=2,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            f"Batalkan pesanan #{order.get('id', '-')}?",
                            size=12.5,
                            weight=ft.FontWeight.BOLD,
                            color=DANGER_RED,
                        ),
                        ft.Text(
                            "Pesanan akan dihapus dari daftar antrean.",
                            size=11,
                            color="#7A3430",
                        ),
                    ],
                ),
            ),
            ft.Row(
                spacing=10,
                controls=[
                    ft.Container(
                        expand=True,
                        height=44,
                        border_radius=22,
                        bgcolor=CARD_BG,
                        border=ft.Border.all(1.2, BORDER_LIGHT),
                        alignment=ft.Alignment.CENTER,
                        on_click=callbacks["batal_konfirmasi_hapus"],
                        content=ft.Text(
                            "Kembali",
                            size=13,
                            weight=ft.FontWeight.W_600,
                            color=TEXT_DARK,
                        ),
                    ),
                    ft.Container(
                        expand=True,
                        height=44,
                        border_radius=22,
                        bgcolor=DANGER_RED,
                        alignment=ft.Alignment.CENTER,
                        on_click=callbacks["konfirmasi_batalkan_pesanan"],
                        content=ft.Text(
                            "Ya, Batalkan",
                            size=13,
                            weight=ft.FontWeight.W_600,
                            color=CARD_BG,
                        ),
                    ),
                ],
            ),
        ]
    else:
        btn_ubah = ft.Container(
            height=46,
            border_radius=23,
            bgcolor=BTN_DISABLED_BG if is_final else ORDER_GREEN,
            alignment=ft.Alignment.CENTER,
            on_click=None if is_final else callbacks["ubah_status_detail"],
            content=ft.Row(
                spacing=8,
                tight=True,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(
                        ft.Icons.CHECK_CIRCLE_OUTLINE if is_final else ft.Icons.SWAP_HORIZ,
                        size=18,
                        color=CARD_BG,
                    ),
                    ft.Text(
                        "Pesanan Sudah Diambil" if is_final else "Ubah Status",
                        size=13.5,
                        weight=ft.FontWeight.W_600,
                        color=CARD_BG,
                    ),
                ],
            ),
        )
        footer_controls = [btn_ubah]

        if not is_final:
            footer_controls.append(
                ft.Container(
                    height=44,
                    border_radius=22,
                    bgcolor=CARD_BG,
                    border=ft.Border.all(1.2, DANGER_RED),
                    alignment=ft.Alignment.CENTER,
                    on_click=callbacks["minta_konfirmasi_batal"],
                    content=ft.Row(
                        spacing=7,
                        tight=True,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.CANCEL_OUTLINED,
                                size=18,
                                color=DANGER_RED,
                            ),
                            ft.Text(
                                "Batalkan Pesanan",
                                size=13,
                                weight=ft.FontWeight.W_600,
                                color=DANGER_RED,
                            ),
                        ],
                    ),
                )
            )

    bottom_nav_area.padding = ft.Padding.all(0)
    bottom_nav_area.bgcolor = CARD_BG
    bottom_nav_area.content = ft.Container(
        bgcolor=CARD_BG,
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=14,
            color=ft.Colors.with_opacity(0.08, "#000000"),
            offset=ft.Offset(0, -4),
        ),
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(height=1, bgcolor=BORDER_LIGHT),
                ft.Container(
                    padding=ft.Padding.only(left=20, right=20, top=12, bottom=14),
                    content=ft.Column(
                        spacing=10,
                        tight=True,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=footer_controls,
                    ),
                ),
            ],
        ),
    )

    return [
        ft.Container(height=4),
        card_info,
        card_rincian,
        card_status,
        ft.Container(height=14),
    ]