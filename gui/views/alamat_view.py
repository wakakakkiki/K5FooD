import os
import flet as ft

from gui.theme import (
    ASSETS_DIR,
    CARD_BG,
    ORDER_GREEN,
    PRIMARY_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)

GOLD_RING = "#B6933A"
GOLD_DOT = "#E9DD79"
GOLD_DARK = "#8B6718"
GOLD_PIN = "#F3D37A"
CREAM_ICON_BG = "#FAF1D6"
OTHER_ICON_BG = "#EEF0EC"
CHIP_NOTE_BG = "#F2F1EC"
DIVIDER_COLOR = "#E7E5DE"
DANGER_RED = "#C62828"
DANGER_BG = "#FCEEEE"
SWITCH_OFF_BG = "#D8D6D0"


def _resolve_avatar_src(state: dict) -> str | None:
    path = state.get("profile_avatar_path")
    if path and os.path.exists(path):
        return path
    for nama in ("image/avatar.jpg", "image/avatar.png"):
        if os.path.exists(os.path.join(ASSETS_DIR, nama)):
            return nama
    return None


def _icon_for_label(label: str):
    low = (label or "").lower()
    if "kantor" in low:
        return ft.Icons.WORK_OUTLINE
    if "kos" in low or "rumah" in low:
        return ft.Icons.HOME_OUTLINED
    return ft.Icons.BOOKMARK_BORDER


def _avatar_section(state: dict, callbacks: dict) -> ft.Column:
    src = _resolve_avatar_src(state)
    foto = (
        ft.Image(src=src, width=96, height=96, fit=ft.BoxFit.COVER)
        if src
        else ft.Icon(ft.Icons.PERSON, size=44, color="#F3E5C0")
    )

    lingkaran_foto = ft.Stack(
        width=110,
        height=110,
        controls=[
            ft.Container(
                width=106,
                height=106,
                border_radius=53,
                border=ft.Border.all(3, GOLD_RING),
                padding=ft.Padding.all(3),
                bgcolor=CARD_BG,
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["pilih_foto_profile"],
                content=ft.Container(
                    width=96,
                    height=96,
                    border_radius=48,
                    bgcolor="#2B4C3B",
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    alignment=ft.Alignment.CENTER,
                    content=foto,
                ),
            ),
            ft.Container(
                right=2,
                bottom=4,
                width=30,
                height=30,
                border_radius=15,
                bgcolor=ORDER_GREEN,
                border=ft.Border.all(2.5, CARD_BG),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["pilih_foto_profile"],
                content=ft.Icon(
                    ft.Icons.CAMERA_ALT_OUTLINED,
                    size=15,
                    color=CARD_BG,
                ),
            ),
        ],
    )

    return ft.Column(
        spacing=4,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            lingkaran_foto,
            ft.Container(height=2),
            ft.Container(
                on_click=callbacks["pilih_foto_profile"],
                content=ft.Text(
                    "Ganti foto",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
            ),
            ft.Text(
                "Format JPG atau PNG, maks. 5MB",
                size=11,
                color=TEXT_MUTED,
            ),
        ],
    )


def _action_btn(icon_name, label: str, color: str, on_click) -> ft.Container:
    return ft.Container(
        expand=True,
        padding=ft.Padding.symmetric(vertical=11),
        alignment=ft.Alignment.CENTER,
        on_click=on_click,
        content=ft.Row(
            tight=True,
            spacing=5,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(icon_name, size=15.5, color=color),
                ft.Text(
                    label,
                    size=12,
                    weight=ft.FontWeight.W_600,
                    color=color,
                ),
            ],
        ),
    )


