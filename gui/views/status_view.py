import asyncio
import flet as ft

from gui.theme import (
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    GOLD_ACCENT,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    format_rp,
    soft_shadow,
)

FAIL_RED = "#B8281D"
FAIL_BULLET = "#C84B3E"
GOLD_PILL_BG = "#FCE9B7"
GOLD_DARK = "#9A7420"


def _safe_update(*ctrls):
    for c in ctrls:
        try:
            c.update()
        except Exception:
            pass


def _buat_dot(start_left: float, start_top: float, size: float, color: str):
    return ft.Container(
        left=start_left,
        top=start_top,
        width=size,
        height=size,
        border_radius=size / 2,
        bgcolor=color,
        scale=0.0,
        opacity=0.0,
        offset=ft.Offset(0, 0),
        animate_position=ft.Animation(600, ft.AnimationCurve.EASE_OUT_CUBIC),
        animate_scale=ft.Animation(520, ft.AnimationCurve.ELASTIC_OUT),
        animate_opacity=ft.Animation(260, ft.AnimationCurve.EASE_OUT),
        animate_offset=ft.Animation(1100, ft.AnimationCurve.EASE_IN_OUT),
    )


async def jalankan_animasi_berhasil(refs: dict, is_active):
    await asyncio.sleep(0.08)
    if not is_active():
        return

    outer = refs["outer"]
    inner = refs["inner"]
    ripple = refs["ripple"]
    icon = refs["icon"]
    dots = refs["dots"]

    # 1. Cincin krem & lingkaran hijau pop-in memantul
    outer.scale = 1.0
    outer.opacity = 1.0
    inner.scale = 1.0
    inner.opacity = 1.0
    ripple.opacity = 0.7
    ripple.scale = 0.98
    _safe_update(outer, inner, ripple)

    # Ripple emas mengembang lalu memudar
    await asyncio.sleep(0.09)
    if not is_active():
        return

    ripple.animate_opacity = ft.Animation(580, ft.AnimationCurve.EASE_OUT)
    ripple.animate_scale = ft.Animation(620, ft.AnimationCurve.EASE_OUT_CUBIC)
    ripple.scale = 1.32
    ripple.opacity = 0.0
    _safe_update(ripple)

    # 2. Centang pop-in sedikit menyusul biar snappy
    await asyncio.sleep(0.05)
    if not is_active():
        return

    icon.scale = 1.0
    icon.opacity = 1.0
    _safe_update(icon)

    # 3. Titik-titik kecil menyebar keluar dari tengah
    for dot, tx, ty in dots:
        dot.left = tx
        dot.top = ty
        dot.scale = 1.0
        dot.opacity = 1.0
        _safe_update(dot)
        await asyncio.sleep(0.04)
        if not is_active():
            return

    await asyncio.sleep(0.55)
    if not is_active():
        return

    # 4. Idle motion halus biar layar terasa hidup
    outer.animate_scale = ft.Animation(1100, ft.AnimationCurve.EASE_IN_OUT)
    for dot, _, _ in dots:
        dot.animate_offset = ft.Animation(1100, ft.AnimationCurve.EASE_IN_OUT)

    naik = True
    while is_active():
        outer.scale = 1.045 if naik else 1.0
        _safe_update(outer)
        for i, (dot, _, _) in enumerate(dots):
            arah = -0.5 if (i % 2 == 0) == naik else 0.5
            dot.offset = ft.Offset(0, arah)
            _safe_update(dot)
        naik = not naik
        await asyncio.sleep(1.15)


