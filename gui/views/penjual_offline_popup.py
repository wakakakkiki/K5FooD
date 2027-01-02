import flet as ft

from gui.theme import (
    CARD_BG,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
)

HANDLE_COLOR = "#D2CEC5"
GOLD_RING = "#C2A44D"
DOT_GOLD = "#C8A84E"
DOT_OLIVE = "#7D6A2A"
SUMMARY_BG = "#FAF7F2"
DIVIDER_SOFT = "#E9E4DA"
OFFLINE_PILL_BORDER = "#CFCBC1"

DANGER_RED = "#B83933"
ERROR_RING_OUTER = "#FBECEB"
ERROR_RING_INNER = "#F6D1CE"
ERROR_BOX_BORDER = "#E6E3DC"
DOT_CORAL = "#F2C4C0"
DOT_AMBER = "#EAD096"


def _format_rp_padat(angka: int) -> str:
    return f"Rp{int(angka):,}".replace(",", ".")


def _ikon_sukses() -> tuple[ft.Stack, ft.Container, ft.Container]:
    ring_check = ft.Container(
        left=15,
        top=9,
        width=66,
        height=66,
        border_radius=33,
        border=ft.Border.all(1.2, GOLD_RING),
        alignment=ft.Alignment.CENTER,
        opacity=0.0,
        scale=0.35,
        animate_opacity=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
        animate_scale=ft.Animation(420, ft.AnimationCurve.EASE_OUT_BACK),
        content=ft.Container(
            width=54,
            height=54,
            border_radius=27,
            bgcolor=ORDER_GREEN,
            alignment=ft.Alignment.CENTER,
            content=ft.Icon(
                ft.Icons.CHECK_ROUNDED,
                size=28,
                color=CARD_BG,
            ),
        ),
    )

    dots_layer = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        opacity=0.0,
        scale=0.3,
        animate_opacity=ft.Animation(240, ft.AnimationCurve.EASE_OUT),
        animate_scale=ft.Animation(460, ft.AnimationCurve.EASE_OUT_BACK),
        content=ft.Stack(
            controls=[
                ft.Container(
                    left=12,
                    top=14,
                    width=5,
                    height=5,
                    border_radius=3,
                    bgcolor=ORDER_GREEN,
                ),
                ft.Container(
                    right=11,
                    top=7,
                    width=6,
                    height=6,
                    border_radius=3,
                    bgcolor=DOT_GOLD,
                ),
                ft.Container(
                    left=16,
                    bottom=4,
                    width=7,
                    height=7,
                    border_radius=4,
                    bgcolor=DOT_OLIVE,
                ),
                ft.Container(
                    right=18,
                    bottom=6,
                    width=5,
                    height=5,
                    border_radius=3,
                    bgcolor=DOT_GOLD,
                ),
            ],
        ),
    )

    stack = ft.Stack(width=96, height=84, controls=[dots_layer, ring_check])
    return stack, ring_check, dots_layer


def _ikon_gagal() -> tuple[ft.Stack, ft.Container, ft.Container]:
    ring_x = ft.Container(
        left=14,
        top=8,
        width=68,
        height=68,
        border_radius=34,
        bgcolor=ERROR_RING_OUTER,
        alignment=ft.Alignment.CENTER,
        opacity=0.0,
        scale=0.45,
        offset=ft.Offset(0, 0),
        animate_opacity=ft.Animation(180, ft.AnimationCurve.EASE_OUT),
        animate_scale=ft.Animation(320, ft.AnimationCurve.EASE_OUT_BACK),
        animate_offset=ft.Animation(65, ft.AnimationCurve.EASE_IN_OUT),
        content=ft.Container(
            width=48,
            height=48,
            border_radius=24,
            bgcolor=ERROR_RING_INNER,
            alignment=ft.Alignment.CENTER,
            content=ft.Icon(
                ft.Icons.CLOSE,
                size=26,
                color=DANGER_RED,
            ),
        ),
    )

    dots_layer = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        opacity=0.0,
        scale=0.4,
        animate_opacity=ft.Animation(220, ft.AnimationCurve.EASE_OUT),
        animate_scale=ft.Animation(380, ft.AnimationCurve.EASE_OUT_BACK),
        content=ft.Stack(
            controls=[
                ft.Container(
                    right=12,
                    top=10,
                    width=5,
                    height=5,
                    border_radius=3,
                    bgcolor=DOT_CORAL,
                ),
                ft.Container(
                    left=14,
                    bottom=10,
                    width=4,
                    height=4,
                    border_radius=2,
                    bgcolor=DOT_AMBER,
                ),
            ],
        ),
    )

    stack = ft.Stack(width=96, height=84, controls=[dots_layer, ring_x])
    return stack, ring_x, dots_layer