def _confirm_hapus_strip(alamat_id: str, callbacks: dict) -> ft.Container:
    return ft.Container(
        bgcolor=DANGER_BG,
        border_radius=14,
        padding=ft.Padding.symmetric(horizontal=12, vertical=10),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Hapus alamat ini?",
                    size=12,
                    weight=ft.FontWeight.W_600,
                    color=DANGER_RED,
                ),
                ft.Row(
                    tight=True,
                    spacing=8,
                    controls=[
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                            border_radius=10,
                            bgcolor=CARD_BG,
                            on_click=callbacks["batal_hapus_alamat"],
                            content=ft.Text(
                                "Batal",
                                size=11.5,
                                weight=ft.FontWeight.W_600,
                                color=TEXT_DARK,
                            ),
                        ),
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                            border_radius=10,
                            bgcolor=DANGER_RED,
                            on_click=lambda e, aid=alamat_id: callbacks["konfirmasi_hapus_alamat"](aid),
                            content=ft.Text(
                                "Ya, Hapus",
                                size=11.5,
                                weight=ft.FontWeight.BOLD,
                                color=CARD_BG,
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )


def _kartu_alamat(
    item: dict,
    is_utama: bool,
    sedang_konfirmasi_hapus: bool,
    callbacks: dict,
) -> ft.Column:
    aid = item["id"]
    judul_row = [
        ft.Text(
            item.get("label", "Alamat"),
            size=14.5,
            weight=ft.FontWeight.BOLD,
            color=ORDER_GREEN,
        )
    ]
    if is_utama:
        judul_row.append(
            ft.Container(
                padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                border_radius=10,
                bgcolor=ORDER_GREEN,
                content=ft.Text(
                    "UTAMA",
                    size=9.5,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
            )
        )

    info_lines = [
        ft.Row(
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=judul_row,
        ),
        ft.Text(
            item.get("penerima", ""),
            size=12.5,
            color="#3B423D",
        ),
        ft.Container(height=2),
        ft.Text(
            item.get("alamat", ""),
            size=11.5,
            color="#4C524E",
        ),
    ]

    catatan = (item.get("catatan") or "").strip()
    if catatan:
        info_lines.append(
            ft.Container(
                padding=ft.Padding.only(top=4),
                content=ft.Container(
                    padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                    border_radius=8,
                    bgcolor=CHIP_NOTE_BG,
                    content=ft.Row(
                        tight=True,
                        spacing=6,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(ft.Icons.APARTMENT, size=13.5, color="#555854"),
                            ft.Text(
                                catatan,
                                size=11,
                                color="#555854",
                            ),
                        ],
                    ),
                ),
            )
        )

    header_card = ft.Row(
        spacing=12,
        vertical_alignment=ft.CrossAxisAlignment.START,
        controls=[
            ft.Container(
                width=44,
                height=44,
                border_radius=22,
                bgcolor=CREAM_ICON_BG if is_utama else OTHER_ICON_BG,
                alignment=ft.Alignment.CENTER,
                content=ft.Icon(
                    ft.Icons.LOCATION_ON_OUTLINED
                    if is_utama
                    else _icon_for_label(item.get("label", "")),
                    size=21,
                    color="#9C741A" if is_utama else ORDER_GREEN,
                ),
            ),
            ft.Column(
                expand=True,
                spacing=2,
                tight=True,
                controls=info_lines,
            ),
        ],
    )

    if is_utama:
        action_bar = ft.Container(
            bgcolor=CARD_BG,
            border_radius=12,
            border=ft.Border.all(1, "#F0EFEA"),
            content=ft.Row(
                spacing=0,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    _action_btn(
                        ft.Icons.EDIT_OUTLINED,
                        "Ubah",
                        ORDER_GREEN,
                        lambda e, id_val=aid: callbacks["buka_alamat_form"](id_val),
                    ),
                    ft.Container(width=1, height=20, bgcolor=DIVIDER_COLOR),
                    _action_btn(
                        ft.Icons.DELETE_OUTLINE,
                        "Hapus",
                        DANGER_RED,
                        lambda e, id_val=aid: callbacks["minta_hapus_alamat"](id_val),
                    ),
                ],
            ),
        )
    else:
        action_bar = ft.Container(
            padding=ft.Padding.only(top=4),
            content=ft.Row(
                spacing=0,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    _action_btn(
                        ft.Icons.CHECK_CIRCLE_OUTLINE,
                        "Jadikan Utama",
                        ORDER_GREEN,
                        lambda e, id_val=aid: callbacks["jadikan_alamat_utama"](id_val),
                    ),
                    ft.Container(width=1, height=18, bgcolor=DIVIDER_COLOR),
                    _action_btn(
                        ft.Icons.EDIT_OUTLINED,
                        "Ubah",
                        ORDER_GREEN,
                        lambda e, id_val=aid: callbacks["buka_alamat_form"](id_val),
                    ),
                    ft.Container(width=1, height=18, bgcolor=DIVIDER_COLOR),
                    _action_btn(
                        ft.Icons.DELETE_OUTLINE,
                        "Hapus",
                        DANGER_RED,
                        lambda e, id_val=aid: callbacks["minta_hapus_alamat"](id_val),
                    ),
                ],
            ),
        )

    card = ft.Container(
        bgcolor=CARD_BG if is_utama else "#FBFBF9",
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.all(14),
        content=ft.Column(
            spacing=12 if is_utama else 8,
            tight=True,
            controls=[header_card, action_bar],
        ),
    )

    items = [card]
    if sedang_konfirmasi_hapus:
        items.append(_confirm_hapus_strip(aid, callbacks))
    return ft.Column(spacing=6, tight=True, controls=items)


