import asyncio
from datetime import datetime
import os

import flet as ft

from algorithms.dashboard_bridge import (
    SKENARIO_MAP,
    buat_data_pesanan_awal,
    ekspor_simulasi_csv as simpan_simulasi_csv,
    hitung_ringkasan_penjual,
    jalankan_simulasi_skenario,
)
from gui.theme import (
    ASSETS_DIR,
    BG_COLOR,
    BORDER_LIGHT,
    CARD_BG,
    FONT_HEADER,
    ORDER_GREEN,
    TEXT_DARK,
    soft_shadow,
)
from gui.views.penjual_antrean_view import build_antrean_penjual_view
from gui.views.penjual_dashboard_view import (
    PENJUAL_DOT_DIMASAK,
    PENJUAL_DOT_GOLD,
    build_dashboard_penjual_view,
)
from gui.views.penjual_detail_pesanan_view import (
    STATUS_STEPS,
    build_detail_pesanan_view,
)
from gui.views.penjual_hasil_view import build_hasil_penjual_view
from gui.views.penjual_menu_form_view import build_menu_form_view
from gui.views.penjual_menu_popup import build_menu_popup
from gui.views.penjual_menu_view import (
    build_menu_penjual_view,
    buat_data_menu_awal,
)
from gui.views.penjual_offline_popup import build_offline_popup
from gui.views.penjual_pesanan_offline_view import build_pesanan_offline_view
from gui.views.penjual_sidebar_view import build_penjual_sidebar

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PENJUAL_DOT_SIAP = "#3B6E8C"
HEADER_GOLD_TITLE = "#D9B55A"
HEADER_LIGHT_ICON = "#EAECE8"
SCROLL_THRESHOLD_HEADER = 125
MAX_FOTO_MENU_BYTES = 5 * 1024 * 1024


def _inputs_dari_skenario(skenario_id: str) -> dict:
    defaults = SKENARIO_MAP[skenario_id]["defaults"]
    return {
        "jumlah_pesanan": str(defaults["jumlah_pesanan"]),
        "persen_ojol": str(defaults["persen_ojol"]),
        "batas_toleransi": str(defaults["batas_toleransi"]),
        "seed": str(defaults["seed"]),
    }


def _state_awal_penjual() -> dict:
    skenario_awal = "kasus_a"
    defaults = SKENARIO_MAP[skenario_awal]["defaults"]
    return {
        "penjual_nama": "Wawan mks",
        "penjual_alamat": "Jl. Ir. H. Juanda No. 101, Kec. Coblong, Kota Bandung",
        "penjual_tab": "ringkasan",
        "penjual_status_filter": "baru",
        "antrean_filter": "semua",
        "penjual_metode": "FIFO",
        "header_scrolled": False,
        "show_penjual_menu": False,
        "show_metode_dropdown": False,
        "toast_seq": 0,
        "popup_seq": 0,
        "popup_closing": False,
        "penjual_pesanan": buat_data_pesanan_awal(),
        "penjual_menu": buat_data_menu_awal(),
        "menu_filter": "Semua",
        "menu_info": None,
        "menu_edit_id": None,
        "menu_form": {
            "nama": "",
            "deskripsi": "",
            "kategori": "Makanan",
            "harga": "",
            "waktu": "10",
            "tersedia": True,
            "badge": "Tanpa Badge",
            "foto": None,
        },
        "menu_form_error": None,
        "menu_popup": None,
        "offline_form": {
            "jam_masuk": "",
            "filter": "Semua",
            "qty": {},
            "catatan": "",
            "error": None,
        },
        "offline_popup": None,
        "detail_order_id": None,
        "detail_back_tab": "antrean",
        "detail_confirm_cancel": False,
        "penjual_ringkasan": {
            "total": 0,
            "online": 0,
            "offline": 0,
            "terlambat": 0,
            "avg_tunggu_detik": 0,
            "trend_label": "Baseline FIFO",
            "trend_arah": "baseline",
        },
        "penjual_status_list": [],
        "penjual_hasil_algo": None,
        "sim_skenario": skenario_awal,
        "sim_inputs": _inputs_dari_skenario(skenario_awal),
        "sim_hasil": jalankan_simulasi_skenario(
            skenario_awal,
            jumlah_pesanan=defaults["jumlah_pesanan"],
            persen_ojol=defaults["persen_ojol"],
            batas_toleransi=defaults["batas_toleransi"],
            seed=defaults["seed"],
        ),
        "sim_info": None,
        "sim_error": False,
        "sim_export_info": None,
        "sim_export_error": False,
    }


def _buat_avatar_penjual(nama: str, is_dark: bool = True) -> ft.Container:
    border_color = HEADER_GOLD_TITLE if is_dark else PENJUAL_DOT_GOLD
    rel_kandidat = ["image/avatar_penjual.jpg", "image/avatar_penjual.png"]
    for rel_path in rel_kandidat:
        abs_path = os.path.join(BASE_DIR, ASSETS_DIR, rel_path)
        if os.path.exists(abs_path):
            return ft.Container(
                width=34,
                height=34,
                border_radius=17,
                border=ft.Border.all(1.5, border_color),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.Image(
                    src=rel_path,
                    width=34,
                    height=34,
                    fit=ft.BoxFit.COVER,
                ),
            )

    inisial = (nama.strip()[:1] or "P").upper()
    return ft.Container(
        width=34,
        height=34,
        border_radius=17,
        bgcolor="#2C523B",
        border=ft.Border.all(1.5, border_color),
        alignment=ft.Alignment.CENTER,
        content=ft.Text(
            inisial,
            size=13,
            weight=ft.FontWeight.BOLD,
            color=HEADER_GOLD_TITLE,
        ),
    )