def _bungkus_sheet(
    konten: list,
    on_backdrop,
    icon_ref: ft.Container,
    dots_ref: ft.Container,
    tipe: str,
) -> tuple[ft.Stack, dict]:
    handle = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=40,
                height=4,
                border_radius=2,
                bgcolor=HANDLE_COLOR,
            )
        ],
    )
    backdrop = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        bgcolor=ft.Colors.with_opacity(0.50, "#1C2922"),
        opacity=0.0,
        animate_opacity=ft.Animation(220, ft.AnimationCurve.EASE_OUT),
        on_click=on_backdrop,
    )
    sheet = ft.Container(
        left=0,
        right=0,
        bottom=0,
        bgcolor=CARD_BG,
        border_radius=ft.BorderRadius.only(top_left=28, top_right=28),
        padding=ft.Padding.only(left=22, right=22, top=12, bottom=24),
        offset=ft.Offset(0, 1),
        animate_offset=ft.Animation(320, ft.AnimationCurve.EASE_OUT_CUBIC),
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=20,
            color=ft.Colors.with_opacity(0.16, "#000000"),
            offset=ft.Offset(0, -4),
        ),
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[handle, *konten],
        ),
    )
    refs = {
        "backdrop": backdrop,
        "sheet": sheet,
        "icon": icon_ref,
        "dots": dots_ref,
        "tipe": tipe,
    }
    return ft.Stack(controls=[backdrop, sheet]), refs


def _build_popup_sukses(data: dict, callbacks: dict) -> tuple[ft.Stack, dict]:
    order_id = str(data.get("id", "-"))
    sumber = str(data.get("sumber", "Offline"))
    jam_masuk = str(data.get("jam_masuk", "-"))
    item_ringkas = str(data.get("item_ringkas", "-"))
    total_harga = int(data.get("total_harga", 0))

    ikon_stack, icon_ref, dots_ref = _ikon_sukses()

    kartu_ringkasan = ft.Container(
        bgcolor=SUMMARY_BG,
        border_radius=16,
        padding=ft.Padding.symmetric(horizontal=16, vertical=14),
        content=ft.Column(
            spacing=11,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("No. Pesanan", size=12, color=TEXT_MUTED),
                        ft.Text(
                            f"#{order_id}",
                            size=12.5,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Sumber", size=12, color=TEXT_MUTED),
                        ft.Container(
                            bgcolor=CARD_BG,
                            border=ft.Border.all(1, OFFLINE_PILL_BORDER),
                            border_radius=12,
                            padding=ft.Padding.symmetric(horizontal=12, vertical=3),
                            content=ft.Text(
                                sumber,
                                size=11.5,
                                weight=ft.FontWeight.W_500,
                                color=TEXT_DARK,
                            ),
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Waktu masuk", size=12, color=TEXT_MUTED),
                        ft.Text(
                            jam_masuk,
                            size=12.5,
                            weight=ft.FontWeight.W_500,
                            color=TEXT_DARK,
                        ),
                    ],
                ),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Text("Item", size=12, color=TEXT_MUTED),
                        ft.Container(width=14),
                        ft.Text(
                            item_ringkas,
                            expand=True,
                            size=11.5,
                            weight=ft.FontWeight.W_500,
                            color=TEXT_DARK,
                            text_align=ft.TextAlign.RIGHT,
                            max_lines=2,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                    ],
                ),
                ft.Container(height=1, bgcolor=DIVIDER_SOFT),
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
                            _format_rp_padat(total_harga),
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ],
                ),
            ],
        ),
    )

    btn_lihat_antrean = ft.Container(
        height=46,
        border_radius=23,
        bgcolor=ORDER_GREEN,
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["popup_lihat_antrean"],
        content=ft.Row(
            spacing=7,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Lihat Antrean",
                    size=13.5,
                    weight=ft.FontWeight.W_600,
                    color=CARD_BG,
                ),
                ft.Icon(ft.Icons.ARROW_FORWARD, size=17, color=CARD_BG),
            ],
        ),
    )

    btn_tambah_lagi = ft.Container(
        height=46,
        border_radius=23,
        bgcolor=CARD_BG,
        border=ft.Border.all(1.2, ORDER_GREEN),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["popup_tambah_lagi"],
        content=ft.Text(
            "Tambah Pesanan Lagi",
            size=13.5,
            weight=ft.FontWeight.W_600,
            color=ORDER_GREEN,
        ),
    )

    konten = [
        ft.Container(height=14),
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[ikon_stack],
        ),
        ft.Container(height=8),
        ft.Text(
            "Pesanan Tersimpan",
            font_family=FONT_HEADER,
            size=22,
            weight=ft.FontWeight.BOLD,
            color=TEXT_DARK,
            text_align=ft.TextAlign.CENTER,
        ),
        ft.Container(height=4),
        ft.Text(
            "Pesanan offline sudah masuk ke antrean.",
            size=12.5,
            color=TEXT_MUTED,
            text_align=ft.TextAlign.CENTER,
        ),
        ft.Container(height=18),
        kartu_ringkasan,
        ft.Container(height=18),
        btn_lihat_antrean,
        ft.Container(height=10),
        btn_tambah_lagi,
    ]
    return _bungkus_sheet(
        konten,
        callbacks["popup_tambah_lagi"],
        icon_ref,
        dots_ref,
        "sukses",
    )