def build_alamat_view(
    state: dict,
    info_area: ft.Container,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    daftar = state.get("alamat_list", [])
    aktif_id = state.get("alamat_id")
    hapus_id = state.get("hapus_alamat_id")

    utama = next((a for a in daftar if a["id"] == aktif_id), None)
    if utama is None and daftar:
        utama = daftar[0]
        aktif_id = utama["id"]
    lainnya = [a for a in daftar if a["id"] != aktif_id]

    detail_bottom_area.bgcolor = CARD_BG
    detail_bottom_area.padding = ft.Padding.only(left=20, right=20, top=12, bottom=14)
    detail_bottom_area.content = ft.Container(
        height=48,
        border_radius=24,
        bgcolor=ORDER_GREEN,
        shadow=soft_shadow(),
        alignment=ft.Alignment.CENTER,
        on_click=lambda e: callbacks["buka_alamat_form"](None),
        content=ft.Row(
            tight=True,
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.ADD, size=19, color=GOLD_DOT),
                ft.Text(
                    "Tambah Alamat Baru",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color=CARD_BG,
                ),
            ],
        ),
    )

    top_bar = ft.Row(
        alignment=ft.MainAxisAlignment.START,
        controls=[
            ft.Container(
                width=42,
                height=42,
                border_radius=21,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["tutup_alamat"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            ),
        ],
    )

    controls = [
        top_bar,
        _avatar_section(state, callbacks),
        info_area,
        ft.Container(height=4),
    ]

    if utama is not None:
        controls.append(
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        "ALAMAT UTAMA",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color="#737672",
                    ),
                    ft.Row(
                        tight=True,
                        spacing=5,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                width=7,
                                height=7,
                                border_radius=4,
                                bgcolor=GOLD_DARK,
                            ),
                            ft.Text(
                                "Aktif Saat Ini",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=GOLD_DARK,
                            ),
                        ],
                    ),
                ],
            )
        )
        controls.append(
            _kartu_alamat(
                utama,
                is_utama=True,
                sedang_konfirmasi_hapus=(hapus_id == utama["id"]),
                callbacks=callbacks,
            )
        )

    controls.append(ft.Container(height=2))
    controls.append(
        ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "ALAMAT LAINNYA",
                    size=11,
                    weight=ft.FontWeight.BOLD,
                    color="#737672",
                ),
                ft.Text(
                    f"{len(lainnya)} Alamat",
                    size=11,
                    weight=ft.FontWeight.W_600,
                    color="#626863",
                ),
            ],
        )
    )

    if lainnya:
        for item in lainnya:
            controls.append(
                _kartu_alamat(
                    item,
                    is_utama=False,
                    sedang_konfirmasi_hapus=(hapus_id == item["id"]),
                    callbacks=callbacks,
                )
            )
    else:
        controls.append(
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=16,
                padding=ft.Padding.all(16),
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    "Belum ada alamat lain tersimpan.",
                    size=12,
                    color=TEXT_MUTED,
                ),
            )
        )

    controls.append(ft.Container(height=8))
    return controls


# ============================================================
# Halaman Form Ubah / Tambah Alamat
# ============================================================


