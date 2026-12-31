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

from datetime import datetime, timedelta
import inspect
import random

QRIS_BADGE_BG = "#F9EBC1"
QRIS_GOLD_DARK = "#8C6518"
QRIS_GOLD_DOT = "#E5C76B"
QRIS_GOLD_LOGO = "#7D5B14"
QRIS_QR_BG = "#FAF8F3"
QRIS_QR_BORDER = "#EAE6DC"
QRIS_COPY_BG = "#EFECE6"
QRIS_TRACK_BG = "#EAE7E0"
QRIS_CANCEL_RED = "#A61C1C"
QRIS_TEXT_SUB = "#4A524C"
QRIS_DURASI_DETIK = 10 * 60


def _tampilkan_toast_qris(info_area: ft.Container, pesan: str, page):
    info_area.visible = True
    info_area.content = ft.Container(
        bgcolor="#EAF2EE",
        border_radius=10,
        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        content=ft.Text(pesan, size=12, color=ORDER_GREEN),
    )
    if page:
        try:
            page.update()
        except Exception:
            pass


def _salin_ke_clipboard(page, teks: str):
    if not page:
        return

    async def _jalan():
        try:
            if hasattr(page, "set_clipboard"):
                res = page.set_clipboard(teks)
                if inspect.isawaitable(res):
                    await res
                return
            if hasattr(ft, "Clipboard"):
                cb = ft.Clipboard()
                if hasattr(page, "services"):
                    page.services.append(cb)
                await cb.set(teks)
        except Exception:
            pass

    try:
        page.run_task(_jalan)
    except Exception:
        pass


def _buat_qr_k5food(kode: str) -> ft.Container:
    grid = 15
    cell = 11
    gap = 2
    step = cell + gap
    total_size = (grid - 1) * step + cell  # 193px
    finder_size = 56
    finder_inner = 24

    def _finder(left: float, top: float) -> ft.Container:
        return ft.Container(
            left=left,
            top=top,
            width=finder_size,
            height=finder_size,
            bgcolor=QRIS_QR_BG,
            border_radius=4,
            border=ft.Border.all(4, ORDER_GREEN),
            alignment=ft.Alignment.CENTER,
            content=ft.Container(
                width=finder_inner,
                height=finder_inner,
                bgcolor=ORDER_GREEN,
                border_radius=2,
            ),
        )

    rng = random.Random(str(kode))
    controls: list[ft.Control] = [
        _finder(0, 0),
        _finder(total_size - finder_size, 0),
        _finder(0, total_size - finder_size),
    ]

    for r in range(grid):
        for c in range(grid):
            # Quiet zone di sekitar 3 corner finder
            if r <= 4 and c <= 4:
                continue
            if r <= 4 and c >= 10:
                continue
            if r >= 10 and c <= 4:
                continue
            # Area kosong bundar di tengah untuk badge K5FooD
            if (r - 7) ** 2 + (c - 7) ** 2 <= 4:
                continue
            if rng.random() < 0.62:
                controls.append(
                    ft.Container(
                        left=c * step,
                        top=r * step,
                        width=cell,
                        height=cell,
                        bgcolor=ORDER_GREEN,
                        border_radius=2,
                    )
                )

    controls.append(
        ft.Container(
            left=0,
            right=0,
            top=0,
            bottom=0,
            alignment=ft.Alignment.CENTER,
            content=ft.Container(
                width=46,
                height=46,
                border_radius=23,
                bgcolor=QRIS_GOLD_LOGO,
                border=ft.Border.all(2, QRIS_QR_BG),
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    "K5FooD",
                    size=9.5,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
            ),
        )
    )

    return ft.Container(
        padding=14,
        bgcolor=QRIS_QR_BG,
        border_radius=18,
        border=ft.Border.all(1, QRIS_QR_BORDER),
        content=ft.Stack(
            width=total_size,
            height=total_size,
            controls=controls,
        ),
    )


def _step_bayar(nomor: str, teks: str) -> ft.Row:
    return ft.Row(
        spacing=12,
        vertical_alignment=ft.CrossAxisAlignment.START,
        controls=[
            ft.Container(
                width=24,
                height=24,
                border_radius=12,
                bgcolor=ORDER_GREEN,
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    nomor,
                    size=11.5,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
            ),
            ft.Text(
                teks,
                expand=True,
                size=12.5,
                color=TEXT_DARK,
            ),
        ],
    )


def _bar_progress_qris(rasio: float) -> ft.Container:
    aktif = max(0, min(100, int(round(rasio * 100))))
    sisa = 100 - aktif
    segmen: list[ft.Control] = []
    if aktif > 0:
        segmen.append(
            ft.Container(
                expand=aktif,
                height=5,
                bgcolor=ORDER_GREEN,
                border_radius=3,
            )
        )
    if sisa > 0:
        segmen.append(
            ft.Container(
                expand=sisa,
                height=5,
                bgcolor=QRIS_TRACK_BG,
            )
        )
    return ft.Container(
        height=5,
        border_radius=3,
        bgcolor=QRIS_TRACK_BG,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Row(spacing=0, controls=segmen),
    )


