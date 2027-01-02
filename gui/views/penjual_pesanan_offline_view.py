from datetime import datetime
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

SOFT_CREAM_PILL = "#F4EFE6"
GOLD_TOTAL_COLOR = "#8A6D22"
INPUT_BORDER = "#D5DBD7"
BTN_DISABLED_BG = "#85948B"
MINUS_DISABLED_COLOR = "#9BA19D"
ERROR_BG = "#FDE1DF"
ERROR_FG = "#B83933"


def _format_rp_padat(angka: int) -> str:
    return f"Rp{int(angka):,}".replace(",", ".")


def _kartu_info_sumber(jam_masuk: str) -> ft.Container:
    chip_sumber = ft.Container(
        expand=True,
        bgcolor=SOFT_CREAM_PILL,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=12, vertical=12),
        content=ft.Row(
            spacing=7,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.STOREFRONT_OUTLINED,
                    size=17,
                    color=ORDER_GREEN,
                ),
                ft.Text(
                    "Sumber: Offline",
                    size=11.5,
                    weight=ft.FontWeight.W_600,
                    color=ORDER_GREEN,
                ),
            ],
        ),
    )

    chip_waktu = ft.Container(
        expand=True,
        bgcolor=SOFT_CREAM_PILL,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        content=ft.Row(
            spacing=7,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.SCHEDULE,
                    size=17,
                    color=ORDER_GREEN,
                ),
                ft.Text(
                    f"Waktu masuk:\n{jam_masuk}",
                    size=11.5,
                    weight=ft.FontWeight.W_600,
                    color=ORDER_GREEN,
                ),
            ],
        ),
    )

    return ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=14, vertical=14),
        content=ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[chip_sumber, chip_waktu],
        ),
    )