def _build_popup_gagal(data: dict, callbacks: dict) -> tuple[ft.Stack, dict]:
    alasan_raw = data.get("alasan") or [
        "Koneksi internet terputus",
        "Server sedang sibuk",
    ]
    alasan_list = [str(a).strip() for a in alasan_raw if str(a).strip()]

    ikon_stack, icon_ref, dots_ref = _ikon_gagal()

    kotak_penyebab = ft.Container(
        bgcolor=CARD_BG,
        border=ft.Border.all(1, ERROR_BOX_BORDER),
        border_radius=10,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Stack(
            controls=[
                ft.Container(
                    padding=ft.Padding.only(left=18, right=14, top=14, bottom=14),
                    content=ft.Column(
                        spacing=6,
                        tight=True,
                        horizontal_alignment=ft.CrossAxisAlignment.START,
                        controls=[
                            ft.Row(
                                spacing=8,
                                tight=True,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.ERROR_OUTLINE,
                                        size=18,
                                        color=DANGER_RED,
                                    ),
                                    ft.Text(
                                        "Kemungkinan penyebab",
                                        size=12.5,
                                        weight=ft.FontWeight.BOLD,
                                        color=TEXT_DARK,
                                    ),
                                ],
                            ),
                            ft.Container(
                                padding=ft.Padding.only(left=26),
                                content=ft.Column(
                                    spacing=3,
                                    tight=True,
                                    controls=[
                                        ft.Text(teks, size=11.5, color=TEXT_MUTED)
                                        for teks in alasan_list
                                    ],
                                ),
                            ),
                        ],
                    ),
                ),
                ft.Container(
                    left=0,
                    top=0,
                    bottom=0,
                    width=4,
                    bgcolor=DANGER_RED,
                ),
            ],
        ),
    )

    btn_coba_lagi = ft.Container(
        height=46,
        border_radius=23,
        bgcolor=ORDER_GREEN,
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["popup_coba_lagi"],
        content=ft.Row(
            spacing=8,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.REFRESH, size=18, color=CARD_BG),
                ft.Text(
                    "Coba Lagi",
                    size=13.5,
                    weight=ft.FontWeight.W_600,
                    color=CARD_BG,
                ),
            ],
        ),
    )

    btn_kembali_form = ft.Container(
        height=40,
        border_radius=20,
        bgcolor=CARD_BG,
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["popup_kembali_ke_form"],
        content=ft.Text(
            "Kembali ke Form",
            size=13.5,
            weight=ft.FontWeight.W_600,
            color=TEXT_DARK,
        ),
    )

    konten = [
        ft.Container(height=16),
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[ikon_stack],
        ),
        ft.Container(height=10),
        ft.Text(
            "Pesanan Gagal Disimpan",
            font_family=FONT_HEADER,
            size=22,
            weight=ft.FontWeight.BOLD,
            color=TEXT_DARK,
            text_align=ft.TextAlign.CENTER,
        ),
        ft.Container(height=6),
        ft.Text(
            "Pesanan belum masuk antrean. Data yang\nkamu isi masih aman.",
            size=12.5,
            color=TEXT_MUTED,
            text_align=ft.TextAlign.CENTER,
        ),
        ft.Container(height=20),
        kotak_penyebab,
        ft.Container(height=22),
        btn_coba_lagi,
        ft.Container(height=8),
        btn_kembali_form,
    ]
    return _bungkus_sheet(
        konten,
        callbacks["popup_kembali_ke_form"],
        icon_ref,
        dots_ref,
        "gagal",
    )


def build_offline_popup(popup_data: dict, callbacks: dict) -> tuple[ft.Stack, dict]:
    tipe = str(popup_data.get("tipe", "sukses")).strip().lower()
    if tipe == "gagal":
        return _build_popup_gagal(popup_data, callbacks)
    return _build_popup_sukses(popup_data, callbacks)