def build_qris_view(
    state: dict,
    info_area: ft.Container,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    lo = state.get("last_order") or {}
    total_num = lo.get("total", 0)
    total_rp = format_rp(total_num)
    kode = lo.get("kode", "K5F-000000")

    now = datetime.now()
    if state.get("qris_order_kode") != kode or not state.get("qris_deadline"):
        state["qris_order_kode"] = kode
        state["qris_deadline"] = now + timedelta(seconds=QRIS_DURASI_DETIK)

    deadline = state["qris_deadline"]
    sisa_detik = max(0, int((deadline - now).total_seconds()))
    menit, detik = divmod(sisa_detik, 60)
    rasio = sisa_detik / QRIS_DURASI_DETIK
    batas_str = deadline.strftime("%H:%M WIB")

    timer_text = ft.Text(
        f"{menit:02d}:{detik:02d}",
        font_family=FONT_HEADER,
        size=28,
        weight=ft.FontWeight.BOLD,
        color=ORDER_GREEN,
    )
    bar_aktif = ft.Container(
        expand=max(1, sisa_detik),
        height=5,
        bgcolor=ORDER_GREEN,
        border_radius=3,
        visible=sisa_detik > 0,
    )
    bar_sisa = ft.Container(
        expand=max(1, QRIS_DURASI_DETIK - sisa_detik),
        height=5,
        bgcolor=QRIS_TRACK_BG,
        visible=sisa_detik < QRIS_DURASI_DETIK,
    )
    timer_bar = ft.Container(
        height=5,
        border_radius=3,
        bgcolor=QRIS_TRACK_BG,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Row(spacing=0, controls=[bar_aktif, bar_sisa]),
    )
    state["qris_timer_refs"] = {
        "text": timer_text,
        "bar": timer_bar,
        "aktif": bar_aktif,
        "sisa": bar_sisa,
        "durasi": QRIS_DURASI_DETIK,
        "deadline": deadline,
    }

    def _salin_nominal(e):
        _salin_ke_clipboard(e.page, str(int(total_num)))
        _tampilkan_toast_qris(info_area, f"Nominal {total_rp} disalin.", e.page)

    def _salin_kode(e):
        _salin_ke_clipboard(e.page, kode)
        _tampilkan_toast_qris(info_area, f"Kode pesanan {kode} disalin.", e.page)

    def _simpan_qr(e):
        _tampilkan_toast_qris(
            info_area,
            f"Mode demo: QR pesanan {kode} siap disimpan ke galeri.",
            e.page,
        )

    top_bar = ft.Row(
        spacing=14,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_qris"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
            ft.Text(
                "Pembayaran QRIS",
                font_family=FONT_HEADER,
                size=22,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
        ],
    )

    status_pill = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Container(
                bgcolor=QRIS_BADGE_BG,
                border_radius=20,
                padding=ft.Padding.symmetric(horizontal=16, vertical=7),
                content=ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=8,
                            height=8,
                            border_radius=4,
                            bgcolor=QRIS_GOLD_DARK,
                        ),
                        ft.Text(
                            "Menunggu Pembayaran",
                            size=12,
                            weight=ft.FontWeight.W_600,
                            color=TEXT_DARK,
                        ),
                    ],
                ),
            )
        ],
    )

    timer_card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=20, vertical=16),
        content=ft.Column(
            spacing=10,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                    ft.Text(
                        "Selesaikan pembayaran dalam",
                        size=13,
                        color=TEXT_DARK,
                    ),
                    ft.Row(
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.ACCESS_TIME,
                                size=24,
                                color=QRIS_GOLD_DARK,
                            ),
                            timer_text,
                        ],
                    ),
                    timer_bar,
                    ft.Text(
                        f"Batas waktu: {batas_str}",
                        size=12,
                        color=QRIS_TEXT_SUB,
                    ),
                ],
            ),
        )
    qris_card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=24,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=20, vertical=22),
        content=ft.Column(
            spacing=14,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Scan untuk membayar",
                    size=13,
                    color=TEXT_DARK,
                ),
                ft.Row(
                    tight=True,
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            total_rp,
                            font_family=FONT_HEADER,
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Container(
                            bgcolor=QRIS_COPY_BG,
                            border_radius=10,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                            on_click=_salin_nominal,
                            content=ft.Row(
                                tight=True,
                                spacing=5,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text(
                                        "Salin",
                                        size=11.5,
                                        weight=ft.FontWeight.W_600,
                                        color=TEXT_DARK,
                                    ),
                                    ft.Icon(
                                        ft.Icons.CONTENT_COPY_OUTLINED,
                                        size=13.5,
                                        color=QRIS_TEXT_SUB,
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
                _buat_qr_k5food(kode),
                ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            f"Kode Pesanan: {kode}",
                            size=12,
                            color=QRIS_TEXT_SUB,
                        ),
                        ft.Container(
                            padding=ft.Padding.all(2),
                            on_click=_salin_kode,
                            content=ft.Icon(
                                ft.Icons.CONTENT_COPY_OUTLINED,
                                size=15,
                                color=QRIS_TEXT_SUB,
                            ),
                        ),
                    ],
                ),
                ft.Container(
                    height=42,
                    padding=ft.Padding.symmetric(horizontal=22),
                    border_radius=21,
                    bgcolor=CARD_BG,
                    border=ft.Border.all(1.2, ORDER_GREEN),
                    alignment=ft.Alignment.CENTER,
                    on_click=_simpan_qr,
                    content=ft.Row(
                        tight=True,
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.DOWNLOAD_OUTLINED,
                                size=18,
                                color=ORDER_GREEN,
                            ),
                            ft.Text(
                                "Simpan QR",
                                size=13,
                                weight=ft.FontWeight.W_600,
                                color=ORDER_GREEN,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    panduan_section = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Cara Membayar",
                font_family=FONT_HEADER,
                size=19,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=18,
                shadow=soft_shadow(),
                padding=ft.Padding.all(18),
                content=ft.Column(
                    spacing=14,
                    tight=True,
                    controls=[
                        _step_bayar("1", "Buka aplikasi m-banking atau e-wallet kamu"),
                        _step_bayar(
                            "2",
                            "Pilih menu Scan atau QRIS, lalu arahkan ke kode di atas",
                        ),
                        _step_bayar(
                            "3",
                            "Cek nominal, lalu konfirmasi pembayaran",
                        ),
                    ],
                ),
            ),
        ],
    )

    notice_row = ft.Container(
        padding=ft.Padding.only(left=4, right=4, top=2, bottom=10),
        content=ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Icon(
                    ft.Icons.INFO_OUTLINE,
                    size=18,
                    color=QRIS_TEXT_SUB,
                ),
                ft.Text(
                    "Pembayaran terdeteksi otomatis. Jangan tutup halaman ini.",
                    expand=True,
                    size=12,
                    color=QRIS_TEXT_SUB,
                ),
            ],
        ),
    )

    detail_bottom_area.bgcolor = CARD_BG
    detail_bottom_area.padding = ft.Padding.only(left=20, right=20, top=14, bottom=16)
    detail_bottom_area.content = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Container(
                height=48,
                border_radius=24,
                bgcolor=ORDER_GREEN,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["konfirmasi_qris_selesai"],
                content=ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=8,
                            height=8,
                            border_radius=4,
                            bgcolor=QRIS_GOLD_DOT,
                        ),
                        ft.Text(
                            "Saya Sudah Bayar",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                    ],
                ),
            ),
            ft.Container(
                alignment=ft.Alignment.CENTER,
                padding=ft.Padding.symmetric(vertical=4),
                on_click=callbacks.get("batal_qris") or callbacks["tutup_qris"],
                content=ft.Text(
                    "Batalkan Pesanan",
                    size=13,
                    weight=ft.FontWeight.W_600,
                    color=QRIS_CANCEL_RED,
                ),
            ),
        ],
    )

    return [
        top_bar,
        status_pill,
        info_area,
        timer_card,
        qris_card,
        panduan_section,
        notice_row,
    ]

EWALLET_DURASI_DETIK = 10 * 60
EWALLET_TRACK_BG = "#E8D9A8"
EWALLET_BADGE_TEXT = "#7A5610"
EWALLET_SELECTED_BG = "#EAF2EE"
EWALLET_IDLE_BORDER = "#E8E5DE"
EWALLET_RADIO_BORDER = "#C8C5BE"
EWALLET_DEMO_BG = "#FDF6E3"
EWALLET_DEMO_BORDER = "#E8D49E"
EWALLET_HINT_MUTED = "#8E8B82"

EWALLET_PROVIDERS = [
    {
        "id": "gopay",
        "nama": "GoPay",
        "logo": "logo/gopay.svg",
        "aksen": "#00AED6",
    },
    {
        "id": "ovo",
        "nama": "OVO",
        "logo": "logo/ovo.svg",
        "aksen": "#4C3494",
    },
    {
        "id": "dana",
        "nama": "DANA",
        "logo": "logo/dana.svg",
        "aksen": "#118EEA",
    },
    {
        "id": "shopeepay",
        "nama": "ShopeePay",
        "logo": "logo/shopee-pay.svg",
        "aksen": "#EE4D2D",
    },
]

_IMG_FIT_CONTAIN = (
    ft.BoxFit.CONTAIN
    if hasattr(ft, "BoxFit")
    else (ft.ImageFit.CONTAIN if hasattr(ft, "ImageFit") else None)
)


def _logo_ewallet(src: str, size: int = 28) -> ft.Image:
    kwargs = {"src": src, "width": size, "height": size}
    if _IMG_FIT_CONTAIN is not None:
        kwargs["fit"] = _IMG_FIT_CONTAIN
    return ft.Image(**kwargs)


def _buat_timer_refs_ewallet(
    state: dict,
    deadline: datetime,
    size: float = 16,
    track_color: str = EWALLET_TRACK_BG,
) -> tuple[ft.Text, ft.Container]:
    sisa_detik = max(0, int((deadline - datetime.now()).total_seconds()))
    menit, detik = divmod(sisa_detik, 60)

    timer_text = ft.Text(
        f"{menit:02d}:{detik:02d}",
        size=size,
        weight=ft.FontWeight.BOLD,
        color=ORDER_GREEN,
    )
    bar_aktif = ft.Container(
        expand=max(1, sisa_detik),
        height=4,
        bgcolor=ORDER_GREEN,
        visible=sisa_detik > 0,
    )
    bar_sisa = ft.Container(
        expand=max(1, EWALLET_DURASI_DETIK - sisa_detik),
        height=4,
        bgcolor=track_color,
        visible=sisa_detik < EWALLET_DURASI_DETIK,
    )
    timer_bar = ft.Container(
        height=4,
        bgcolor=track_color,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Row(spacing=0, controls=[bar_aktif, bar_sisa]),
    )
    state["ewallet_timer_refs"] = {
        "text": timer_text,
        "bar": timer_bar,
        "aktif": bar_aktif,
        "sisa": bar_sisa,
        "durasi": EWALLET_DURASI_DETIK,
        "deadline": deadline,
    }
    return timer_text, timer_bar


def _buat_tile_ewallet(provider: dict, aktif: bool, on_pilih) -> ft.Container:
    indikator = (
        ft.Icon(ft.Icons.CHECK_CIRCLE, size=22, color=ORDER_GREEN)
        if aktif
        else ft.Container(
            width=20,
            height=20,
            border_radius=10,
            border=ft.Border.all(1.5, EWALLET_RADIO_BORDER),
        )
    )

    return ft.Container(
        expand=True,
        height=58,
        border_radius=16,
        bgcolor=EWALLET_SELECTED_BG if aktif else CARD_BG,
        border=ft.Border.all(
            1.5 if aktif else 1,
            ORDER_GREEN if aktif else EWALLET_IDLE_BORDER,
        ),
        shadow=None if aktif else soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=10, vertical=8),
        on_click=lambda e, pid=provider["id"]: on_pilih(pid),
        content=ft.Row(
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=30,
                    height=30,
                    border_radius=15,
                    bgcolor=CARD_BG,
                    alignment=ft.Alignment.CENTER,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=_logo_ewallet(provider["logo"], size=26),
                ),
                ft.Text(
                    provider["nama"],
                    expand=True,
                    size=12.5,
                    no_wrap=True,
                    overflow=ft.TextOverflow.ELLIPSIS,
                    weight=ft.FontWeight.BOLD if aktif else ft.FontWeight.W_600,
                    color=ORDER_GREEN if aktif else TEXT_DARK,
                ),
                indikator,
            ],
        ),
    )