def build_pesanan_offline_view(
    state: dict,
    callbacks: dict,
    bottom_nav_area: ft.Container,
) -> list:
    form = state.setdefault("offline_form", {})
    if not form.get("jam_masuk"):
        form["jam_masuk"] = datetime.now().strftime("%H:%M")
    filter_aktif = form.get("filter", "Semua")
    qty_map = form.setdefault("qty", {})

    daftar_menu = state.get("penjual_menu") or []
    menu_tersedia = [m for m in daftar_menu if bool(m.get("tersedia", True))]

    kategori_options = ["Semua", "Makanan", "Minuman", "Snack"]
    if any(m.get("kategori") == "Paket" for m in menu_tersedia):
        kategori_options.append("Paket")

    if filter_aktif not in kategori_options:
        filter_aktif = "Semua"
        form["filter"] = "Semua"

    if filter_aktif == "Semua":
        menu_tampil = menu_tersedia
    else:
        menu_tampil = [m for m in menu_tersedia if m.get("kategori") == filter_aktif]

    # === Footer Sticky refs (di-update in-place biar scroll & catatan tidak reset) ===
    lbl_total_item = ft.Text("0 item", size=11.5, color=TEXT_MUTED)
    lbl_total_harga = ft.Text(
        "Total Rp0",
        size=15.5,
        weight=ft.FontWeight.BOLD,
        color=GOLD_TOTAL_COLOR,
    )
    btn_simpan = ft.Container(
        bgcolor=BTN_DISABLED_BG,
        border_radius=24,
        padding=ft.Padding.symmetric(horizontal=22, vertical=13),
        on_click=callbacks["simpan_pesanan_offline"],
        content=ft.Text(
            "Simpan Pesanan",
            size=12.5,
            weight=ft.FontWeight.W_600,
            color=CARD_BG,
        ),
    )
    error_text = ft.Text(
        str(form.get("error") or ""),
        size=11.5,
        color=ERROR_FG,
        text_align=ft.TextAlign.CENTER,
    )
    error_banner = ft.Container(
        visible=bool(form.get("error")),
        bgcolor=ERROR_BG,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        content=error_text,
    )

    def _hitung_total() -> tuple[int, int]:
        total_item = 0
        total_harga = 0
        for item in menu_tersedia:
            q = int(qty_map.get(item["id"], 0))
            if q > 0:
                total_item += q
                total_harga += q * int(item.get("harga", 0))
        return total_item, total_harga

    def _refresh_footer(do_update: bool = True):
        total_item, total_harga = _hitung_total()
        lbl_total_item.value = f"{total_item} item"
        lbl_total_harga.value = f"Total {_format_rp_padat(total_harga)}"
        btn_simpan.bgcolor = ORDER_GREEN if total_item > 0 else BTN_DISABLED_BG
        if total_item > 0 and error_banner.visible:
            form["error"] = None
            error_banner.visible = False
            if do_update:
                error_banner.update()
        if do_update:
            lbl_total_item.update()
            lbl_total_harga.update()
            btn_simpan.update()

    _refresh_footer(do_update=False)

    # === Filter Chips ===
    chips = []
    for kat in kategori_options:
        aktif = kat == filter_aktif
        chips.append(
            ft.Container(
                bgcolor=ORDER_GREEN if aktif else CARD_BG,
                border=None if aktif else ft.Border.all(1, BORDER_LIGHT),
                border_radius=20,
                padding=ft.Padding.symmetric(horizontal=13, vertical=7),
                on_click=lambda e, k=kat: callbacks["pilih_filter_offline"](k),
                content=ft.Text(
                    kat,
                    size=11.5,
                    weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
                    color=CARD_BG if aktif else "#3C423E",
                ),
            )
        )

    baris_chip = ft.Row(
        spacing=7,
        scroll=ft.ScrollMode.AUTO,
        controls=chips,
    )

    # === Daftar Kartu Menu dengan Stepper ===
    qty_refs = {}

    def _ubah_qty(menu_id: int, delta: int):
        sekarang = int(qty_map.get(menu_id, 0))
        baru = max(0, min(99, sekarang + delta))
        if baru == sekarang:
            return
        if baru == 0:
            qty_map.pop(menu_id, None)
        else:
            qty_map[menu_id] = baru

        lbl_qty, ico_minus = qty_refs[menu_id]
        lbl_qty.value = str(baru)
        ico_minus.color = MINUS_DISABLED_COLOR if baru == 0 else ORDER_GREEN
        lbl_qty.update()
        ico_minus.update()

        _refresh_footer(do_update=True)

    kartu_menu_list = []
    for item in menu_tampil:
        mid = item["id"]
        qty_awal = int(qty_map.get(mid, 0))

        ico_minus = ft.Icon(
            ft.Icons.REMOVE,
            size=16,
            color=MINUS_DISABLED_COLOR if qty_awal == 0 else ORDER_GREEN,
        )
        lbl_qty = ft.Text(
            str(qty_awal),
            size=13,
            weight=ft.FontWeight.BOLD,
            color=TEXT_DARK,
            text_align=ft.TextAlign.CENTER,
        )
        qty_refs[mid] = (lbl_qty, ico_minus)

        btn_minus = ft.Container(
            width=30,
            height=30,
            border_radius=15,
            bgcolor=CARD_BG,
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=4,
                color=ft.Colors.with_opacity(0.08, "#000000"),
                offset=ft.Offset(0, 1),
            ),
            alignment=ft.Alignment.CENTER,
            on_click=lambda e, menu_id=mid: _ubah_qty(menu_id, -1),
            content=ico_minus,
        )

        btn_plus = ft.Container(
            width=30,
            height=30,
            border_radius=15,
            bgcolor=ORDER_GREEN,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e, menu_id=mid: _ubah_qty(menu_id, 1),
            content=ft.Icon(ft.Icons.ADD, size=16, color=CARD_BG),
        )

        stepper = ft.Container(
            bgcolor=SOFT_CREAM_PILL,
            border_radius=20,
            padding=ft.Padding.all(4),
            content=ft.Row(
                spacing=2,
                tight=True,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    btn_minus,
                    ft.Container(width=28, content=lbl_qty),
                    btn_plus,
                ],
            ),
        )

        kartu_menu_list.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=20,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=18, vertical=16),
                content=ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Column(
                            expand=True,
                            spacing=3,
                            tight=True,
                            horizontal_alignment=ft.CrossAxisAlignment.START,
                            controls=[
                                ft.Text(
                                    item["nama"],
                                    size=14.5,
                                    weight=ft.FontWeight.W_600,
                                    color=TEXT_DARK,
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                ft.Text(
                                    _format_rp_padat(item["harga"]),
                                    size=12.5,
                                    color="#5D625E",
                                ),
                            ],
                        ),
                        ft.Container(width=10),
                        stepper,
                    ],
                ),
            )
        )

    if not kartu_menu_list:
        kartu_menu_list.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=20,
                shadow=soft_shadow(),
                padding=ft.Padding.symmetric(horizontal=20, vertical=24),
                content=ft.Column(
                    spacing=6,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.RESTAURANT_MENU, size=26, color=TEXT_MUTED),
                        ft.Text(
                            f"Tidak ada menu tersedia di kategori {filter_aktif}.",
                            size=12.5,
                            weight=ft.FontWeight.W_600,
                            color=TEXT_DARK,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
            )
        )

    # === Catatan ===
    def _on_catatan_change(e):
        form["catatan"] = e.control.value or ""

    section_catatan = ft.Column(
        spacing=6,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Catatan (opsional)",
                size=12,
                weight=ft.FontWeight.W_600,
                color=ORDER_GREEN,
            ),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=14,
                border=ft.Border.all(1, INPUT_BORDER),
                padding=ft.Padding.symmetric(horizontal=14, vertical=4),
                content=ft.TextField(
                    value=str(form.get("catatan", "")),
                    hint_text="Contoh: Tidak pedas, bungkus terpisah...",
                    hint_style=ft.TextStyle(color="#9AA09C", size=12.5),
                    border=ft.InputBorder.NONE,
                    multiline=True,
                    min_lines=1,
                    max_lines=3,
                    content_padding=ft.Padding.symmetric(vertical=9, horizontal=0),
                    text_size=12.5,
                    color=TEXT_DARK,
                    cursor_color=ORDER_GREEN,
                    on_change=_on_catatan_change,
                ),
            ),
        ],
    )

    # === Pasang Sticky Bottom Bar ===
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
                        spacing=8,
                        tight=True,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=[
                            error_banner,
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Column(
                                        spacing=1,
                                        tight=True,
                                        horizontal_alignment=ft.CrossAxisAlignment.START,
                                        controls=[lbl_total_item, lbl_total_harga],
                                    ),
                                    btn_simpan,
                                ],
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    return [
        ft.Container(height=4),
        ft.Column(
            spacing=3,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Text(
                    "Pesanan Offline",
                    font_family=FONT_HEADER,
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Text(
                    "Catat pesanan dari kasir",
                    size=12.5,
                    color=TEXT_MUTED,
                ),
            ],
        ),
        _kartu_info_sumber(form["jam_masuk"]),
        baris_chip,
        *kartu_menu_list,
        section_catatan,
        ft.Container(height=16),
    ]