async def jalankan_animasi_gagal(refs: dict, is_active):
    await asyncio.sleep(0.08)
    if not is_active():
        return

    ring1 = refs["ring1"]
    ring2 = refs["ring2"]
    inner = refs["inner"]
    icon = refs["icon"]
    ripple = refs["ripple"]
    dots = refs["dots"]

    # 1. Tiga lapisan lingkaran merah pop-in dari luar ke dalam
    ring1.scale = 1.0
    ring1.opacity = 1.0
    ripple.opacity = 0.55
    ripple.scale = 0.98
    _safe_update(ring1, ripple)

    await asyncio.sleep(0.06)
    if not is_active():
        return

    ring2.scale = 1.0
    ring2.opacity = 1.0
    _safe_update(ring2)

    await asyncio.sleep(0.06)
    if not is_active():
        return

    inner.scale = 1.0
    inner.opacity = 1.0
    icon.scale = 1.0
    icon.opacity = 1.0
    _safe_update(inner, icon)

    # Ripple merah tipis memudar keluar
    ripple.animate_opacity = ft.Animation(520, ft.AnimationCurve.EASE_OUT)
    ripple.animate_scale = ft.Animation(560, ft.AnimationCurve.EASE_OUT_CUBIC)
    ripple.scale = 1.24
    ripple.opacity = 0.0
    _safe_update(ripple)

    # 2. Titik-titik kecil menyebar keluar
    for dot, tx, ty in dots:
        dot.left = tx
        dot.top = ty
        dot.scale = 1.0
        dot.opacity = 1.0
        _safe_update(dot)
        await asyncio.sleep(0.04)
        if not is_active():
            return

    await asyncio.sleep(0.14)
    if not is_active():
        return

    # 3. Getar kiri-kanan (shake) di lingkaran X
    inner.animate_offset = ft.Animation(75, ft.AnimationCurve.EASE_IN_OUT)
    for dx in (-0.14, 0.14, -0.1, 0.1, -0.05, 0.0):
        inner.offset = ft.Offset(dx, 0)
        _safe_update(inner)
        await asyncio.sleep(0.075)
        if not is_active():
            return

    await asyncio.sleep(0.25)
    if not is_active():
        return

    # 4. Idle pulse halus
    ring1.animate_scale = ft.Animation(1300, ft.AnimationCurve.EASE_IN_OUT)
    for dot, _, _ in dots:
        dot.animate_offset = ft.Animation(1300, ft.AnimationCurve.EASE_IN_OUT)

    naik = True
    while is_active():
        ring1.scale = 1.035 if naik else 1.0
        _safe_update(ring1)
        for i, (dot, _, _) in enumerate(dots):
            arah = -0.4 if (i % 2 == 0) == naik else 0.4
            dot.offset = ft.Offset(0, arah)
            _safe_update(dot)
        naik = not naik
        await asyncio.sleep(1.35)


def _fallback_order() -> dict:
    return {
        "kode": "K5F-000000",
        "metode_id": "qris",
        "metode_nama": "QRIS",
        "metode_icon": ft.Icons.QR_CODE,
        "estimasi": "25–30 menit",
        "alamat_jalan": "Jl. Asia Afrika No. 12",
        "alamat_kota": "Bandung, Jawa Barat",
        "total": 0,
    }


def _bullet_penyebab(teks: str):
    return ft.Row(
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.START,
        controls=[
            ft.Container(
                padding=ft.Padding.only(top=6),
                content=ft.Container(
                    width=6,
                    height=6,
                    border_radius=3,
                    bgcolor=FAIL_BULLET,
                ),
            ),
            ft.Text(teks, size=12, color="#4A4A4A", expand=True),
        ],
    )


def _step_status(
    label: str,
    icon_name,
    circle_bg: str,
    icon_color: str,
    label_color: str,
    bold: bool = False,
):
    return ft.Column(
        spacing=6,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=38,
                height=38,
                border_radius=19,
                bgcolor=circle_bg,
                alignment=ft.Alignment.CENTER,
                content=ft.Icon(icon_name, size=18, color=icon_color),
            ),
            ft.Text(
                label,
                size=11,
                color=label_color,
                weight=ft.FontWeight.BOLD if bold else ft.FontWeight.W_500,
            ),
        ],
    )