def _ambil_provider_ewallet(provider_id: str) -> dict:
    return next(
        (p for p in EWALLET_PROVIDERS if p["id"] == provider_id),
        EWALLET_PROVIDERS[0],
    )


def build_ewallet_view(
    state: dict,
    info_area: ft.Container,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    lo = state.get("last_order") or {}
    total_num = lo.get("total", 0)
    total_rp = format_rp(total_num)
    kode = lo.get("kode", "K5F-000000")

    provider_id = state.get("ewallet_provider", "gopay")
    provider_aktif = _ambil_provider_ewallet(provider_id)
    provider_nama = provider_aktif["nama"]

    if "_ewallet_hp_field" not in state:
        def _on_hp_change(e):
            state["ewallet_hp"] = e.control.value or ""

        state["_ewallet_hp_field"] = ft.TextField(
            hint_text="08xxxxxxxxxx",
            value=state.get("profile_hp", "08123456789"),
            border=ft.InputBorder.NONE,
            dense=True,
            keyboard_type=ft.KeyboardType.PHONE,
            text_size=14,
            content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
            hint_style=ft.TextStyle(color=EWALLET_HINT_MUTED, size=14),
            text_style=ft.TextStyle(color=TEXT_DARK, size=14),
            on_change=_on_hp_change,
        )

    hp_field = state["_ewallet_hp_field"]
    now = datetime.now()
    if state.get("ewallet_order_kode") != kode or not state.get("ewallet_deadline"):
        state["ewallet_order_kode"] = kode
        state["ewallet_deadline"] = now + timedelta(seconds=EWALLET_DURASI_DETIK)
        default_hp = state.get("profile_hp", "08123456789")
        state["ewallet_hp"] = default_hp
        hp_field.value = default_hp

    timer_text, timer_bar = _buat_timer_refs_ewallet(
        state,
        state["ewallet_deadline"],
        size=16,
        track_color=EWALLET_TRACK_BG,
    )

    def _salin_nominal(e):
        _salin_ke_clipboard(e.page, str(int(total_num)))
        _tampilkan_toast_qris(info_area, f"Nominal {total_rp} disalin.", e.page)

    def _salin_kode(e):
        _salin_ke_clipboard(e.page, kode)
        _tampilkan_toast_qris(info_area, f"Kode pesanan {kode} disalin.", e.page)

    top_bar = ft.Row(
        spacing=14,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_ewallet"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
            ft.Text(
                "Pembayaran E-Wallet",
                font_family=FONT_HEADER,
                size=21,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
        ],
    )

    status_timer_banner = ft.Container(
        bgcolor=QRIS_BADGE_BG,
        border_radius=18,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    padding=ft.Padding.only(left=16, right=16, top=12, bottom=12),
                    content=ft.Column(
                        spacing=8,
                        tight=True,
                        controls=[
                            ft.Row(
                                spacing=8,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Container(
                                        width=8,
                                        height=8,
                                        border_radius=4,
                                        bgcolor=QRIS_GOLD_DARK,
                                    ),
                                    ft.Text(
                                        "Menunggu Pembayaran",
                                        size=12.5,
                                        weight=ft.FontWeight.BOLD,
                                        color=EWALLET_BADGE_TEXT,
                                    ),
                                ],
                            ),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Row(
                                        tight=True,
                                        spacing=8,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Icon(
                                                ft.Icons.ACCESS_TIME,
                                                size=17,
                                                color=QRIS_GOLD_DARK,
                                            ),
                                            ft.Text(
                                                "Selesaikan dalam",
                                                size=12.5,
                                                color=QRIS_TEXT_SUB,
                                            ),
                                        ],
                                    ),
                                    timer_text,
                                ],
                            ),
                        ],
                    ),
                ),
                timer_bar,
            ],
        ),
    )

    total_card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=22,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=20, vertical=18),
        content=ft.Column(
            spacing=14,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Column(
                    spacing=4,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Total pembayaran",
                            size=12.5,
                            color=QRIS_TEXT_SUB,
                        ),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    total_rp,
                                    font_family=FONT_HEADER,
                                    size=27,
                                    weight=ft.FontWeight.BOLD,
                                    color=ORDER_GREEN,
                                ),
                                ft.Container(
                                    bgcolor=QRIS_COPY_BG,
                                    border_radius=12,
                                    padding=ft.Padding.symmetric(
                                        horizontal=12, vertical=6
                                    ),
                                    on_click=_salin_nominal,
                                    content=ft.Row(
                                        tight=True,
                                        spacing=6,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Icon(
                                                ft.Icons.CONTENT_COPY_OUTLINED,
                                                size=14,
                                                color=QRIS_TEXT_SUB,
                                            ),
                                            ft.Text(
                                                "Salin",
                                                size=12,
                                                weight=ft.FontWeight.W_600,
                                                color=TEXT_DARK,
                                            ),
                                        ],
                                    ),
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Container(height=1, bgcolor=QRIS_QR_BORDER),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            tight=True,
                            spacing=0,
                            controls=[
                                ft.Text(
                                    "Kode Pesanan: ",
                                    size=12.5,
                                    color=QRIS_TEXT_SUB,
                                ),
                                ft.Text(
                                    kode,
                                    size=12.5,
                                    weight=ft.FontWeight.BOLD,
                                    color=TEXT_DARK,
                                ),
                            ],
                        ),
                        ft.Container(
                            padding=ft.Padding.all(4),
                            on_click=_salin_kode,
                            content=ft.Icon(
                                ft.Icons.CONTENT_COPY_OUTLINED,
                                size=17,
                                color=QRIS_TEXT_SUB,
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    on_pilih = callbacks["pilih_ewallet_provider"]
    pilih_section = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Pilih E-Wallet",
                size=13.5,
                weight=ft.FontWeight.BOLD,
                color=TEXT_DARK,
            ),
            ft.Row(
                spacing=12,
                controls=[
                    _buat_tile_ewallet(
                        EWALLET_PROVIDERS[0],
                        provider_id == EWALLET_PROVIDERS[0]["id"],
                        on_pilih,
                    ),
                    _buat_tile_ewallet(
                        EWALLET_PROVIDERS[1],
                        provider_id == EWALLET_PROVIDERS[1]["id"],
                        on_pilih,
                    ),
                ],
            ),
            ft.Row(
                spacing=12,
                controls=[
                    _buat_tile_ewallet(
                        EWALLET_PROVIDERS[2],
                        provider_id == EWALLET_PROVIDERS[2]["id"],
                        on_pilih,
                    ),
                    _buat_tile_ewallet(
                        EWALLET_PROVIDERS[3],
                        provider_id == EWALLET_PROVIDERS[3]["id"],
                        on_pilih,
                    ),
                ],
            ),
        ],
    )

    hp_section = ft.Column(
        spacing=6,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                f"Nomor HP terdaftar di {provider_nama}",
                size=12.5,
                color=QRIS_TEXT_SUB,
            ),
            ft.Container(
                height=50,
                bgcolor=CARD_BG,
                border_radius=16,
                border=ft.Border.all(1, QRIS_QR_BORDER),
                padding=ft.Padding.symmetric(horizontal=14),
                alignment=ft.Alignment.CENTER,
                content=ft.Row(
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.SMARTPHONE,
                            size=19,
                            color=QRIS_TEXT_SUB,
                        ),
                        ft.Container(expand=True, content=hp_field),
                    ],
                ),
            ),
            ft.Text(
                "Notifikasi pembayaran dikirim ke nomor ini.",
                size=11.5,
                color=QRIS_TEXT_SUB,
            ),
        ],
    )

    panduan_section = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Cara Membayar",
                font_family=FONT_HEADER,
                size=19,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=18,
                shadow=soft_shadow(),
                padding=ft.Padding.all(18),
                content=ft.Column(
                    spacing=14,
                    tight=True,
                    controls=[
                        _step_bayar(
                            "1",
                            f"Pastikan nomor HP terdaftar di {provider_nama} dan saldo mencukupi",
                        ),
                        _step_bayar(
                            "2",
                            f"Buka notifikasi permintaan pembayaran di aplikasi {provider_nama}",
                        ),
                        _step_bayar(
                            "3",
                            f"Cek nominal, masukkan PIN {provider_nama}, lalu kembali ke sini",
                        ),
                    ],
                ),
            ),
        ],
    )

    notice_row = ft.Container(
        padding=ft.Padding.only(left=4, right=4, top=2, bottom=10),
        content=ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Icon(
                    ft.Icons.INFO_OUTLINE,
                    size=18,
                    color=QRIS_TEXT_SUB,
                ),
                ft.Text(
                    "Pembayaran terdeteksi otomatis. Jangan tutup halaman ini.",
                    expand=True,
                    size=12,
                    color=QRIS_TEXT_SUB,
                ),
            ],
        ),
    )

    detail_bottom_area.bgcolor = CARD_BG
    detail_bottom_area.padding = ft.Padding.only(left=20, right=20, top=14, bottom=16)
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
                on_click=callbacks["mulai_bayar_ewallet"],
                content=ft.Row(
                    tight=True,
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.ACCOUNT_BALANCE_WALLET_OUTLINED,
                            size=19,
                            color=QRIS_GOLD_DOT,
                        ),
                        ft.Text(
                            f"Bayar dengan {provider_nama}",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                        ft.Container(
                            width=7,
                            height=7,
                            border_radius=4,
                            bgcolor=QRIS_GOLD_DOT,
                        ),
                    ],
                ),
            ),
            ft.Container(
                alignment=ft.Alignment.CENTER,
                padding=ft.Padding.symmetric(vertical=4),
                on_click=callbacks["tutup_ewallet"],
                content=ft.Text(
                    "Batalkan Pesanan",
                    size=13,
                    weight=ft.FontWeight.W_600,
                    color=QRIS_CANCEL_RED,
                ),
            ),
        ],
    )

    return [
        top_bar,
        status_timer_banner,
        info_area,
        total_card,
        pilih_section,
        hp_section,
        panduan_section,
        notice_row,
    ]