def _map_preview_card(state: dict, callbacks: dict) -> ft.Container:
    dx = state.get("map_pin_dx", 0)
    dy = state.get("map_pin_dy", 0)
    hint_teks = state.get("map_hint", "Geser peta untuk atur titik")

    peta_dekor = ft.Stack(
        expand=True,
        controls=[
            # Blok taman hijau lembut
            ft.Container(
                left=36,
                bottom=14,
                width=92,
                height=74,
                border_radius=37,
                bgcolor="#E2ECE1",
            ),
            ft.Container(
                right=18,
                top=-18,
                width=110,
                height=96,
                border_radius=48,
                bgcolor="#E8EEE6",
            ),
            # Garis jalan dekoratif
            ft.Container(
                left=-20,
                right=-20,
                top=64,
                height=14,
                bgcolor="#D6DAD3",
                rotate=0.14,
            ),
            ft.Container(
                left=-20,
                right=-20,
                top=128,
                height=24,
                bgcolor="#F7F8F4",
                rotate=-0.04,
            ),
            ft.Container(
                left=178,
                top=-10,
                bottom=-10,
                width=11,
                bgcolor="#D6DAD3",
                rotate=-0.22,
            ),
            ft.Container(
                left=72,
                top=-10,
                width=8,
                height=90,
                bgcolor="#E5E8E2",
                rotate=0.35,
            ),
            # Pin lokasi tengah (bisa digeser via pan drag)
            ft.Container(
                alignment=ft.Alignment.CENTER,
                content=ft.Container(
                    margin=ft.Margin.only(
                        left=max(0, dx * 2),
                        right=max(0, -dx * 2),
                        top=max(0, dy * 2),
                        bottom=max(0, -dy * 2) + 14,
                    ),
                    content=ft.Stack(
                        width=46,
                        height=46,
                        alignment=ft.Alignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.LOCATION_ON,
                                size=46,
                                color=ORDER_GREEN,
                            ),
                            ft.Container(
                                margin=ft.Margin.only(bottom=11),
                                width=12,
                                height=12,
                                border_radius=6,
                                bgcolor=GOLD_PIN,
                            ),
                        ],
                    ),
                ),
            ),
        ],
    )

    return ft.Container(
        height=196,
        bgcolor="#F0F2EC",
        border_radius=22,
        shadow=soft_shadow(),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Stack(
            expand=True,
            controls=[
                ft.GestureDetector(
                    on_pan_update=callbacks["geser_peta_alamat"],
                    content=ft.Container(expand=True, content=peta_dekor),
                ),
                # Tombol back overlay
                ft.Container(
                    left=12,
                    top=12,
                    width=40,
                    height=40,
                    border_radius=20,
                    bgcolor=CARD_BG,
                    shadow=soft_shadow(),
                    alignment=ft.Alignment.CENTER,
                    on_click=callbacks["tutup_alamat_form"],
                    content=ft.Icon(ft.Icons.ARROW_BACK, size=19, color=TEXT_DARK),
                ),
                # Hint pill tengah atas
                ft.Container(
                    top=14,
                    left=64,
                    right=64,
                    alignment=ft.Alignment.TOP_CENTER,
                    content=ft.Container(
                        padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                        border_radius=18,
                        bgcolor="#F5FFFFFF",
                        shadow=soft_shadow(),
                        content=ft.Row(
                            tight=True,
                            spacing=6,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.TOUCH_APP_OUTLINED,
                                    size=15,
                                    color=ORDER_GREEN,
                                ),
                                ft.Text(
                                    hint_teks,
                                    size=11,
                                    weight=ft.FontWeight.W_600,
                                    color=TEXT_DARK,
                                ),
                            ],
                        ),
                    ),
                ),
                # Pill Gunakan Lokasi Saya
                ft.Container(
                    left=12,
                    bottom=12,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=7),
                    border_radius=18,
                    bgcolor=CARD_BG,
                    shadow=soft_shadow(),
                    on_click=callbacks["gunakan_lokasi_saya"],
                    content=ft.Row(
                        tight=True,
                        spacing=5,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.MY_LOCATION,
                                size=14.5,
                                color=ORDER_GREEN,
                            ),
                            ft.Text(
                                "Gunakan Lokasi Saya",
                                size=11,
                                weight=ft.FontWeight.W_600,
                                color=TEXT_DARK,
                            ),
                        ],
                    ),
                ),
                # Pill Ubah di Peta
                ft.Container(
                    right=12,
                    bottom=12,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=7),
                    border_radius=18,
                    bgcolor=CARD_BG,
                    shadow=soft_shadow(),
                    on_click=callbacks["ubah_di_peta"],
                    content=ft.Row(
                        tight=True,
                        spacing=4,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                "Ubah di Peta",
                                size=11,
                                weight=ft.FontWeight.W_600,
                                color=ORDER_GREEN,
                            ),
                            ft.Icon(
                                ft.Icons.ARROW_FORWARD,
                                size=13.5,
                                color=GOLD_DARK,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )


def _label_chip(judul: str, icon_name, aktif: bool, on_click) -> ft.Container:
    return ft.Container(
        expand=True,
        height=40,
        border_radius=20,
        bgcolor=ORDER_GREEN if aktif else CARD_BG,
        shadow=None if aktif else soft_shadow(),
        alignment=ft.Alignment.CENTER,
        on_click=on_click,
        content=ft.Row(
            tight=True,
            spacing=6,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    icon_name,
                    size=16,
                    color=CARD_BG if aktif else TEXT_DARK,
                ),
                ft.Text(
                    judul,
                    size=12.5,
                    weight=ft.FontWeight.BOLD if aktif else ft.FontWeight.W_600,
                    color=CARD_BG if aktif else TEXT_DARK,
                ),
            ],
        ),
    )


def _form_input_group(
    label: str,
    icon_name,
    field: ft.TextField,
    helper_text: str | None = None,
    min_height: int = 50,
    align_top: bool = False,
) -> ft.Column:
    controls = [
        ft.Text(
            label,
            size=12.5,
            weight=ft.FontWeight.BOLD,
            color=TEXT_DARK,
        ),
        ft.Container(
            bgcolor=CARD_BG,
            border_radius=16,
            shadow=soft_shadow(),
            padding=ft.Padding.symmetric(horizontal=14, vertical=6 if align_top else 2),
            height=None if align_top else min_height,
            alignment=ft.Alignment.CENTER if not align_top else ft.Alignment.TOP_LEFT,
            content=ft.Row(
                spacing=10,
                vertical_alignment=(
                    ft.CrossAxisAlignment.START
                    if align_top
                    else ft.CrossAxisAlignment.CENTER
                ),
                controls=[
                    ft.Container(
                        padding=ft.Padding.only(top=8 if align_top else 0),
                        content=ft.Icon(icon_name, size=19, color="#6B706C"),
                    ),
                    ft.Container(expand=True, content=field),
                ],
            ),
        ),
    ]
    if helper_text:
        controls.append(
            ft.Text(
                helper_text,
                size=11,
                color=TEXT_MUTED,
            )
        )
    return ft.Column(spacing=6, tight=True, controls=controls)


def _toggle_switch(aktif: bool, on_click) -> ft.Container:
    return ft.Container(
        width=48,
        height=28,
        border_radius=14,
        bgcolor=ORDER_GREEN if aktif else SWITCH_OFF_BG,
        padding=ft.Padding.symmetric(horizontal=3),
        on_click=on_click,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.END if aktif else ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=22,
                    height=22,
                    border_radius=11,
                    bgcolor=CARD_BG,
                )
            ],
        ),
    )