def build_pembayaran_berhasil_view(
    state: dict,
    info_area: ft.Container,
    callbacks: dict,
):
    order = state.get("last_order") or _fallback_order()

    ripple = ft.Container(
        left=55,
        top=13,
        width=110,
        height=110,
        border_radius=55,
        border=ft.Border.all(2, GOLD_ACCENT),
        scale=0.82,
        opacity=0.0,
        animate_scale=ft.Animation(140, ft.AnimationCurve.EASE_OUT),
        animate_opacity=ft.Animation(120, ft.AnimationCurve.EASE_OUT),
    )
    outer = ft.Container(
        left=55,
        top=13,
        width=110,
        height=110,
        border_radius=55,
        bgcolor="#EBE6D9",
        scale=0.25,
        opacity=0.0,
        animate_scale=ft.Animation(820, ft.AnimationCurve.ELASTIC_OUT),
        animate_opacity=ft.Animation(260, ft.AnimationCurve.EASE_OUT),
    )
    icon_wrap = ft.Container(
        alignment=ft.Alignment.CENTER,
        scale=0.0,
        opacity=0.0,
        animate_scale=ft.Animation(680, ft.AnimationCurve.ELASTIC_OUT),
        animate_opacity=ft.Animation(180, ft.AnimationCurve.EASE_OUT),
        content=ft.Icon(ft.Icons.CHECK, size=36, color=CARD_BG),
    )
    inner = ft.Container(
        left=70,
        top=28,
        width=80,
        height=80,
        border_radius=40,
        bgcolor=ORDER_GREEN,
        alignment=ft.Alignment.CENTER,
        scale=0.0,
        opacity=0.0,
        animate_scale=ft.Animation(720, ft.AnimationCurve.ELASTIC_OUT),
        animate_opacity=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
        content=icon_wrap,
    )

    dot_tl = _buat_dot(106, 64, 8, "#B59445")
    dot_tr = _buat_dot(107, 65, 6, "#B59445")
    dot_bl = _buat_dot(106, 64, 7, "#F6D98B")
    dot_br = _buat_dot(106, 64, 8, "#C8BC9D")

    hero = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Stack(
                width=220,
                height=136,
                clip_behavior=ft.ClipBehavior.NONE,
                controls=[ripple, outer, inner, dot_tl, dot_tr, dot_bl, dot_br],
            )
        ],
    )

    anim_refs = {
        "ripple": ripple,
        "outer": outer,
        "inner": inner,
        "icon": icon_wrap,
        "dots": [
            (dot_tl, 28, 28),
            (dot_tr, 184, 50),
            (dot_bl, 44, 117),
            (dot_br, 170, 112),
        ],
    }

    heading = ft.Column(
        spacing=6,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(
                "Pesanan Berhasil!",
                font_family=FONT_HEADER,
                size=24,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "Terima kasih! Pesananmu sudah kami\nterima dan sedang disiapkan.",
                size=13,
                color=TEXT_MUTED,
                text_align=ft.TextAlign.CENTER,
            ),
        ],
    )

    kartu_ringkasan = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=18,
        content=ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("No. Pesanan", size=13, color=TEXT_MUTED),
                        ft.Text(
                            order["kode"],
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Metode Pembayaran", size=13, color=TEXT_MUTED),
                        ft.Container(
                            bgcolor=GOLD_PILL_BG,
                            border_radius=12,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=4),
                            content=ft.Row(
                                tight=True,
                                spacing=5,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        order["metode_icon"],
                                        size=13,
                                        color=GOLD_DARK,
                                    ),
                                    ft.Text(
                                        order["metode_nama"],
                                        size=12,
                                        weight=ft.FontWeight.BOLD,
                                        color="#2E2410",
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Estimasi Tiba", size=13, color=TEXT_MUTED),
                        ft.Row(
                            tight=True,
                            spacing=5,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(ft.Icons.ACCESS_TIME, size=15, color=GOLD_DARK),
                                ft.Text(
                                    order["estimasi"],
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color=ORDER_GREEN,
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Text("Alamat Tujuan", size=13, color=TEXT_MUTED),
                        ft.Column(
                            spacing=1,
                            tight=True,
                            horizontal_alignment=ft.CrossAxisAlignment.END,
                            controls=[
                                ft.Text(
                                    order["alamat_jalan"],
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color=ORDER_GREEN,
                                ),
                                ft.Text(
                                    order["alamat_kota"],
                                    size=11,
                                    color=TEXT_MUTED,
                                ),
                            ],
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
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            format_rp(order["total"]),
                            font_family=FONT_HEADER,
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=GOLD_DARK,
                        ),
                    ],
                ),
            ],
        ),
    )

    kartu_status = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=18,
        content=ft.Column(
            spacing=16,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            "Status Hidangan",
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Container(
                            bgcolor="#F4EFE2",
                            border_radius=12,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=4),
                            content=ft.Text(
                                "Dapur Aktif",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=GOLD_DARK,
                            ),
                        ),
                    ],
                ),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        _step_status(
                            "Diterima",
                            ft.Icons.CHECK,
                            ORDER_GREEN,
                            CARD_BG,
                            ORDER_GREEN,
                            bold=True,
                        ),
                        ft.Container(
                            expand=True,
                            padding=ft.Padding.only(left=6, right=6, bottom=20),
                            content=ft.Container(height=2, bgcolor=ORDER_GREEN),
                        ),
                        _step_status(
                            "Disiapkan",
                            ft.Icons.SOUP_KITCHEN,
                            "#F0E9DA",
                            GOLD_DARK,
                            GOLD_DARK,
                            bold=True,
                        ),
                        ft.Container(
                            expand=True,
                            padding=ft.Padding.only(left=6, right=6, bottom=20),
                            content=ft.Container(height=2, bgcolor="#E0EFE5"),
                        ),
                        _step_status(
                            "Diantar",
                            ft.Icons.DELIVERY_DINING_OUTLINED,
                            "#EAF2ED",
                            "#7F9C8B",
                            TEXT_MUTED,
                        ),
                    ],
                ),
            ],
        ),
    )

    tombol_aksi = ft.Column(
        spacing=10,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Container(
                height=50,
                border_radius=25,
                bgcolor=ORDER_GREEN,
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["lacak_pesanan"],
                content=ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            "Lacak Pesanan",
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                        ft.Icon(ft.Icons.ARROW_FORWARD, size=18, color=CARD_BG),
                    ],
                ),
            ),
            ft.Container(
                height=50,
                border_radius=25,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["kembali_ke_beranda"],
                content=ft.Text(
                    "Kembali ke Beranda",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
            ),
        ],
    )

    controls = [
        ft.Container(height=6),
        hero,
        heading,
        info_area,
        kartu_ringkasan,
        kartu_status,
        ft.Container(height=4),
        tombol_aksi,
    ]
    return controls, anim_refs