def build_ewallet_loading_view(
    state: dict,
    info_area: ft.Container,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    lo = state.get("last_order") or {}
    total_rp = format_rp(lo.get("total", 0))
    kode = lo.get("kode", "K5F-000000")
    hp_display = (state.get("ewallet_hp") or state.get("profile_hp") or "-").strip()

    provider_aktif = _ambil_provider_ewallet(state.get("ewallet_provider", "gopay"))
    provider_nama = provider_aktif["nama"]

    if not state.get("ewallet_deadline"):
        state["ewallet_deadline"] = datetime.now() + timedelta(
            seconds=EWALLET_DURASI_DETIK
        )

    timer_text, timer_bar = _buat_timer_refs_ewallet(
        state,
        state["ewallet_deadline"],
        size=14,
        track_color=QRIS_TRACK_BG,
    )

    top_bar = ft.Row(
        spacing=14,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_ewallet_loading"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
            ft.Text(
                "Memproses Pembayaran",
                font_family=FONT_HEADER,
                size=20,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
        ],
    )

    loading_card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=24,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=22, vertical=28),
        content=ft.Column(
            spacing=14,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Stack(
                    width=88,
                    height=88,
                    alignment=ft.Alignment.CENTER,
                    controls=[
                        ft.ProgressRing(
                            width=88,
                            height=88,
                            stroke_width=4,
                            color=ORDER_GREEN,
                            bgcolor=QRIS_TRACK_BG,
                        ),
                        ft.Container(
                            width=64,
                            height=64,
                            border_radius=32,
                            bgcolor=CARD_BG,
                            shadow=soft_shadow(),
                            alignment=ft.Alignment.CENTER,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            content=_logo_ewallet(provider_aktif["logo"], size=36),
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=QRIS_BADGE_BG,
                    border_radius=20,
                    padding=ft.Padding.symmetric(horizontal=14, vertical=6),
                    content=ft.Row(
                        tight=True,
                        spacing=7,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                width=7,
                                height=7,
                                border_radius=4,
                                bgcolor=QRIS_GOLD_DARK,
                            ),
                            ft.Text(
                                "Menunggu Konfirmasi",
                                size=11.5,
                                weight=ft.FontWeight.W_600,
                                color=EWALLET_BADGE_TEXT,
                            ),
                        ],
                    ),
                ),
                ft.Text(
                    f"Konfirmasi di {provider_nama}",
                    font_family=FONT_HEADER,
                    size=21,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    f"Permintaan pembayaran sudah dikirim ke {hp_display}. "
                    f"Buka aplikasi {provider_nama} untuk menyelesaikan transaksi.",
                    size=12.5,
                    color=QRIS_TEXT_SUB,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(
                    bgcolor=QRIS_QR_BG,
                    border_radius=16,
                    border=ft.Border.all(1, QRIS_QR_BORDER),
                    padding=ft.Padding.symmetric(horizontal=16, vertical=14),
                    content=ft.Column(
                        spacing=10,
                        tight=True,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        "Total Tagihan",
                                        size=12,
                                        color=QRIS_TEXT_SUB,
                                    ),
                                    ft.Text(
                                        total_rp,
                                        size=13.5,
                                        weight=ft.FontWeight.BOLD,
                                        color=ORDER_GREEN,
                                    ),
                                ],
                            ),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        "Kode Pesanan",
                                        size=12,
                                        color=QRIS_TEXT_SUB,
                                    ),
                                    ft.Text(
                                        kode,
                                        size=12.5,
                                        weight=ft.FontWeight.W_600,
                                        color=TEXT_DARK,
                                    ),
                                ],
                            ),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        "Sisa Waktu",
                                        size=12,
                                        color=QRIS_TEXT_SUB,
                                    ),
                                    timer_text,
                                ],
                            ),
                            ft.Container(
                                border_radius=3,
                                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                content=timer_bar,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    helper_card = ft.Container(
        bgcolor=EWALLET_DEMO_BG,
        border_radius=18,
        border=ft.Border.all(1, EWALLET_DEMO_BORDER),
        padding=ft.Padding.all(16),
        content=ft.Column(
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.TUNE, size=17, color=QRIS_GOLD_DARK),
                        ft.Text(
                            "Helper Simulasi (Demo)",
                            size=12.5,
                            weight=ft.FontWeight.BOLD,
                            color=EWALLET_BADGE_TEXT,
                        ),
                    ],
                ),
                ft.Row(
                    spacing=10,
                    controls=[
                        ft.Container(
                            expand=True,
                            height=44,
                            border_radius=22,
                            bgcolor=ORDER_GREEN,
                            alignment=ft.Alignment.CENTER,
                            on_click=callbacks["ewallet_simulasi_berhasil"],
                            content=ft.Row(
                                tight=True,
                                spacing=6,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(ft.Icons.CHECK, size=17, color=CARD_BG),
                                    ft.Text(
                                        "Berhasil",
                                        size=13,
                                        weight=ft.FontWeight.BOLD,
                                        color=CARD_BG,
                                    ),
                                ],
                            ),
                        ),
                        ft.Container(
                            expand=True,
                            height=44,
                            border_radius=22,
                            bgcolor=CARD_BG,
                            border=ft.Border.all(1.3, QRIS_CANCEL_RED),
                            alignment=ft.Alignment.CENTER,
                            on_click=callbacks["ewallet_simulasi_gagal"],
                            content=ft.Row(
                                tight=True,
                                spacing=6,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.CLOSE,
                                        size=17,
                                        color=QRIS_CANCEL_RED,
                                    ),
                                    ft.Text(
                                        "Gagal",
                                        size=13,
                                        weight=ft.FontWeight.BOLD,
                                        color=QRIS_CANCEL_RED,
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    detail_bottom_area.bgcolor = CARD_BG
    detail_bottom_area.padding = ft.Padding.only(left=20, right=20, top=14, bottom=16)
    detail_bottom_area.content = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Container(
                height=46,
                border_radius=23,
                bgcolor=CARD_BG,
                border=ft.Border.all(1.2, ORDER_GREEN),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_ewallet_loading"],
                content=ft.Text(
                    "Kembali / Ganti E-Wallet",
                    size=13.5,
                    weight=ft.FontWeight.W_600,
                    color=ORDER_GREEN,
                ),
            ),
            ft.Container(
                alignment=ft.Alignment.CENTER,
                padding=ft.Padding.symmetric(vertical=4),
                on_click=callbacks["tutup_ewallet"],
                content=ft.Text(
                    "Batalkan Pesanan",
                    size=13,
                    weight=ft.FontWeight.W_600,
                    color=QRIS_CANCEL_RED,
                ),
            ),
        ],
    )

    return [
        top_bar,
        info_area,
        loading_card,
        helper_card,
    ]

TRANSFER_DURASI_DETIK = 30 * 60
TRANSFER_BADGE_BG = "#EAF2EE"

TRANSFER_BANKS = [
    {
        "id": "bca",
        "nama": "BCA",
        "nama_lengkap": "Bank BCA",
        "logo": "logo/bca.svg",
        "prefix": "880100",
        "app": "BCA mobile / myBCA",
    },
    {
        "id": "mandiri",
        "nama": "Mandiri",
        "nama_lengkap": "Bank Mandiri",
        "logo": "logo/mandiri.svg",
        "prefix": "895080",
        "app": "Livin' by Mandiri",
    },
    {
        "id": "bni",
        "nama": "BNI",
        "nama_lengkap": "Bank BNI",
        "logo": "logo/bni.svg",
        "prefix": "988100",
        "app": "BNI Mobile Banking",
    },
    {
        "id": "bri",
        "nama": "BRI",
        "nama_lengkap": "Bank BRI",
        "logo": "logo/bri.svg",
        "prefix": "128080",
        "app": "BRImo",
    },
]


def _ambil_bank_transfer(bank_id: str) -> dict:
    return next(
        (b for b in TRANSFER_BANKS if b["id"] == bank_id),
        TRANSFER_BANKS[0],
    )


def _logo_bank(src: str, width: int = 34, height: int = 24) -> ft.Image:
    kwargs = {"src": src, "width": width, "height": height}
    if _IMG_FIT_CONTAIN is not None:
        kwargs["fit"] = _IMG_FIT_CONTAIN
    return ft.Image(**kwargs)


def _buat_nomor_va(bank: dict, kode: str, hp: str) -> tuple[str, str]:
    digit_kode = "".join(ch for ch in str(kode) if ch.isdigit())
    digit_hp = "".join(ch for ch in str(hp) if ch.isdigit())
    ekor_hp = digit_hp[-4:] if len(digit_hp) >= 4 else "1234"
    ekor_kode = (digit_kode or "000000")[-6:].zfill(6)
    raw = f"{bank['prefix']}{ekor_hp}{ekor_kode}"
    tampil = " ".join(raw[i : i + 4] for i in range(0, len(raw), 4))
    return raw, tampil


def _buat_timer_refs_transfer(
    state: dict,
    deadline: datetime,
    size: float = 16,
    track_color: str = EWALLET_TRACK_BG,
) -> tuple[ft.Text, ft.Container]:
    sisa_detik = max(0, int((deadline - datetime.now()).total_seconds()))
    menit, detik = divmod(sisa_detik, 60)

    timer_text = ft.Text(
        f"{menit:02d}:{detik:02d}",
        size=size,
        weight=ft.FontWeight.BOLD,
        color=ORDER_GREEN,
    )
    bar_aktif = ft.Container(
        expand=max(1, sisa_detik),
        height=4,
        bgcolor=ORDER_GREEN,
        visible=sisa_detik > 0,
    )
    bar_sisa = ft.Container(
        expand=max(1, TRANSFER_DURASI_DETIK - sisa_detik),
        height=4,
        bgcolor=track_color,
        visible=sisa_detik < TRANSFER_DURASI_DETIK,
    )
    timer_bar = ft.Container(
        height=4,
        bgcolor=track_color,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Row(spacing=0, controls=[bar_aktif, bar_sisa]),
    )
    state["transfer_timer_refs"] = {
        "text": timer_text,
        "bar": timer_bar,
        "aktif": bar_aktif,
        "sisa": bar_sisa,
        "durasi": TRANSFER_DURASI_DETIK,
        "deadline": deadline,
    }
    return timer_text, timer_bar


def _buat_tile_bank(bank: dict, aktif: bool, on_pilih) -> ft.Container:
    indikator = (
        ft.Icon(ft.Icons.CHECK_CIRCLE, size=22, color=ORDER_GREEN)
        if aktif
        else ft.Container(
            width=20,
            height=20,
            border_radius=10,
            border=ft.Border.all(1.5, EWALLET_RADIO_BORDER),
        )
    )

    return ft.Container(
        expand=True,
        height=58,
        border_radius=16,
        bgcolor=EWALLET_SELECTED_BG if aktif else CARD_BG,
        border=ft.Border.all(
            1.5 if aktif else 1,
            ORDER_GREEN if aktif else EWALLET_IDLE_BORDER,
        ),
        shadow=None if aktif else soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=10, vertical=8),
        on_click=lambda e, bid=bank["id"]: on_pilih(bid),
        content=ft.Row(
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=42,
                    height=30,
                    border_radius=8,
                    bgcolor=CARD_BG,
                    border=ft.Border.all(1, EWALLET_IDLE_BORDER),
                    padding=ft.Padding.symmetric(horizontal=4, vertical=3),
                    alignment=ft.Alignment.CENTER,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=_logo_bank(bank["logo"], width=34, height=24),
                ),
                ft.Text(
                    bank["nama"],
                    expand=True,
                    size=13,
                    no_wrap=True,
                    overflow=ft.TextOverflow.ELLIPSIS,
                    weight=ft.FontWeight.BOLD if aktif else ft.FontWeight.W_600,
                    color=ORDER_GREEN if aktif else TEXT_DARK,
                ),
                indikator,
            ],
        ),
    )


