import os

import flet as ft

from gui.theme import (
    ASSETS_DIR,
    CARD_BG,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
)
from gui.views.penjual_offline_popup import (
    DANGER_RED,
    ERROR_BOX_BORDER,
    SUMMARY_BG,
    _bungkus_sheet,
    _format_rp_padat,
    _ikon_gagal,
    _ikon_sukses,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TERSEDIA_BG = "#DCEEE1"
TERSEDIA_FG = "#1F6037"
HABIS_BG = "#EFEBE4"
HABIS_FG = "#5E5B56"
SECONDARY_BORDER = "#D8D4CA"


def _thumbnail_menu(foto: str | None) -> ft.Container:
    src = None
    if isinstance(foto, str) and foto.strip():
        kandidat = foto.strip()
        if kandidat.startswith(("http://", "https://")):
            src = kandidat
        elif os.path.isabs(kandidat) and os.path.exists(kandidat):
            src = kandidat
        else:
            abs_asset = os.path.join(BASE_DIR, ASSETS_DIR, kandidat)
            if os.path.exists(abs_asset):
                src = kandidat

    if src:
        return ft.Container(
            width=64,
            height=64,
            border_radius=12,
            bgcolor="#EAE6DE",
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Image(
                src=src,
                width=64,
                height=64,
                fit=ft.BoxFit.COVER,
            ),
        )

    return ft.Container(
        width=64,
        height=64,
        border_radius=12,
        bgcolor="#EFECE5",
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(
            ft.Icons.RESTAURANT_MENU_ROUNDED,
            size=26,
            color="#8A968E",
        ),
    )


def _build_popup_sukses(data: dict, callbacks: dict) -> tuple[ft.Stack, dict]:
    nama = str(data.get("nama", "Menu Baru"))
    harga = int(data.get("harga", 0))
    waktu_menit = int(data.get("waktu_menit", 10))
    tersedia = bool(data.get("tersedia", True))
    foto = data.get("foto")
    is_edit = bool(data.get("is_edit", False))

    judul = "Menu Berhasil Diperbarui" if is_edit else "Menu Berhasil Ditambahkan"
    subjudul = (
        "Perubahan menu sudah tampil di aplikasi pelanggan."
        if is_edit
        else "Menu sudah tampil di aplikasi pelanggan."
    )

    ikon_stack, icon_ref, dots_ref = _ikon_sukses()

    kartu_menu = ft.Container(
        bgcolor=SUMMARY_BG,
        border_radius=16,
        padding=ft.Padding.symmetric(horizontal=14, vertical=13),
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                _thumbnail_menu(foto),
                ft.Column(
                    expand=True,
                    spacing=3,
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Row(
                            spacing=8,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    nama,
                                    expand=True,
                                    size=13.5,
                                    weight=ft.FontWeight.BOLD,
                                    color=TEXT_DARK,
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                ft.Container(
                                    bgcolor=TERSEDIA_BG if tersedia else HABIS_BG,
                                    border_radius=12,
                                    padding=ft.Padding.symmetric(horizontal=10, vertical=3),
                                    content=ft.Text(
                                        "Tersedia" if tersedia else "Habis",
                                        size=10.5,
                                        weight=ft.FontWeight.W_600,
                                        color=TERSEDIA_FG if tersedia else HABIS_FG,
                                    ),
                                ),
                            ],
                        ),
                        ft.Text(
                            _format_rp_padat(harga),
                            size=14.5,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT_DARK,
                        ),
                        ft.Row(
                            spacing=4,
                            tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.SCHEDULE,
                                    size=13.5,
                                    color=TEXT_MUTED,
                                ),
                                ft.Text(
                                    f"± {waktu_menit} mnt",
                                    size=11.5,
                                    color=TEXT_MUTED,
                                ),
                            ],
                        ),
                    ],
                ),
            ],
        ),
    )

    btn_lihat_menu = ft.Container(
        height=46,
        border_radius=23,
        bgcolor=ORDER_GREEN,
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["menu_popup_lihat_menu"],
        content=ft.Row(
            spacing=7,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Lihat di Kelola Menu",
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
        border=ft.Border.all(1.2, SECONDARY_BORDER),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["menu_popup_tambah_lagi"],
        content=ft.Text(
            "Tambah Menu Lagi",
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
            judul,
            font_family=FONT_HEADER,
            size=21,
            weight=ft.FontWeight.BOLD,
            color=TEXT_DARK,
            text_align=ft.TextAlign.CENTER,
        ),
        ft.Container(height=4),
        ft.Text(
            subjudul,
            size=12.5,
            color=TEXT_MUTED,
            text_align=ft.TextAlign.CENTER,
        ),
        ft.Container(height=20),
        kartu_menu,
        ft.Container(height=22),
        btn_lihat_menu,
        ft.Container(height=10),
        btn_tambah_lagi,
    ]
    on_backdrop = (
        callbacks["menu_popup_lihat_menu"]
        if is_edit
        else callbacks["menu_popup_tambah_lagi"]
    )
    return _bungkus_sheet(konten, on_backdrop, icon_ref, dots_ref, "sukses")


def _build_popup_gagal(data: dict, callbacks: dict) -> tuple[ft.Stack, dict]:
    is_edit = bool(data.get("is_edit", False))
    alasan_raw = data.get("alasan") or [
        "Koneksi internet terputus",
        "Nama menu sudah dipakai",
        "Ukuran foto terlalu besar",
    ]
    alasan_list = [str(a).strip() for a in alasan_raw if str(a).strip()]

    subjudul = (
        "Perubahan belum disimpan. Data yang kamu isi masih\naman."
        if is_edit
        else "Menu belum ditambahkan. Data yang kamu isi masih\naman."
    )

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
        on_click=callbacks["menu_popup_coba_lagi"],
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
        on_click=callbacks["menu_popup_kembali_ke_form"],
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
            "Menu Gagal Disimpan",
            font_family=FONT_HEADER,
            size=22,
            weight=ft.FontWeight.BOLD,
            color=TEXT_DARK,
            text_align=ft.TextAlign.CENTER,
        ),
        ft.Container(height=6),
        ft.Text(
            subjudul,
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
        callbacks["menu_popup_kembali_ke_form"],
        icon_ref,
        dots_ref,
        "gagal",
    )


def build_menu_popup(popup_data: dict, callbacks: dict) -> tuple[ft.Stack, dict]:
    tipe = str(popup_data.get("tipe", "sukses")).strip().lower()
    if tipe == "gagal":
        return _build_popup_gagal(popup_data, callbacks)
    return _build_popup_sukses(popup_data, callbacks)