def build_pembayaran_gagal_view(
    state: dict,
    info_area: ft.Container,
    callbacks: dict,
):
    order = state.get("last_order") or _fallback_order()
    nama_metode_gagal = (
        "QRIS Dinamis" if order["metode_id"] == "qris" else order["metode_nama"]
    )

    top_bar = ft.Row(
        controls=[
            ft.Container(
                width=40,
                height=40,
                border_radius=20,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["ganti_metode_pembayaran"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
        ],
    )

    ripple = ft.Container(
        left=32,
        top=5,
        width=126,
        height=126,
        border_radius=63,
        border=ft.Border.all(2, FAIL_BULLET),
        scale=0.82,
        opacity=0.0,
        animate_scale=ft.Animation(140, ft.AnimationCurve.EASE_OUT),
        animate_opacity=ft.Animation(120, ft.AnimationCurve.EASE_OUT),
    )
    ring1 = ft.Container(
        left=32,
        top=5,
        width=126,
        height=126,
        border_radius=63,
        bgcolor="#FBECEB",
        scale=0.25,
        opacity=0.0,
        animate_scale=ft.Animation(460, ft.AnimationCurve.EASE_OUT_CUBIC),
        animate_opacity=ft.Animation(240, ft.AnimationCurve.EASE_OUT),
    )
    ring2 = ft.Container(
        left=47,
        top=20,
        width=96,
        height=96,
        border_radius=48,
        bgcolor="#F8DFDD",
        scale=0.2,
        opacity=0.0,
        animate_scale=ft.Animation(460, ft.AnimationCurve.EASE_OUT_CUBIC),
        animate_opacity=ft.Animation(240, ft.AnimationCurve.EASE_OUT),
    )
    icon_wrap = ft.Container(
        alignment=ft.Alignment.CENTER,
        scale=0.0,
        opacity=0.0,
        animate_scale=ft.Animation(520, ft.AnimationCurve.ELASTIC_OUT),
        animate_opacity=ft.Animation(180, ft.AnimationCurve.EASE_OUT),
        content=ft.Icon(ft.Icons.CLOSE, size=34, color=FAIL_RED),
    )
    inner = ft.Container(
        left=63,
        top=36,
        width=64,
        height=64,
        border_radius=32,
        bgcolor="#FDECEC",
        alignment=ft.Alignment.CENTER,
        scale=0.0,
        opacity=0.0,
        offset=ft.Offset(0, 0),
        animate_scale=ft.Animation(520, ft.AnimationCurve.ELASTIC_OUT),
        animate_opacity=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
        animate_offset=ft.Animation(75, ft.AnimationCurve.EASE_IN_OUT),
        content=icon_wrap,
    )

    dot_l = _buat_dot(92, 65, 6, "#F5C9C6")
    dot_tr = _buat_dot(90, 63, 9, "#F8DDD9")
    dot_bl = _buat_dot(91, 64, 8, "#F6CF71")

    hero = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Stack(
                width=190,
                height=136,
                clip_behavior=ft.ClipBehavior.NONE,
                controls=[ripple, ring1, ring2, inner, dot_l, dot_tr, dot_bl],
            )
        ],
    )

    anim_refs = {
        "ripple": ripple,
        "ring1": ring1,
        "ring2": ring2,
        "inner": inner,
        "icon": icon_wrap,
        "dots": [
            (dot_l, 14, 32),
            (dot_tr, 161, 14),
            (dot_bl, 26, 118),
        ],
    }

    heading = ft.Column(
        spacing=6,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(
                "Pembayaran Gagal",
                font_family=FONT_HEADER,
                size=24,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "Ups, pembayaranmu belum berhasil.\nPesananmu belum diproses oleh dapur\nkami.",
                size=13,
                color=TEXT_MUTED,
                text_align=ft.TextAlign.CENTER,
            ),
        ],
    )

    kartu_penyebab = ft.Container(
        bgcolor=CARD_BG,
        border_radius=18,
        shadow=soft_shadow(),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Stack(
            controls=[
                ft.Container(
                    padding=ft.Padding.only(left=20, right=16, top=16, bottom=16),
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Row(
                                spacing=8,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(ft.Icons.ERROR_OUTLINE, size=18, color=FAIL_RED),
                                    ft.Text(
                                        "Kemungkinan Penyebab",
                                        size=14,
                                        weight=ft.FontWeight.BOLD,
                                        color=ORDER_GREEN,
                                    ),
                                ],
                            ),
                            _bullet_penyebab("Saldo atau limit transaksi rekening tidak mencukupi"),
                            _bullet_penyebab("Batas waktu sesi QRIS atau otorisasi telah berakhir"),
                            _bullet_penyebab("Gangguan sementara pada jaringan pembayaran atau perbankan"),
                        ],
                    ),
                ),
                ft.Container(
                    left=0,
                    top=0,
                    bottom=0,
                    width=4,
                    bgcolor=FAIL_RED,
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
            spacing=12,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("No. Pesanan", size=13, color=TEXT_MUTED),
                        ft.Text(
                            order["kode"],
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Metode Pembayaran", size=13, color=TEXT_MUTED),
                        ft.Container(
                            bgcolor=GOLD_PILL_BG,
                            border_radius=12,
                            padding=ft.Padding.symmetric(horizontal=12, vertical=4),
                            content=ft.Text(
                                nama_metode_gagal,
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color="#2E2410",
                            ),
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
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            format_rp(order["total"]),
                            font_family=FONT_HEADER,
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=GOLD_DARK,
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor="#FBE6AC",
                    border_radius=14,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=10),
                    content=ft.Row(
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                width=32,
                                height=32,
                                border_radius=16,
                                bgcolor=CARD_BG,
                                alignment=ft.Alignment.CENTER,
                                content=ft.Icon(
                                    ft.Icons.SHOPPING_BAG_OUTLINED,
                                    size=16,
                                    color=ORDER_GREEN,
                                ),
                            ),
                            ft.Text(
                                "Pilihan hidangan dalam keranjangmu tetap tersimpan utuh dan aman.",
                                size=11,
                                color="#2E2410",
                                expand=True,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    kartu_rekomendasi = ft.Container(
        bgcolor="#FBE8B8",
        border_radius=16,
        padding=ft.Padding.symmetric(horizontal=14, vertical=12),
        on_click=callbacks["coba_ewallet"],
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=38,
                    height=38,
                    border_radius=19,
                    bgcolor=CARD_BG,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.CREDIT_CARD, size=18, color=GOLD_DARK),
                ),
                ft.Column(
                    expand=True,
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Coba Kartu atau E-Wallet",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            "Verifikasi instan tanpa jeda batas waktu",
                            size=11,
                            color="#5D533C",
                        ),
                    ],
                ),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, size=20, color=ORDER_GREEN),
            ],
        ),
    )

    tombol_aksi = ft.Column(
        spacing=10,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Container(
                height=50,
                border_radius=25,
                bgcolor=ORDER_GREEN,
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["coba_lagi_pembayaran"],
                content=ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.REFRESH, size=18, color=CARD_BG),
                        ft.Text(
                            "Coba Lagi",
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color=CARD_BG,
                        ),
                    ],
                ),
            ),
            ft.Container(
                height=50,
                border_radius=25,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["ganti_metode_pembayaran"],
                content=ft.Row(
                    tight=True,
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.SWAP_HORIZ, size=18, color=ORDER_GREEN),
                        ft.Text(
                            "Ganti Metode Pembayaran",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
            ),
            ft.Container(
                height=38,
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["kembali_ke_keranjang"],
                content=ft.Row(
                    tight=True,
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.ARROW_BACK, size=16, color=ORDER_GREEN),
                        ft.Text(
                            "Kembali ke Keranjang",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
            ),
        ],
    )

    controls = [
        top_bar,
        hero,
        heading,
        info_area,
        kartu_penyebab,
        kartu_ringkasan,
        kartu_rekomendasi,
        ft.Container(height=2),
        tombol_aksi,
    ]
    return controls, anim_refs