def build_transfer_view(
    state: dict,
    info_area: ft.Container,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    lo = state.get("last_order") or {}
    total_num = lo.get("total", 0)
    total_rp = format_rp(total_num)
    kode = lo.get("kode", "K5F-000000")
    hp = state.get("profile_hp", "08123456789")

    bank_id = state.get("transfer_bank", "bca")
    bank_aktif = _ambil_bank_transfer(bank_id)
    va_raw, va_tampil = _buat_nomor_va(bank_aktif, kode, hp)

    now = datetime.now()
    if state.get("transfer_order_kode") != kode or not state.get("transfer_deadline"):
        state["transfer_order_kode"] = kode
        state["transfer_deadline"] = now + timedelta(seconds=TRANSFER_DURASI_DETIK)

    deadline = state["transfer_deadline"]
    batas_str = deadline.strftime("%H:%M WIB")
    timer_text, timer_bar = _buat_timer_refs_transfer(
        state,
        deadline,
        size=16,
        track_color=EWALLET_TRACK_BG,
    )

    def _salin_va(e):
        _salin_ke_clipboard(e.page, va_raw)
        _tampilkan_toast_qris(
            info_area,
            f"Nomor VA {bank_aktif['nama']} disalin.",
            e.page,
        )

    def _salin_nominal(e):
        _salin_ke_clipboard(e.page, str(int(total_num)))
        _tampilkan_toast_qris(info_area, f"Nominal {total_rp} disalin.", e.page)

    def _salin_kode(e):
        _salin_ke_clipboard(e.page, kode)
        _tampilkan_toast_qris(info_area, f"Kode pesanan {kode} disalin.", e.page)

    top_bar = ft.Row(
        spacing=14,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_transfer"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
            ft.Text(
                "Transfer Bank",
                font_family=FONT_HEADER,
                size=21,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
        ],
    )

    status_timer_banner = ft.Container(
        bgcolor=QRIS_BADGE_BG,
        border_radius=18,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    padding=ft.Padding.only(left=16, right=16, top=12, bottom=12),
                    content=ft.Column(
                        spacing=8,
                        tight=True,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Row(
                                        tight=True,
                                        spacing=8,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Container(
                                                width=8,
                                                height=8,
                                                border_radius=4,
                                                bgcolor=QRIS_GOLD_DARK,
                                            ),
                                            ft.Text(
                                                "Menunggu Transfer",
                                                size=12.5,
                                                weight=ft.FontWeight.BOLD,
                                                color=EWALLET_BADGE_TEXT,
                                            ),
                                        ],
                                    ),
                                    ft.Text(
                                        f"s/d {batas_str}",
                                        size=11.5,
                                        color=QRIS_TEXT_SUB,
                                    ),
                                ],
                            ),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Row(
                                        tight=True,
                                        spacing=8,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Icon(
                                                ft.Icons.ACCESS_TIME,
                                                size=17,
                                                color=QRIS_GOLD_DARK,
                                            ),
                                            ft.Text(
                                                "Selesaikan dalam",
                                                size=12.5,
                                                color=QRIS_TEXT_SUB,
                                            ),
                                        ],
                                    ),
                                    timer_text,
                                ],
                            ),
                        ],
                    ),
                ),
                timer_bar,
            ],
        ),
    )

    on_pilih = callbacks["pilih_transfer_bank"]
    pilih_bank_section = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Pilih Bank Tujuan",
                size=13.5,
                weight=ft.FontWeight.BOLD,
                color=TEXT_DARK,
            ),
            ft.Row(
                spacing=12,
                controls=[
                    _buat_tile_bank(
                        TRANSFER_BANKS[0],
                        bank_id == TRANSFER_BANKS[0]["id"],
                        on_pilih,
                    ),
                    _buat_tile_bank(
                        TRANSFER_BANKS[1],
                        bank_id == TRANSFER_BANKS[1]["id"],
                        on_pilih,
                    ),
                ],
            ),
            ft.Row(
                spacing=12,
                controls=[
                    _buat_tile_bank(
                        TRANSFER_BANKS[2],
                        bank_id == TRANSFER_BANKS[2]["id"],
                        on_pilih,
                    ),
                    _buat_tile_bank(
                        TRANSFER_BANKS[3],
                        bank_id == TRANSFER_BANKS[3]["id"],
                        on_pilih,
                    ),
                ],
            ),
        ],
    )

    va_card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=22,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=20, vertical=18),
        content=ft.Column(
            spacing=14,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            tight=True,
                            spacing=10,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    width=48,
                                    height=32,
                                    border_radius=8,
                                    bgcolor=CARD_BG,
                                    border=ft.Border.all(1, QRIS_QR_BORDER),
                                    padding=ft.Padding.symmetric(
                                        horizontal=5, vertical=4
                                    ),
                                    alignment=ft.Alignment.CENTER,
                                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                    content=_logo_bank(
                                        bank_aktif["logo"], width=38, height=24
                                    ),
                                ),
                                ft.Column(
                                    spacing=1,
                                    tight=True,
                                    controls=[
                                        ft.Text(
                                            bank_aktif["nama_lengkap"],
                                            size=13.5,
                                            weight=ft.FontWeight.BOLD,
                                            color=TEXT_DARK,
                                        ),
                                        ft.Text(
                                            "Virtual Account",
                                            size=11.5,
                                            color=QRIS_TEXT_SUB,
                                        ),
                                    ],
                                ),
                            ],
                        ),
                        ft.Container(
                            bgcolor=TRANSFER_BADGE_BG,
                            border_radius=10,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=4),
                            content=ft.Text(
                                "Otomatis",
                                size=10.5,
                                weight=ft.FontWeight.W_600,
                                color=ORDER_GREEN,
                            ),
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=QRIS_QR_BG,
                    border_radius=14,
                    border=ft.Border.all(1, QRIS_QR_BORDER),
                    padding=ft.Padding.symmetric(horizontal=14, vertical=12),
                    content=ft.Column(
                        spacing=6,
                        tight=True,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=[
                            ft.Text(
                                "Nomor Virtual Account",
                                size=11.5,
                                color=QRIS_TEXT_SUB,
                            ),
                            ft.Row(
                                spacing=8,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text(
                                        va_tampil,
                                        expand=True,
                                        size=17.5,
                                        no_wrap=True,
                                        overflow=ft.TextOverflow.ELLIPSIS,
                                        weight=ft.FontWeight.BOLD,
                                        color=ORDER_GREEN,
                                    ),
                                    ft.Container(
                                        bgcolor=QRIS_COPY_BG,
                                        border_radius=10,
                                        padding=ft.Padding.symmetric(
                                            horizontal=10, vertical=6
                                        ),
                                        on_click=_salin_va,
                                        content=ft.Row(
                                            tight=True,
                                            spacing=5,
                                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                            controls=[
                                                ft.Icon(
                                                    ft.Icons.CONTENT_COPY_OUTLINED,
                                                    size=13.5,
                                                    color=QRIS_TEXT_SUB,
                                                ),
                                                ft.Text(
                                                    "Salin",
                                                    size=11.5,
                                                    weight=ft.FontWeight.W_600,
                                                    color=TEXT_DARK,
                                                ),
                                            ],
                                        ),
                                    ),
                                ],
                            ),
                            ft.Text(
                                "Atas Nama: K5FooD Official",
                                size=11.5,
                                color=QRIS_TEXT_SUB,
                            ),
                        ],
                    ),
                ),
                ft.Column(
                    spacing=4,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Total pembayaran",
                            size=12.5,
                            color=QRIS_TEXT_SUB,
                        ),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    total_rp,
                                    font_family=FONT_HEADER,
                                    size=26,
                                    weight=ft.FontWeight.BOLD,
                                    color=ORDER_GREEN,
                                ),
                                ft.Container(
                                    bgcolor=QRIS_COPY_BG,
                                    border_radius=12,
                                    padding=ft.Padding.symmetric(
                                        horizontal=12, vertical=6
                                    ),
                                    on_click=_salin_nominal,
                                    content=ft.Row(
                                        tight=True,
                                        spacing=6,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Icon(
                                                ft.Icons.CONTENT_COPY_OUTLINED,
                                                size=14,
                                                color=QRIS_TEXT_SUB,
                                            ),
                                            ft.Text(
                                                "Salin",
                                                size=12,
                                                weight=ft.FontWeight.W_600,
                                                color=TEXT_DARK,
                                            ),
                                        ],
                                    ),
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Container(height=1, bgcolor=QRIS_QR_BORDER),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            tight=True,
                            spacing=0,
                            controls=[
                                ft.Text(
                                    "Kode Pesanan: ",
                                    size=12.5,
                                    color=QRIS_TEXT_SUB,
                                ),
                                ft.Text(
                                    kode,
                                    size=12.5,
                                    weight=ft.FontWeight.BOLD,
                                    color=TEXT_DARK,
                                ),
                            ],
                        ),
                        ft.Container(
                            padding=ft.Padding.all(4),
                            on_click=_salin_kode,
                            content=ft.Icon(
                                ft.Icons.CONTENT_COPY_OUTLINED,
                                size=17,
                                color=QRIS_TEXT_SUB,
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    panduan_section = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Cara Membayar",
                font_family=FONT_HEADER,
                size=19,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=18,
                shadow=soft_shadow(),
                padding=ft.Padding.all(18),
                content=ft.Column(
                    spacing=14,
                    tight=True,
                    controls=[
                        _step_bayar(
                            "1",
                            f"Buka aplikasi {bank_aktif['app']} atau ATM {bank_aktif['nama']} terdekat",
                        ),
                        _step_bayar(
                            "2",
                            "Pilih menu Transfer → Virtual Account, lalu masukkan nomor VA di atas",
                        ),
                        _step_bayar(
                            "3",
                            "Pastikan nama tujuan K5FooD Official & nominal sesuai, lalu konfirmasi PIN",
                        ),
                    ],
                ),
            ),
        ],
    )

    notice_row = ft.Container(
        padding=ft.Padding.only(left=4, right=4, top=2, bottom=10),
        content=ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Icon(
                    ft.Icons.INFO_OUTLINE,
                    size=18,
                    color=QRIS_TEXT_SUB,
                ),
                ft.Text(
                    "Transfer diverifikasi otomatis dalam hitungan detik. Jangan tutup halaman ini.",
                    expand=True,
                    size=12,
                    color=QRIS_TEXT_SUB,
                ),
            ],
        ),
    )

    detail_bottom_area.bgcolor = CARD_BG
    detail_bottom_area.padding = ft.Padding.only(left=20, right=20, top=14, bottom=16)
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
                on_click=callbacks["konfirmasi_transfer_selesai"],
                content=ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=8,
                            height=8,
                            border_radius=4,
                            bgcolor=QRIS_GOLD_DOT,
                        ),
                        ft.Text(
                            "Saya Sudah Transfer",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                    ],
                ),
            ),
            ft.Container(
                alignment=ft.Alignment.CENTER,
                padding=ft.Padding.symmetric(vertical=4),
                on_click=callbacks["tutup_transfer"],
                content=ft.Text(
                    "Batalkan Pesanan",
                    size=13,
                    weight=ft.FontWeight.W_600,
                    color=QRIS_CANCEL_RED,
                ),
            ),
        ],
    )

    return [
        top_bar,
        status_timer_banner,
        info_area,
        pilih_bank_section,
        va_card,
        panduan_section,
        notice_row,
    ]