def seller_page(page: ft.Page, on_back=None):
    page.title = "K5FooD - Penjual"
    page.bgcolor = BG_COLOR
    page.padding = ft.Padding.all(0)
    page.spacing = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

    state = _state_awal_penjual()
    popup_refs: dict = {}
    info_area = ft.Container(visible=False)
    overlay_area = ft.Container(
        visible=False,
        padding=ft.Padding.only(left=20, right=20, top=4, bottom=10),
    )
    popup_layer = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        visible=False,
    )
    sidebar_layer = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        visible=False,
    )
    toast_layer = ft.Container(
        left=16,
        right=16,
        bottom=12,
        visible=False,
    )
    header_box = ft.Container(
        padding=ft.Padding.only(left=20, right=20, top=12, bottom=10),
    )
    header_divider = ft.Container(height=1, bgcolor=BORDER_LIGHT)
    top_area = ft.Container(
        bgcolor=ORDER_GREEN,
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[header_box, header_divider, overlay_area],
        ),
    )

    def _on_scroll_area(e):
        if state.get("penjual_tab") != "ringkasan":
            return
        pixels = getattr(e, "pixels", 0) or 0
        sudah_scroll = pixels > SCROLL_THRESHOLD_HEADER
        if sudah_scroll != state.get("header_scrolled", False):
            state["header_scrolled"] = sudah_scroll
            _update_header_style()
            page.update()

    scroll_area = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        on_scroll=_on_scroll_area,
        spacing=14,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
    scroll_wrapper = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        padding=ft.Padding.all(0),
        content=scroll_area,
    )
    bottom_nav_area = ft.Container(
        bgcolor=CARD_BG,
        padding=ft.Padding.all(0),
    )

    # === Animasi Popup Bottom Sheet (Offline & Menu) ===
    def _sembunyikan_popup_instan():
        state["popup_seq"] = int(state.get("popup_seq", 0)) + 1
        state["popup_closing"] = False
        state["offline_popup"] = None
        state["menu_popup"] = None
        popup_refs.clear()
        popup_layer.visible = False
        popup_layer.content = None

    async def _animasi_masuk_popup(seq: int):
        await asyncio.sleep(0.04)
        if int(state.get("popup_seq", 0)) != seq or not popup_layer.visible:
            return

        backdrop = popup_refs.get("backdrop")
        sheet = popup_refs.get("sheet")
        icon = popup_refs.get("icon")
        dots = popup_refs.get("dots")
        tipe = popup_refs.get("tipe", "sukses")

        if backdrop:
            backdrop.opacity = 1.0
        if sheet:
            sheet.offset = ft.Offset(0, 0)
        try:
            popup_layer.update()
        except Exception:
            page.update()

        await asyncio.sleep(0.14)
        if int(state.get("popup_seq", 0)) != seq or not popup_layer.visible:
            return

        if icon:
            icon.opacity = 1.0
            icon.scale = 1.0
        if dots:
            dots.opacity = 1.0
            dots.scale = 1.0
        try:
            popup_layer.update()
        except Exception:
            page.update()

        if tipe == "gagal" and icon:
            await asyncio.sleep(0.28)
            for dx in (-0.08, 0.08, -0.05, 0.04, 0.0):
                if int(state.get("popup_seq", 0)) != seq or not popup_layer.visible:
                    return
                icon.offset = ft.Offset(dx, 0)
                try:
                    icon.update()
                except Exception:
                    break
                await asyncio.sleep(0.07)

    async def _animasi_keluar_popup(seq: int, after_close=None):
        backdrop = popup_refs.get("backdrop")
        sheet = popup_refs.get("sheet")
        icon = popup_refs.get("icon")
        dots = popup_refs.get("dots")

        if backdrop:
            backdrop.animate_opacity = ft.Animation(200, ft.AnimationCurve.EASE_IN)
            backdrop.opacity = 0.0
        if sheet:
            sheet.animate_offset = ft.Animation(220, ft.AnimationCurve.EASE_IN_CUBIC)
            sheet.offset = ft.Offset(0, 1)
        if icon:
            icon.animate_scale = ft.Animation(160, ft.AnimationCurve.EASE_IN)
            icon.scale = 0.75
        if dots:
            dots.animate_opacity = ft.Animation(140, ft.AnimationCurve.EASE_IN)
            dots.opacity = 0.0
        try:
            popup_layer.update()
        except Exception:
            page.update()

        await asyncio.sleep(0.24)
        if int(state.get("popup_seq", 0)) != seq:
            return

        popup_layer.visible = False
        popup_layer.content = None
        popup_refs.clear()
        state["offline_popup"] = None
        state["menu_popup"] = None
        state["popup_closing"] = False

        if after_close:
            after_close()
        else:
            page.update()

    def _buka_popup(widget: ft.Control, refs: dict):
        state["popup_seq"] = int(state.get("popup_seq", 0)) + 1
        seq = state["popup_seq"]
        state["popup_closing"] = False

        popup_refs.clear()
        popup_refs.update(refs)
        popup_layer.content = widget
        popup_layer.visible = True
        page.update()

        page.run_task(_animasi_masuk_popup, seq)

    def _buka_offline_popup(popup_data: dict):
        state["offline_popup"] = popup_data
        state["menu_popup"] = None
        widget, refs = build_offline_popup(popup_data, callbacks)
        _buka_popup(widget, refs)

    def _buka_menu_popup(popup_data: dict):
        state["menu_popup"] = popup_data
        state["offline_popup"] = None
        widget, refs = build_menu_popup(popup_data, callbacks)
        _buka_popup(widget, refs)

    def _tutup_popup(after_close=None):
        if not popup_layer.visible:
            if after_close:
                after_close()
            return
        if state.get("popup_closing"):
            return
        state["popup_closing"] = True
        state["popup_seq"] = int(state.get("popup_seq", 0)) + 1
        seq = state["popup_seq"]
        page.run_task(_animasi_keluar_popup, seq, after_close)

    # === Toast Hasil Simulasi ===
    def _sembunyikan_toast(do_update: bool = False):
        state["toast_seq"] = int(state.get("toast_seq", 0)) + 1
        toast_layer.visible = False
        toast_layer.content = None
        if do_update:
            try:
                toast_layer.update()
            except Exception:
                pass

    def tutup_toast(e=None):
        _sembunyikan_toast(do_update=True)

    async def _auto_hide_toast(seq: int, durasi: float):
        await asyncio.sleep(durasi)
        if int(state.get("toast_seq", 0)) == seq and toast_layer.visible:
            toast_layer.visible = False
            toast_layer.content = None
            try:
                toast_layer.update()
            except Exception:
                pass

    def tampilkan_toast(pesan: str, jenis: str = "sukses", durasi: float = 3.5):
        state["toast_seq"] = int(state.get("toast_seq", 0)) + 1
        seq = state["toast_seq"]
        is_error = jenis == "error"
        ikon = ft.Icons.ERROR_OUTLINE if is_error else ft.Icons.CHECK_CIRCLE_ROUNDED
        bg_color = "#7D2320" if is_error else "#082717"
        warna_ikon = "#FFD0CC" if is_error else HEADER_GOLD_TITLE

        toast_layer.visible = True
        toast_layer.content = ft.Container(
            bgcolor=bg_color,
            border_radius=16,
            padding=ft.Padding.only(left=14, right=8, top=11, bottom=11),
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=16,
                color=ft.Colors.with_opacity(0.24, "#000000"),
                offset=ft.Offset(0, 4),
            ),
            content=ft.Row(
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ikon, size=18, color=warna_ikon),
                    ft.Text(
                        pesan,
                        expand=True,
                        size=12,
                        weight=ft.FontWeight.W_500,
                        color=CARD_BG,
                        max_lines=2,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Container(
                        width=28,
                        height=28,
                        border_radius=14,
                        alignment=ft.Alignment.CENTER,
                        on_click=tutup_toast,
                        content=ft.Icon(
                            ft.Icons.CLOSE,
                            size=15,
                            color=ft.Colors.with_opacity(0.75, CARD_BG),
                        ),
                    ),
                ],
            ),
        )
        try:
            toast_layer.update()
        except Exception:
            page.update()

        page.run_task(_auto_hide_toast, seq, durasi)

    def _reset_offline_form():
        state["offline_form"] = {
            "jam_masuk": datetime.now().strftime("%H:%M"),
            "filter": "Semua",
            "qty": {},
            "catatan": "",
            "error": None,
        }

    def _reset_menu_form():
        filter_aktif = state.get("menu_filter", "Semua")
        default_kat = filter_aktif if filter_aktif != "Semua" else "Makanan"
        state["menu_edit_id"] = None
        state["menu_form"] = {
            "nama": "",
            "deskripsi": "",
            "kategori": default_kat,
            "harga": "",
            "waktu": "10",
            "tersedia": True,
            "badge": "Tanpa Badge",
            "foto": None,
        }
        state["menu_form_error"] = None

    def _sinkron_algo():
        hasil = hitung_ringkasan_penjual(
            state.get("penjual_pesanan"),
            metode=state.get("penjual_metode", "FIFO"),
            status_filter=state.get("penjual_status_filter"),
        )
        counts = hasil["counts_status"]
        state["penjual_ringkasan"] = {
            "total": hasil["total"],
            "online": hasil["online"],
            "offline": hasil["offline"],
            "terlambat": hasil["terlambat"],
            "avg_tunggu_detik": hasil["avg_tunggu_detik"],
            "avg_tunggu_menit": hasil["avg_tunggu_menit"],
            "mae": hasil["mae"],
            "trend_label": hasil.get("trend_label"),
            "trend_arah": hasil.get("trend_arah", "baseline"),
        }
        state["penjual_status_list"] = [
            {"id": "baru", "label": "Baru", "count": counts.get("baru", 0), "dot": PENJUAL_DOT_GOLD},
            {"id": "dimasak", "label": "Dimasak", "count": counts.get("dimasak", 0), "dot": PENJUAL_DOT_DIMASAK},
            {"id": "siap", "label": "Siap", "count": counts.get("siap", 0), "dot": PENJUAL_DOT_SIAP},
            {"id": "selesai", "label": "Selesai", "count": counts.get("selesai", 0), "dot": ORDER_GREEN},
        ]
        state["penjual_hasil_algo"] = hasil

    def _tampilkan_info(pesan: str):
        info_area.visible = True
        info_area.content = ft.Container(
            bgcolor="#EAF2EE",
            border_radius=12,
            border=ft.Border.all(1, BORDER_LIGHT),
            padding=ft.Padding.symmetric(horizontal=14, vertical=10),
            content=ft.Text(
                pesan,
                size=12,
                color=ORDER_GREEN,
                text_align=ft.TextAlign.CENTER,
            ),
        )

    def _sembunyikan_info():
        info_area.visible = False
        info_area.content = None

    def _buat_header(tab_aktif: str, is_dark: bool = False) -> ft.Stack:
        is_ringkasan = tab_aktif == "ringkasan"
        is_menu = tab_aktif == "menu"
        is_menu_form = tab_aktif == "menu_form"
        is_offline = tab_aktif == "pesanan_offline"
        is_detail = tab_aktif == "detail_pesanan"
        tampil_aksi = is_ringkasan or is_menu

        if is_offline or is_detail:
            aksi_kembali = kembali_dari_detail if is_detail else batal_pesanan_offline
            tombol_kiri = ft.Container(
                width=40,
                height=40,
                border_radius=20,
                bgcolor=CARD_BG,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                on_click=aksi_kembali,
                content=ft.Icon(ft.Icons.ARROW_BACK, size=20, color=TEXT_DARK),
            )
            layers = []
            if is_detail:
                layers.append(
                    ft.Container(
                        left=0,
                        right=0,
                        top=0,
                        bottom=0,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Text(
                            "Detail Pesanan",
                            font_family=FONT_HEADER,
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    )
                )
            layers.append(
                ft.Container(
                    left=0,
                    right=0,
                    top=0,
                    bottom=0,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[tombol_kiri, ft.Container(width=40, height=40)],
                    ),
                )
            )
            return ft.Stack(height=42, controls=layers)

        if is_menu_form:
            is_edit = state.get("menu_edit_id") is not None
            judul_form = "Edit Menu" if is_edit else "Tambah Menu"
            tombol_kiri = ft.Container(
                width=38,
                height=38,
                border_radius=19,
                alignment=ft.Alignment.CENTER_LEFT,
                on_click=batal_form_menu,
                content=ft.Icon(ft.Icons.ARROW_BACK, size=23, color=ORDER_GREEN),
            )
            sisi_kanan = (
                ft.Container(
                    width=38,
                    height=38,
                    border_radius=19,
                    alignment=ft.Alignment.CENTER_RIGHT,
                    on_click=hapus_menu_aktif,
                    content=ft.Icon(ft.Icons.DELETE_OUTLINE, size=22, color="#B83933"),
                )
                if is_edit
                else ft.Container(width=38, height=38)
            )
            return ft.Stack(
                height=40,
                controls=[
                    ft.Container(
                        left=0,
                        right=0,
                        top=0,
                        bottom=0,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Text(
                            judul_form,
                            font_family=FONT_HEADER,
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                    ),
                    ft.Container(
                        left=0,
                        right=0,
                        top=0,
                        bottom=0,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[tombol_kiri, sisi_kanan],
                        ),
                    ),
                ],
            )

        warna_hamburger = HEADER_LIGHT_ICON if is_dark else TEXT_DARK
        if is_dark:
            warna_judul = HEADER_GOLD_TITLE
        elif is_menu:
            warna_judul = PENJUAL_DOT_GOLD
        else:
            warna_judul = ORDER_GREEN

        tombol_kiri = ft.Container(
            width=38,
            height=38,
            border_radius=19,
            alignment=ft.Alignment.CENTER_LEFT,
            on_click=buka_menu_penjual,
            content=ft.Icon(ft.Icons.MENU, size=24, color=warna_hamburger),
        )

        if tampil_aksi:
            hasil = state.get("penjual_hasil_algo") or {}
            counts = hasil.get("counts_status") or {}
            ada_notif = (counts.get("baru", 0) > 0) or (hasil.get("terlambat", 0) > 0)

            lapisan_bell = [
                ft.Container(
                    width=32,
                    height=32,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(
                        ft.Icons.NOTIFICATIONS_OUTLINED,
                        size=22,
                        color=HEADER_LIGHT_ICON if is_dark else ORDER_GREEN,
                    ),
                )
            ]
            if ada_notif:
                lapisan_bell.append(
                    ft.Container(
                        right=5,
                        top=5,
                        width=8,
                        height=8,
                        border_radius=4,
                        bgcolor=HEADER_GOLD_TITLE if is_dark else PENJUAL_DOT_GOLD,
                    )
                )

            sisi_kanan = ft.Row(
                spacing=8,
                tight=True,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        on_click=buka_notif_penjual,
                        content=ft.Stack(width=32, height=32, controls=lapisan_bell),
                    ),
                    _buat_avatar_penjual(
                        state.get("penjual_nama", "Wawan mks"),
                        is_dark=is_dark,
                    ),
                ],
            )
        else:
            sisi_kanan = ft.Container(width=38, height=38)

        return ft.Stack(
            height=40,
            controls=[
                ft.Container(
                    left=0,
                    right=0,
                    top=0,
                    bottom=0,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text(
                        "K5FooD",
                        font_family=FONT_HEADER,
                        size=19 if tampil_aksi else 18,
                        weight=ft.FontWeight.BOLD,
                        color=warna_judul,
                    ),
                ),
                ft.Container(
                    left=0,
                    right=0,
                    top=0,
                    bottom=0,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[tombol_kiri, sisi_kanan],
                    ),
                ),
            ],
        )

    def _update_header_style():
        tab_aktif = state.get("penjual_tab", "ringkasan")
        is_dark = (tab_aktif == "ringkasan") and (not state.get("header_scrolled", False))
        top_area.bgcolor = ft.Colors.TRANSPARENT if is_dark else BG_COLOR
        header_box.content = _buat_header(tab_aktif, is_dark=is_dark)
        header_divider.visible = (not is_dark) and (
            tab_aktif not in ("menu", "pesanan_offline", "detail_pesanan")
        )

    def buka_menu_penjual(e=None):
        state["show_metode_dropdown"] = False
        _sembunyikan_popup_instan()
        _sembunyikan_info()
        state["show_penjual_menu"] = not state["show_penjual_menu"]
        render()

    def tutup_menu_penjual(e=None):
        state["show_penjual_menu"] = False
        render()

    def kembali_pilih_peran(e=None):
        state["show_penjual_menu"] = False
        _sembunyikan_popup_instan()
        _sembunyikan_toast()
        if on_back:
            on_back()
        else:
            render()

    def keluar_penjual(e=None):
        state["show_penjual_menu"] = False
        _sembunyikan_popup_instan()
        _sembunyikan_toast()
        if on_back:
            on_back()
        else:
            render()

    def ubah_profil_penjual(e=None):
        state["show_penjual_menu"] = False
        _tampilkan_info("Edit profil toko siap disambung di step berikutnya.")
        render()

    def buka_pengaturan_penjual(e=None):
        state["show_penjual_menu"] = False
        _tampilkan_info("Halaman Pengaturan penjual siap disambung.")
        render()

    def buka_bantuan_penjual(e=None):
        state["show_penjual_menu"] = False
        _tampilkan_info("Pusat Bantuan penjual siap disambung.")
        render()

    def buka_notif_penjual(e=None):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        if info_area.visible:
            _sembunyikan_info()
        else:
            hasil = state.get("penjual_hasil_algo") or {}
            baru = (hasil.get("counts_status") or {}).get("baru", 0)
            terlambat = hasil.get("terlambat", 0)
            _tampilkan_info(f"Notifikasi: {baru} pesanan baru dan {terlambat} terlambat.")
        render()

    def lihat_antrean(e=None):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        state["menu_edit_id"] = None
        state["menu_form_error"] = None
        state["detail_confirm_cancel"] = False
        _sembunyikan_popup_instan()
        state["antrean_filter"] = "semua"
        state["header_scrolled"] = False
        _sembunyikan_info()
        _sembunyikan_toast()
        state["penjual_tab"] = "antrean"
        render()

    # === Callbacks Detail Pesanan ===
    def buka_detail_pesanan(order_id: str, back_tab: str | None = None):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        _sembunyikan_popup_instan()
        _sembunyikan_info()
        _sembunyikan_toast()
        tab_asal = back_tab or state.get("penjual_tab", "antrean")
        if tab_asal not in ("ringkasan", "antrean"):
            tab_asal = "antrean"
        state["detail_order_id"] = order_id
        state["detail_back_tab"] = tab_asal
        state["detail_confirm_cancel"] = False
        state["header_scrolled"] = False
        state["penjual_tab"] = "detail_pesanan"
        render()

    def kembali_dari_detail(e=None):
        state["detail_order_id"] = None
        state["detail_confirm_cancel"] = False
        state["header_scrolled"] = False
        _sembunyikan_info()
        state["penjual_tab"] = state.get("detail_back_tab", "antrean")
        render()

    def ubah_status_detail(e=None):
        order_id = state.get("detail_order_id")
        step_ids = [s[0] for s in STATUS_STEPS]
        for order in state.get("penjual_pesanan", []):
            if str(order.get("id")) == str(order_id):
                curr = str(order.get("status", "baru")).strip().lower()
                idx = step_ids.index(curr) if curr in step_ids else 0
                if idx < len(step_ids) - 1:
                    next_status = step_ids[idx + 1]
                    order["status"] = next_status
                    riwayat = order.setdefault("riwayat_waktu", {})
                    if not riwayat.get("baru") and order.get("jam_masuk"):
                        riwayat["baru"] = str(order.get("jam_masuk"))
                    riwayat[next_status] = datetime.now().strftime("%H:%M")
                break
        state["detail_confirm_cancel"] = False
        render()

    def minta_konfirmasi_batal(e=None):
        state["detail_confirm_cancel"] = True
        render()

    def batal_konfirmasi_hapus(e=None):
        state["detail_confirm_cancel"] = False
        render()

    def konfirmasi_batalkan_pesanan(e=None):
        order_id = state.get("detail_order_id")
        state["penjual_pesanan"] = [
            p for p in state.get("penjual_pesanan", []) if str(p.get("id")) != str(order_id)
        ]
        tujuan = state.get("detail_back_tab", "antrean")
        state["detail_order_id"] = None
        state["detail_confirm_cancel"] = False
        state["header_scrolled"] = False
        state["penjual_tab"] = tujuan
        _tampilkan_info(f"Pesanan #{order_id} telah dibatalkan.")
        render()

    # === Callbacks Pesanan Offline & Popup ===
    def tambah_pesanan_offline(e=None):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        state["detail_confirm_cancel"] = False
        _sembunyikan_popup_instan()
        _sembunyikan_info()
        _sembunyikan_toast()
        _reset_offline_form()
        state["header_scrolled"] = False
        state["penjual_tab"] = "pesanan_offline"
        render()

    def batal_pesanan_offline(e=None):
        _sembunyikan_popup_instan()
        state["offline_form"]["error"] = None
        state["header_scrolled"] = False
        state["penjual_tab"] = "ringkasan"
        render()

    def pilih_filter_offline(kategori: str):
        state["offline_form"]["filter"] = kategori
        state["offline_form"]["error"] = None
        render()

    def simpan_pesanan_offline(e=None):
        form = state.get("offline_form") or {}
        qty_map = form.get("qty") or {}
        daftar_menu = state.get("penjual_menu") or []

        item_terpilih = []
        total_item = 0
        total_harga = 0
        total_durasi = 0
        for item in daftar_menu:
            if not bool(item.get("tersedia", True)):
                continue
            q = int(qty_map.get(item["id"], 0))
            if q > 0:
                item_terpilih.append(
                    {
                        "id": item["id"],
                        "nama": item["nama"],
                        "harga": int(item.get("harga", 0)),
                        "qty": q,
                        "waktu_menit": int(item.get("waktu_menit", 10)),
                    }
                )
                total_item += q
                total_harga += q * int(item.get("harga", 0))
                total_durasi += q * int(item.get("waktu_menit", 10))

        if total_item == 0:
            form["error"] = None
            render()
            _buka_offline_popup(
                {
                    "tipe": "gagal",
                    "alasan": [
                        "Belum ada menu yang dipilih.",
                        "Pilih minimal 1 menu terlebih dahulu.",
                    ],
                }
            )
            return

        try:
            pesanan_list = state.setdefault("penjual_pesanan", [])
            existing_ids = {str(p.get("id", "")) for p in pesanan_list}
            next_num = len(pesanan_list) + 1
            order_id = f"OFF-{next_num:02d}"
            while order_id in existing_ids:
                next_num += 1
                order_id = f"OFF-{next_num:02d}"

            jam_masuk_val = form.get("jam_masuk") or datetime.now().strftime("%H:%M")
            template = next(
                (p for p in pesanan_list if str(p.get("channel", "")).lower() == "offline"),
                pesanan_list[0] if pesanan_list else {},
            )
            order_baru = dict(template)
            order_baru.update(
                {
                    "id": order_id,
                    "channel": "offline",
                    "status": "baru",
                    "jam_masuk": jam_masuk_val,
                    "riwayat_waktu": {"baru": jam_masuk_val},
                    "metode_bayar": "Tunai",
                    "ongkos_kirim": 0,
                    "jumlah_item": total_item,
                    "total_harga": total_harga,
                    "durasi": max(1, total_durasi),
                    "catatan": str(form.get("catatan", "")).strip(),
                    "items": item_terpilih,
                    "is_terlambat": False,
                }
            )
            pesanan_list.append(order_baru)
        except Exception as err:
            form["error"] = None
            render()
            _buka_offline_popup(
                {
                    "tipe": "gagal",
                    "alasan": [
                        "Terjadi kendala saat menyimpan pesanan.",
                        str(err) or "Koneksi atau penyimpanan sedang bermasalah.",
                    ],
                }
            )
            return

        form["error"] = None
        item_ringkas = ", ".join(f"{it['nama']} x{it['qty']}" for it in item_terpilih)
        render()
        _buka_offline_popup(
            {
                "tipe": "sukses",
                "id": order_id,
                "sumber": "Offline",
                "jam_masuk": jam_masuk_val,
                "item_ringkas": item_ringkas,
                "total_harga": total_harga,
            }
        )

    def popup_lihat_antrean(e=None):
        def _lanjut():
            _reset_offline_form()
            state["antrean_filter"] = "semua"
            state["header_scrolled"] = False
            _sembunyikan_info()
            _sembunyikan_toast()
            state["penjual_tab"] = "antrean"
            render()

        _tutup_popup(after_close=_lanjut)

    def popup_tambah_lagi(e=None):
        def _lanjut():
            _reset_offline_form()
            _sembunyikan_info()
            render()

        _tutup_popup(after_close=_lanjut)

    def popup_coba_lagi(e=None):
        _tutup_popup(after_close=simpan_pesanan_offline)

    def popup_kembali_ke_form(e=None):
        _tutup_popup()

    def pilih_status_penjual(status_id: str):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        _sembunyikan_popup_instan()
        state["penjual_status_filter"] = status_id
        state["antrean_filter"] = status_id
        state["header_scrolled"] = False
        state["penjual_tab"] = "antrean"
        _sembunyikan_info()
        _sembunyikan_toast()
        render()

    def ganti_tab_penjual(tab_id: str):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        state["menu_edit_id"] = None
        state["menu_form_error"] = None
        state["detail_confirm_cancel"] = False
        _sembunyikan_popup_instan()
        _sembunyikan_info()
        _sembunyikan_toast()
        state["sim_info"] = None
        state["sim_export_info"] = None
        state["menu_info"] = None
        if tab_id != state.get("penjual_tab"):
            state["header_scrolled"] = False
        state["penjual_tab"] = tab_id
        render()

    def toggle_metode_dropdown(e=None):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = not state.get("show_metode_dropdown", False)
        render()

    def pilih_metode_antrean(metode: str):
        state["penjual_metode"] = metode
        state["show_metode_dropdown"] = False
        render()

    def pilih_filter_antrean(filter_id: str):
        state["show_metode_dropdown"] = False
        state["antrean_filter"] = filter_id
        render()

    def ubah_status_pesanan(order_id: str, status_baru: str):
        for order in state.get("penjual_pesanan", []):
            if order.get("id") == order_id:
                order["status"] = status_baru
                riwayat = order.setdefault("riwayat_waktu", {})
                if not riwayat.get("baru") and order.get("jam_masuk"):
                    riwayat["baru"] = str(order.get("jam_masuk"))
                riwayat[status_baru] = datetime.now().strftime("%H:%M")
                break
        render()

    # === Callbacks Kelola Menu & Popup ===
    def pilih_filter_menu(kategori: str):
        state["menu_filter"] = kategori
        state["menu_info"] = None
        render()

    def toggle_tersedia_menu(menu_id: int):
        for item in state.get("penjual_menu", []):
            if item.get("id") == menu_id:
                item["tersedia"] = not bool(item.get("tersedia", True))
                break
        state["menu_info"] = None
        render()

    def buka_tambah_menu(e=None):
        state["show_penjual_menu"] = False
        _sembunyikan_popup_instan()
        _sembunyikan_info()
        _sembunyikan_toast()
        _reset_menu_form()
        state["menu_info"] = None
        state["penjual_tab"] = "menu_form"
        render()

    def buka_edit_menu(menu_id: int):
        item = next((m for m in state.get("penjual_menu", []) if m.get("id") == menu_id), None)
        if not item:
            return
        state["show_penjual_menu"] = False
        _sembunyikan_popup_instan()
        _sembunyikan_info()
        _sembunyikan_toast()
        state["menu_edit_id"] = menu_id
        state["menu_form"] = {
            "nama": item.get("nama", ""),
            "deskripsi": item.get("deskripsi", ""),
            "kategori": item.get("kategori", "Makanan"),
            "harga": str(item.get("harga", "")),
            "waktu": str(item.get("waktu_menit", 10)),
            "tersedia": bool(item.get("tersedia", True)),
            "badge": item.get("badge", "Tanpa Badge"),
            "foto": item.get("foto"),
        }
        state["menu_form_error"] = None
        state["menu_info"] = None
        state["penjual_tab"] = "menu_form"
        render()

    def batal_form_menu(e=None):
        _sembunyikan_popup_instan()
        state["menu_edit_id"] = None
        state["menu_form_error"] = None
        state["penjual_tab"] = "menu"
        render()

    def pilih_foto_menu(path: str):
        state["menu_form"]["foto"] = path
        state["menu_form_error"] = None
        render()

    def hapus_foto_menu(e=None):
        state["menu_form"]["foto"] = None
        render()

    def simpan_form_menu(e=None):
        form = state.get("menu_form") or {}
        nama = str(form.get("nama", "")).strip()
        deskripsi = str(form.get("deskripsi", "")).strip()
        kategori = str(form.get("kategori", "Makanan")).strip() or "Makanan"
        harga_raw = (
            str(form.get("harga", ""))
            .replace(".", "")
            .replace(",", "")
            .replace("Rp", "")
            .replace("rp", "")
            .strip()
        )
        waktu_raw = str(form.get("waktu", "10")).strip()
        tersedia = bool(form.get("tersedia", True))
        badge = str(form.get("badge", "Tanpa Badge"))
        foto = form.get("foto")

        daftar_menu = state.get("penjual_menu", [])
        edit_id = state.get("menu_edit_id")
        is_edit = edit_id is not None

        def _gagal_menu(alasan: list[str]):
            perlu_render = state.get("menu_form_error") is not None
            state["menu_form_error"] = None
            if perlu_render:
                render()
            _buka_menu_popup(
                {
                    "tipe": "gagal",
                    "is_edit": is_edit,
                    "alasan": alasan,
                }
            )

        if not nama:
            _gagal_menu([
                "Nama menu wajib diisi.",
                "Lengkapi nama menu sebelum menyimpan.",
            ])
            return

        nama_duplikat = any(
            str(m.get("nama", "")).strip().lower() == nama.lower()
            and m.get("id") != edit_id
            for m in daftar_menu
        )
        if nama_duplikat:
            _gagal_menu([
                "Nama menu sudah dipakai.",
                "Gunakan nama menu yang berbeda.",
            ])
            return

        try:
            harga = int(harga_raw)
        except ValueError:
            _gagal_menu([
                "Harga menu belum valid.",
                "Masukkan harga berupa angka bulat.",
            ])
            return

        if harga <= 0:
            _gagal_menu([
                "Harga menu harus lebih dari 0.",
                "Periksa kembali nominal harga yang diisi.",
            ])
            return

        if isinstance(foto, str) and foto.strip():
            kandidat_foto = foto.strip()
            abs_foto = (
                kandidat_foto
                if os.path.isabs(kandidat_foto)
                else os.path.join(BASE_DIR, ASSETS_DIR, kandidat_foto)
            )
            try:
                if (
                    os.path.exists(abs_foto)
                    and os.path.getsize(abs_foto) > MAX_FOTO_MENU_BYTES
                ):
                    _gagal_menu([
                        "Ukuran foto terlalu besar.",
                        "Gunakan foto dengan ukuran maksimal 5 MB.",
                    ])
                    return
            except OSError:
                pass

        try:
            waktu_menit = max(1, min(180, int(waktu_raw)))
        except ValueError:
            waktu_menit = 10

        try:
            if is_edit:
                for item in daftar_menu:
                    if item.get("id") == edit_id:
                        item["nama"] = nama
                        item["deskripsi"] = deskripsi
                        item["kategori"] = kategori
                        item["harga"] = harga
                        item["waktu_menit"] = waktu_menit
                        item["tersedia"] = tersedia
                        item["badge"] = badge
                        item["foto"] = foto
                        break
            else:
                next_id = max((int(m.get("id", 0)) for m in daftar_menu), default=0) + 1
                daftar_menu.append(
                    {
                        "id": next_id,
                        "nama": nama,
                        "deskripsi": deskripsi,
                        "kategori": kategori,
                        "harga": harga,
                        "waktu_menit": waktu_menit,
                        "tersedia": tersedia,
                        "badge": badge,
                        "foto": foto,
                    }
                )
        except Exception as err:
            _gagal_menu([
                "Terjadi kendala saat menyimpan menu.",
                str(err) or "Koneksi atau penyimpanan sedang bermasalah.",
            ])
            return

        state["menu_form_error"] = None
        state["menu_info"] = None
        render()
        _buka_menu_popup(
            {
                "tipe": "sukses",
                "is_edit": is_edit,
                "nama": nama,
                "harga": harga,
                "waktu_menit": waktu_menit,
                "tersedia": tersedia,
                "foto": foto,
            }
        )

    def menu_popup_lihat_menu(e=None):
        def _lanjut():
            state["menu_edit_id"] = None
            state["menu_form_error"] = None
            state["menu_info"] = None
            state["penjual_tab"] = "menu"
            render()

        _tutup_popup(after_close=_lanjut)

    def menu_popup_tambah_lagi(e=None):
        def _lanjut():
            _reset_menu_form()
            state["menu_info"] = None
            state["penjual_tab"] = "menu_form"
            render()

        _tutup_popup(after_close=_lanjut)

    def menu_popup_coba_lagi(e=None):
        _tutup_popup(after_close=simpan_form_menu)

    def menu_popup_kembali_ke_form(e=None):
        _tutup_popup()

    def hapus_menu_aktif(e=None):
        edit_id = state.get("menu_edit_id")
        if edit_id is None:
            return
        daftar_menu = state.get("penjual_menu", [])
        target = next((m for m in daftar_menu if m.get("id") == edit_id), None)
        state["penjual_menu"] = [m for m in daftar_menu if m.get("id") != edit_id]
        state["menu_edit_id"] = None
        state["menu_form_error"] = None
        state["penjual_tab"] = "menu"
        if target:
            state["menu_info"] = f"Menu '{target['nama']}' dihapus."
        render()

    # === Callbacks Hasil Simulasi ===
    def pilih_skenario_simulasi(skenario_id: str):
        if skenario_id not in SKENARIO_MAP:
            return
        defaults = SKENARIO_MAP[skenario_id]["defaults"]
        state["sim_skenario"] = skenario_id
        state["sim_inputs"] = _inputs_dari_skenario(skenario_id)
        state["sim_hasil"] = jalankan_simulasi_skenario(
            skenario_id,
            jumlah_pesanan=defaults["jumlah_pesanan"],
            persen_ojol=defaults["persen_ojol"],
            batas_toleransi=defaults["batas_toleransi"],
            seed=defaults["seed"],
        )
        state["sim_info"] = None
        state["sim_error"] = False
        state["sim_export_info"] = None
        state["sim_export_error"] = False
        _sembunyikan_toast()
        render()

    def ubah_input_simulasi(field_key: str, value: str):
        state["sim_inputs"][field_key] = value

    def jalankan_simulasi(e=None):
        inputs = state.get("sim_inputs", {})
        try:
            jumlah = int(str(inputs.get("jumlah_pesanan", "")).strip())
            persen = int(str(inputs.get("persen_ojol", "")).strip())
            batas = int(str(inputs.get("batas_toleransi", "")).strip())
            seed = int(str(inputs.get("seed", "")).strip())
        except ValueError:
            state["sim_info"] = "Semua parameter harus berupa angka bulat."
            state["sim_error"] = True
            _sembunyikan_toast()
            render()
            return

        if not (5 <= jumlah <= 500):
            state["sim_info"] = "Jumlah Pesanan harus antara 5 sampai 500."
            state["sim_error"] = True
            _sembunyikan_toast()
            render()
            return
        if not (0 <= persen <= 100):
            state["sim_info"] = "Persen Ojol harus antara 0 sampai 100%."
            state["sim_error"] = True
            _sembunyikan_toast()
            render()
            return
        if not (1 <= batas <= 180):
            state["sim_info"] = "Batas Toleransi harus antara 1 sampai 180 menit."
            state["sim_error"] = True
            _sembunyikan_toast()
            render()
            return

        skenario_id = state.get("sim_skenario", "kasus_a")
        hasil = jalankan_simulasi_skenario(
            skenario_id,
            jumlah_pesanan=jumlah,
            persen_ojol=persen,
            batas_toleransi=batas,
            seed=seed,
        )
        state["sim_hasil"] = hasil
        state["sim_info"] = None
        state["sim_error"] = False
        state["sim_export_info"] = None
        state["sim_export_error"] = False
        render()
        tampilkan_toast(
            f"Simulasi selesai · Tercepat: {hasil['strategi_terbaik']}",
            jenis="sukses",
        )

    def ekspor_simulasi_csv(e=None):
        sim_hasil = state.get("sim_hasil")
        if not sim_hasil:
            state["sim_export_info"] = "Belum ada hasil simulasi untuk diekspor."
            state["sim_export_error"] = True
            _sembunyikan_toast()
            render()
            return
        try:
            path_csv = simpan_simulasi_csv(sim_hasil)
            rel_path = os.path.join("exports", os.path.basename(path_csv))
            state["sim_export_info"] = None
            state["sim_export_error"] = False
            render()
            tampilkan_toast(f"Berhasil diekspor ke {rel_path}", jenis="sukses")
        except OSError as err:
            state["sim_export_info"] = f"Gagal ekspor CSV: {err}"
            state["sim_export_error"] = True
            _sembunyikan_toast()
            render()

    callbacks = {
        "buka_menu_penjual": buka_menu_penjual,
        "tutup_menu_penjual": tutup_menu_penjual,
        "tutup_toast": tutup_toast,
        "kembali_pilih_peran": kembali_pilih_peran,
        "keluar_penjual": keluar_penjual,
        "ubah_profil_penjual": ubah_profil_penjual,
        "buka_pengaturan_penjual": buka_pengaturan_penjual,
        "buka_bantuan_penjual": buka_bantuan_penjual,
        "buka_notif_penjual": buka_notif_penjual,
        "lihat_antrean": lihat_antrean,
        "buka_detail_pesanan": buka_detail_pesanan,
        "kembali_dari_detail": kembali_dari_detail,
        "ubah_status_detail": ubah_status_detail,
        "minta_konfirmasi_batal": minta_konfirmasi_batal,
        "batal_konfirmasi_hapus": batal_konfirmasi_hapus,
        "konfirmasi_batalkan_pesanan": konfirmasi_batalkan_pesanan,
        "tambah_pesanan_offline": tambah_pesanan_offline,
        "batal_pesanan_offline": batal_pesanan_offline,
        "pilih_filter_offline": pilih_filter_offline,
        "simpan_pesanan_offline": simpan_pesanan_offline,
        "popup_lihat_antrean": popup_lihat_antrean,
        "popup_tambah_lagi": popup_tambah_lagi,
        "popup_coba_lagi": popup_coba_lagi,
        "popup_kembali_ke_form": popup_kembali_ke_form,
        "pilih_status_penjual": pilih_status_penjual,
        "ganti_tab_penjual": ganti_tab_penjual,
        "toggle_metode_dropdown": toggle_metode_dropdown,
        "pilih_metode_antrean": pilih_metode_antrean,
        "pilih_filter_antrean": pilih_filter_antrean,
        "ubah_status_pesanan": ubah_status_pesanan,
        "pilih_filter_menu": pilih_filter_menu,
        "toggle_tersedia_menu": toggle_tersedia_menu,
        "buka_tambah_menu": buka_tambah_menu,
        "buka_edit_menu": buka_edit_menu,
        "batal_form_menu": batal_form_menu,
        "pilih_foto_menu": pilih_foto_menu,
        "hapus_foto_menu": hapus_foto_menu,
        "simpan_form_menu": simpan_form_menu,
        "menu_popup_lihat_menu": menu_popup_lihat_menu,
        "menu_popup_tambah_lagi": menu_popup_tambah_lagi,
        "menu_popup_coba_lagi": menu_popup_coba_lagi,
        "menu_popup_kembali_ke_form": menu_popup_kembali_ke_form,
        "hapus_menu_aktif": hapus_menu_aktif,
        "pilih_skenario_simulasi": pilih_skenario_simulasi,
        "ubah_input_simulasi": ubah_input_simulasi,
        "jalankan_simulasi": jalankan_simulasi,
        "ekspor_simulasi_csv": ekspor_simulasi_csv,
    }

    def render():
        _sinkron_algo()
        tab_aktif = state.get("penjual_tab", "ringkasan")
        is_ringkasan = tab_aktif == "ringkasan"

        _update_header_style()

        if is_ringkasan:
            scroll_wrapper.padding = ft.Padding.all(0)
            scroll_area.spacing = 0
            konten = build_dashboard_penjual_view(state, callbacks, bottom_nav_area)[1:]
            scroll_area.controls = konten
        elif tab_aktif == "detail_pesanan":
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=64)
            scroll_area.spacing = 14
            konten = build_detail_pesanan_view(state, callbacks, bottom_nav_area)
            scroll_area.controls = konten
        elif tab_aktif == "pesanan_offline":
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=64)
            scroll_area.spacing = 14
            konten = build_pesanan_offline_view(state, callbacks, bottom_nav_area)
            scroll_area.controls = konten
        elif tab_aktif == "antrean":
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=63)
            scroll_area.spacing = 14
            konten = build_antrean_penjual_view(state, callbacks, bottom_nav_area)[1:]
            scroll_area.controls = [ft.Container(height=0), *konten, ft.Container(height=4)]
        elif tab_aktif == "menu":
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=63)
            scroll_area.spacing = 14
            konten = build_menu_penjual_view(state, callbacks, bottom_nav_area)
            scroll_area.controls = konten
        elif tab_aktif == "menu_form":
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=63)
            scroll_area.spacing = 18
            konten = build_menu_form_view(state, callbacks, bottom_nav_area)
            scroll_area.controls = konten
        elif tab_aktif == "hasil":
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=63)
            scroll_area.spacing = 14
            konten = build_hasil_penjual_view(state, callbacks, bottom_nav_area)[1:]
            scroll_area.controls = [ft.Container(height=0), *konten, ft.Container(height=4)]

        if info_area.visible:
            overlay_area.visible = True
            overlay_area.content = ft.Column(
                spacing=8,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[info_area],
            )
        else:
            overlay_area.visible = False
            overlay_area.content = None

        if state.get("show_penjual_menu"):
            sidebar_layer.visible = True
            sidebar_layer.content = build_penjual_sidebar(state, callbacks)
        else:
            sidebar_layer.visible = False
            sidebar_layer.content = None

        page.update()

    main_layout = ft.Column(
        expand=True,
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Stack(
                expand=True,
                controls=[
                    scroll_wrapper,
                    ft.Container(
                        top=0,
                        left=0,
                        right=0,
                        content=top_area,
                    ),
                    toast_layer,
                ],
            ),
            bottom_nav_area,
        ],
    )

    page.clean()
    page.add(
        ft.Stack(
            expand=True,
            controls=[
                ft.Container(
                    left=0,
                    right=0,
                    top=0,
                    bottom=0,
                    content=main_layout,
                ),
                popup_layer,
                sidebar_layer,
            ],
        )
    )
    render()