def build_alamat_form_view(
    state: dict,
    info_area: ft.Container,
    penerima_field: ft.TextField,
    hp_field: ft.TextField,
    alamat_field: ft.TextField,
    catatan_field: ft.TextField,
    detail_bottom_area: ft.Container,
    callbacks: dict,
) -> list:
    is_edit = state.get("alamat_form_id") is not None
    label_aktif = state.get("alamat_form_label", "Rumah")
    jadikan_utama = state.get("alamat_form_utama", False)
    confirm_hapus = state.get("confirm_hapus_form", False)

    bottom_controls = [
        ft.Container(
            height=50,
            border_radius=25,
            bgcolor=ORDER_GREEN,
            shadow=soft_shadow(),
            alignment=ft.Alignment.CENTER,
            on_click=callbacks["simpan_alamat_form"],
            content=ft.Row(
                tight=True,
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        "Simpan Alamat",
                        size=14.5,
                        weight=ft.FontWeight.BOLD,
                        color=CARD_BG,
                    ),
                    ft.Container(
                        width=6,
                        height=6,
                        border_radius=3,
                        bgcolor=GOLD_DOT,
                    ),
                ],
            ),
        ),
    ]

    if is_edit:
        if confirm_hapus:
            bottom_controls.append(
                ft.Container(
                    bgcolor=DANGER_BG,
                    border_radius=12,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                "Yakin hapus alamat ini?",
                                size=12,
                                weight=ft.FontWeight.W_600,
                                color=DANGER_RED,
                            ),
                            ft.Row(
                                tight=True,
                                spacing=8,
                                controls=[
                                    ft.Container(
                                        padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                                        border_radius=10,
                                        bgcolor=CARD_BG,
                                        on_click=callbacks["batal_hapus_alamat_form"],
                                        content=ft.Text("Batal", size=11.5, color=TEXT_DARK),
                                    ),
                                    ft.Container(
                                        padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                                        border_radius=10,
                                        bgcolor=DANGER_RED,
                                        on_click=callbacks["konfirmasi_hapus_alamat_form"],
                                        content=ft.Text(
                                            "Hapus",
                                            size=11.5,
                                            weight=ft.FontWeight.BOLD,
                                            color=CARD_BG,
                                        ),
                                    ),
                                ],
                            ),
                        ],
                    ),
                )
            )
        else:
            bottom_controls.append(
                ft.Container(
                    alignment=ft.Alignment.CENTER,
                    padding=ft.Padding.symmetric(vertical=2),
                    on_click=callbacks["minta_hapus_alamat_form"],
                    content=ft.Text(
                        "Hapus Alamat Ini",
                        size=13,
                        weight=ft.FontWeight.W_600,
                        color=DANGER_RED,
                    ),
                )
            )

    detail_bottom_area.bgcolor = CARD_BG
    detail_bottom_area.padding = ft.Padding.only(left=20, right=20, top=12, bottom=14)
    detail_bottom_area.content = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=bottom_controls,
    )

    label_section = ft.Column(
        spacing=8,
        tight=True,
        controls=[
            ft.Text(
                "LABEL ALAMAT",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#737672",
            ),
            ft.Row(
                spacing=10,
                controls=[
                    _label_chip(
                        "Rumah",
                        ft.Icons.HOME_OUTLINED,
                        label_aktif == "Rumah",
                        lambda e: callbacks["pilih_label_alamat"]("Rumah"),
                    ),
                    _label_chip(
                        "Kantor",
                        ft.Icons.APARTMENT,
                        label_aktif == "Kantor",
                        lambda e: callbacks["pilih_label_alamat"]("Kantor"),
                    ),
                    _label_chip(
                        "Lainnya",
                        ft.Icons.BOOKMARK_BORDER,
                        label_aktif == "Lainnya",
                        lambda e: callbacks["pilih_label_alamat"]("Lainnya"),
                    ),
                ],
            ),
        ],
    )

    utama_switch_card = ft.Container(
        bgcolor=CARD_BG,
        border_radius=18,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=16, vertical=14),
        on_click=callbacks["toggle_alamat_utama_form"],
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    expand=True,
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Jadikan Alamat Utama",
                            size=13.5,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                        ),
                        ft.Text(
                            "Alamat ini akan otomatis dipilih saat checkout",
                            size=11.5,
                            color=TEXT_MUTED,
                        ),
                    ],
                ),
                _toggle_switch(jadikan_utama, callbacks["toggle_alamat_utama_form"]),
            ],
        ),
    )

    return [
        _map_preview_card(state, callbacks),
        info_area,
        label_section,
        _form_input_group("Nama Penerima", ft.Icons.PERSON_OUTLINE, penerima_field),
        _form_input_group("No. HP", ft.Icons.PHONE_OUTLINED, hp_field),
        _form_input_group(
            "Alamat Lengkap",
            ft.Icons.LOCATION_ON_OUTLINED,
            alamat_field,
            align_top=True,
        ),
        _form_input_group(
            "Catatan Patokan / Detail",
            ft.Icons.EDIT_NOTE,
            catatan_field,
            helper_text="Contoh: nomor unit, warna pagar, atau patokan pengemudi",
        ),
        utama_switch_card,
        ft.Container(height=8),
    ]