COD_BADGE_BG = "#EAF2EE"
COD_PILL_BG = "#F3E1AE"


def _buat_opsi_uang_cod(total: int) -> list[dict]:
    total = max(0, int(total))
    opsi = [{"id": "pas", "label": "Uang Pas", "nilai": total}]
    if total == 0:
        return opsi

    kandidat = {20000, 50000, 100000, 150000, 200000, 300000, 500000, 1000000}
    if total % 10000 != 0:
        kandidat.add(((total // 10000) + 1) * 10000)

    lebih_besar = sorted(v for v in kandidat if v > total)
    while len(lebih_besar) < 3:
        dasar = lebih_besar[-1] if lebih_besar else ((total // 50000) + 1) * 50000
        lebih_besar.append(dasar + 50000)

    for nilai in lebih_besar[:3]:
        opsi.append({"id": str(nilai), "label": format_rp(nilai), "nilai": nilai})
    return opsi


def _buat_tile_uang_cod(
    opsi: dict,
    total_num: int,
    aktif: bool,
    on_pilih,
) -> ft.Container:
    selisih = opsi["nilai"] - total_num
    sub_text = "Sesuai total" if selisih <= 0 else f"Kembali {format_rp(selisih)}"

    indikator = (
        ft.Icon(ft.Icons.CHECK_CIRCLE, size=22, color=ORDER_GREEN)
        if aktif
        else ft.Container(
            width=20,
            height=20,
            border_radius=10,
            border=ft.Border.all(1.5, EWALLET_RADIO_BORDER),
        )
    )

    return ft.Container(
        expand=True,
        height=62,
        border_radius=16,
        bgcolor=EWALLET_SELECTED_BG if aktif else CARD_BG,
        border=ft.Border.all(
            1.5 if aktif else 1,
            ORDER_GREEN if aktif else EWALLET_IDLE_BORDER,
        ),
        shadow=None if aktif else soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        on_click=lambda e, val=opsi["nilai"]: on_pilih(val),
        content=ft.Row(
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    expand=True,
                    spacing=1,
                    tight=True,
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            opsi["label"],
                            size=13.5,
                            no_wrap=True,
                            overflow=ft.TextOverflow.ELLIPSIS,
                            weight=ft.FontWeight.BOLD if aktif else ft.FontWeight.W_600,
                            color=ORDER_GREEN if aktif else TEXT_DARK,
                        ),
                        ft.Text(
                            sub_text,
                            size=10.5,
                            no_wrap=True,
                            overflow=ft.TextOverflow.ELLIPSIS,
                            color=ORDER_GREEN if aktif else QRIS_TEXT_SUB,
                        ),
                    ],
                ),
                indikator,
            ],
        ),
    )


def build_cod_view(
    state: dict,
    info_area: ft.Container,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    lo = state.get("last_order") or {}
    total_num = int(lo.get("total", 0))
    total_rp = format_rp(total_num)
    estimasi = lo.get("estimasi", "25-30 menit")

    alamat_aktif = next(
        (a for a in state.get("alamat_list", []) if a["id"] == state.get("alamat_id")),
        None,
    )
    penerima_nama = (
        alamat_aktif.get("penerima")
        if alamat_aktif
        else state.get("profile_nama", "Penerima")
    )
    penerima_hp = (
        alamat_aktif.get("hp")
        if alamat_aktif
        else state.get("profile_hp", "-")
    )
    alamat_jalan = lo.get("alamat_jalan") or (
        alamat_aktif.get("alamat", "-") if alamat_aktif else "-"
    )
    alamat_kota = lo.get("alamat_kota", "")
    alamat_catatan = (
        (alamat_aktif.get("catatan") or "").strip() if alamat_aktif else ""
    )

    opsi_uang = _buat_opsi_uang_cod(total_num)
    nilai_valid = {o["nilai"] for o in opsi_uang}

    custom_aktif = bool(state.get("cod_custom_aktif", False))
    uang_aktif = state.get("cod_uang")
    if not custom_aktif and uang_aktif not in nilai_valid:
        uang_aktif = total_num
        state["cod_uang"] = total_num
    elif custom_aktif and uang_aktif is None:
        uang_aktif = total_num
        state["cod_uang"] = total_num

    # Reset status custom kalau total pesanan berubah
    if state.get("cod_last_total") != total_num:
        state["cod_last_total"] = total_num
        state["cod_custom_aktif"] = False
        custom_aktif = False
        uang_aktif = total_num
        state["cod_uang"] = total_num
        if "_cod_nominal_field" in state:
            state["_cod_nominal_field"].value = ""

    kembalian = max(0, int(uang_aktif) - total_num)
    if custom_aktif and int(uang_aktif) < total_num:
        kembalian_info = f"Nominal kurang {format_rp(total_num - int(uang_aktif))} dari total pesanan."
        kembalian_bg = "#FDF2F2"
        kembalian_color = QRIS_CANCEL_RED
    elif kembalian == 0:
        kembalian_info = "Uang pas, tidak perlu kembalian."
        kembalian_bg = COD_BADGE_BG
        kembalian_color = ORDER_GREEN
    else:
        kembalian_info = f"Estimasi kembalian dari kurir: {format_rp(kembalian)}"
        kembalian_bg = COD_BADGE_BG
        kembalian_color = ORDER_GREEN

    info_text_ctrl = ft.Text(
        kembalian_info,
        expand=True,
        size=11.5,
        weight=ft.FontWeight.W_600,
        color=kembalian_color,
    )
    info_icon_ctrl = ft.Icon(
        ft.Icons.PAYMENTS_OUTLINED,
        size=16,
        color=kembalian_color,
    )
    info_strip = ft.Container(
        bgcolor=kembalian_bg,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=12, vertical=9),
        content=ft.Row(
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[info_icon_ctrl, info_text_ctrl],
        ),
    )

    def _on_custom_nominal_change(e):
        digits = "".join(ch for ch in (e.control.value or "") if ch.isdigit())
        val = int(digits) if digits else 0
        state["cod_uang"] = val
        state["cod_custom_aktif"] = True
        if val < total_num:
            info_text_ctrl.value = f"Nominal kurang {format_rp(total_num - val)} dari total pesanan."
            info_text_ctrl.color = QRIS_CANCEL_RED
            info_icon_ctrl.color = QRIS_CANCEL_RED
            info_strip.bgcolor = "#FDF2F2"
        elif val == total_num:
            info_text_ctrl.value = "Uang pas, tidak perlu kembalian."
            info_text_ctrl.color = ORDER_GREEN
            info_icon_ctrl.color = ORDER_GREEN
            info_strip.bgcolor = COD_BADGE_BG
        else:
            info_text_ctrl.value = f"Estimasi kembalian dari kurir: {format_rp(val - total_num)}"
            info_text_ctrl.color = ORDER_GREEN
            info_icon_ctrl.color = ORDER_GREEN
            info_strip.bgcolor = COD_BADGE_BG
        if e.page:
            e.page.update()

    if "_cod_nominal_field" not in state:
        state["_cod_nominal_field"] = ft.TextField(
            hint_text="Contoh: 40000",
            border=ft.InputBorder.NONE,
            dense=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            text_size=13.5,
            content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
            hint_style=ft.TextStyle(color=EWALLET_HINT_MUTED, size=13),
            text_style=ft.TextStyle(color=TEXT_DARK, size=13.5, weight=ft.FontWeight.W_600),
            on_change=_on_custom_nominal_change,
        )
    else:
        state["_cod_nominal_field"].on_change = _on_custom_nominal_change

    custom_field_box = ft.Container(
        visible=custom_aktif,
        height=46,
        bgcolor=CARD_BG,
        border_radius=14,
        border=ft.Border.all(1.2, ORDER_GREEN),
        padding=ft.Padding.symmetric(horizontal=14),
        alignment=ft.Alignment.CENTER,
        content=ft.Row(
            spacing=6,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Rp",
                    size=13.5,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Container(expand=True, content=state["_cod_nominal_field"]),
            ],
        ),
    )

    def _on_pilih_preset(val: int):
        state["cod_custom_aktif"] = False
        callbacks["pilih_cod_uang"](val)

    def _on_toggle_custom(e):
        baru = not bool(state.get("cod_custom_aktif", False))
        state["cod_custom_aktif"] = baru
        if not baru:
            state["cod_uang"] = total_num
        elif state.get("cod_uang", 0) in nilai_valid:
            state["_cod_nominal_field"].value = str(int(state["cod_uang"]))
        callbacks["pilih_cod_uang"](state.get("cod_uang", total_num))

    top_bar = ft.Row(
        spacing=14,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_cod"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
            ft.Text(
                "Bayar di Tempat",
                font_family=FONT_HEADER,
                size=21,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
        ],
    )

    status_banner = ft.Container(
        bgcolor=QRIS_BADGE_BG,
        border_radius=18,
        padding=ft.Padding.symmetric(horizontal=16, vertical=13),
        content=ft.Column(
            spacing=8,
            tight=True,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            tight=True,
                            spacing=8,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    width=8,
                                    height=8,
                                    border_radius=4,
                                    bgcolor=QRIS_GOLD_DARK,
                                ),
                                ft.Text(
                                    "Bayar Saat Pesanan Tiba",
                                    size=12.5,
                                    weight=ft.FontWeight.BOLD,
                                    color=EWALLET_BADGE_TEXT,
                                ),
                            ],
                        ),
                        ft.Container(
                            bgcolor=COD_PILL_BG,
                            border_radius=10,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=3),
                            content=ft.Text(
                                "COD",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=EWALLET_BADGE_TEXT,
                            ),
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            tight=True,
                            spacing=8,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.LOCAL_SHIPPING_OUTLINED,
                                    size=17,
                                    color=QRIS_GOLD_DARK,
                                ),
                                ft.Text(
                                    "Estimasi pengantaran",
                                    size=12.5,
                                    color=QRIS_TEXT_SUB,
                                ),
                            ],
                        ),
                        ft.Text(
                            estimasi,
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
            ],
        ),
    )

    baris_opsi = []
    for i in range(0, len(opsi_uang), 2):
        kiri = _buat_tile_uang_cod(
            opsi_uang[i],
            total_num,
            (not custom_aktif) and uang_aktif == opsi_uang[i]["nilai"],
            _on_pilih_preset,
        )
        kanan = (
            _buat_tile_uang_cod(
                opsi_uang[i + 1],
                total_num,
                (not custom_aktif) and uang_aktif == opsi_uang[i + 1]["nilai"],
                _on_pilih_preset,
            )
            if i + 1 < len(opsi_uang)
            else ft.Container(expand=True)
        )
        baris_opsi.append(ft.Row(spacing=12, controls=[kiri, kanan]))

    nominal_lain_chip = ft.Row(
        controls=[
            ft.Container(
                bgcolor=EWALLET_SELECTED_BG if custom_aktif else CARD_BG,
                border_radius=12,
                border=ft.Border.all(
                    1.2 if custom_aktif else 1,
                    ORDER_GREEN if custom_aktif else EWALLET_IDLE_BORDER,
                ),
                shadow=None if custom_aktif else soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                on_click=_on_toggle_custom,
                content=ft.Row(
                    tight=True,
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.EDIT_OUTLINED,
                            size=15,
                            color=ORDER_GREEN if custom_aktif else TEXT_DARK,
                        ),
                        ft.Text(
                            "Nominal lain",
                            size=12,
                            weight=ft.FontWeight.BOLD if custom_aktif else ft.FontWeight.W_600,
                            color=ORDER_GREEN if custom_aktif else TEXT_DARK,
                        ),
                    ],
                ),
            )
        ]
    )

    pilih_uang_section = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Siapkan Uang Tunai",
                size=13.5,
                weight=ft.FontWeight.BOLD,
                color=TEXT_DARK,
            ),
            *baris_opsi,
            nominal_lain_chip,
            custom_field_box,
            info_strip,
        ],
    )

    alamat_controls = [
        ft.Row(
            spacing=6,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.LOCATION_ON_OUTLINED,
                    size=15,
                    color=QRIS_TEXT_SUB,
                ),
                ft.Text(
                    "Alamat Pengantaran",
                    size=11.5,
                    color=QRIS_TEXT_SUB,
                ),
            ],
        ),
        ft.Text(
            f"{penerima_nama} • {penerima_hp}",
            size=12.5,
            weight=ft.FontWeight.BOLD,
            color=TEXT_DARK,
        ),
        ft.Text(
            f"{alamat_jalan}, {alamat_kota}" if alamat_kota else alamat_jalan,
            size=12,
            color=QRIS_TEXT_SUB,
        ),
    ]
    if alamat_catatan:
        alamat_controls.append(
            ft.Text(
                f"Catatan: {alamat_catatan}",
                size=11.5,
                color=QRIS_TEXT_SUB,
            )
        )

    cod_card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=22,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=20, vertical=18),
        content=ft.Column(
            spacing=14,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            tight=True,
                            spacing=10,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    width=44,
                                    height=34,
                                    border_radius=10,
                                    bgcolor=COD_BADGE_BG,
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Icon(
                                        ft.Icons.PAYMENTS_OUTLINED,
                                        size=20,
                                        color=ORDER_GREEN,
                                    ),
                                ),
                                ft.Column(
                                    spacing=1,
                                    tight=True,
                                    controls=[
                                        ft.Text(
                                            "Bayar Tunai (COD)",
                                            size=13.5,
                                            weight=ft.FontWeight.BOLD,
                                            color=TEXT_DARK,
                                        ),
                                        ft.Text(
                                            "Langsung ke kurir",
                                            size=11.5,
                                            color=QRIS_TEXT_SUB,
                                        ),
                                    ],
                                ),
                            ],
                        ),
                        ft.Container(
                            bgcolor=COD_BADGE_BG,
                            border_radius=10,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=4),
                            content=ft.Text(
                                "Tunai",
                                size=10.5,
                                weight=ft.FontWeight.W_600,
                                color=ORDER_GREEN,
                            ),
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=QRIS_QR_BG,
                    border_radius=14,
                    border=ft.Border.all(1, QRIS_QR_BORDER),
                    padding=ft.Padding.symmetric(horizontal=14, vertical=12),
                    content=ft.Column(
                        spacing=4,
                        tight=True,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=alamat_controls,
                    ),
                ),
                ft.Container(height=1, bgcolor=QRIS_QR_BORDER),
                ft.Column(
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Total dibayar ke kurir",
                            size=12,
                            color=QRIS_TEXT_SUB,
                        ),
                        ft.Text(
                            total_rp,
                            font_family=FONT_HEADER,
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
            ],
        ),
    )

    panduan_section = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Catatan untuk Kamu",
                font_family=FONT_HEADER,
                size=19,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=18,
                shadow=soft_shadow(),
                padding=ft.Padding.all(18),
                content=ft.Column(
                    spacing=14,
                    tight=True,
                    controls=[
                        _step_bayar(
                            "1",
                            "Siapkan uang tunai sebelum kurir tiba",
                        ),
                        _step_bayar(
                            "2",
                            "Cek pesanan dan nominal sebelum membayar",
                        ),
                        _step_bayar(
                            "3",
                            "Minta bukti pembayaran dari kurir",
                        ),
                    ],
                ),
            ),
        ],
    )

    notice_row = ft.Container(
        padding=ft.Padding.only(left=4, right=4, top=2, bottom=10),
        content=ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.INFO_OUTLINE,
                    size=18,
                    color=QRIS_TEXT_SUB,
                ),
                ft.Text(
                    "Pesanan akan diproses setelah kamu konfirmasi.",
                    expand=True,
                    size=12,
                    color=QRIS_TEXT_SUB,
                ),
            ],
        ),
    )

    detail_bottom_area.bgcolor = CARD_BG
    detail_bottom_area.padding = ft.Padding.only(left=20, right=20, top=14, bottom=16)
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
                padding=ft.Padding.symmetric(horizontal=22),
                on_click=callbacks["konfirmasi_cod_selesai"],
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            tight=True,
                            spacing=10,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.PAYMENTS_OUTLINED,
                                    size=19,
                                    color=QRIS_GOLD_DOT,
                                ),
                                ft.Text(
                                    "Konfirmasi Pesanan COD",
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color=CARD_BG,
                                ),
                            ],
                        ),
                        ft.Container(
                            width=8,
                            height=8,
                            border_radius=4,
                            bgcolor=QRIS_GOLD_DOT,
                        ),
                    ],
                ),
            ),
            ft.Container(
                alignment=ft.Alignment.CENTER,
                padding=ft.Padding.symmetric(vertical=4),
                on_click=callbacks["tutup_cod"],
                content=ft.Text(
                    "Batalkan Pesanan",
                    size=13,
                    weight=ft.FontWeight.W_600,
                    color=QRIS_CANCEL_RED,
                ),
            ),
        ],
    )

    return [
        top_bar,
        status_banner,
        info_area,
        pilih_uang_section,
        cod_card,
        panduan_section,
        notice_row,
    ]