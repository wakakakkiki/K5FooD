import asyncio
from datetime import datetime
import inspect
import os
import random
import flet as ft

from gui.theme import (
    ALAMAT_LIST,
    BG_COLOR,
    BORDER_LIGHT,
    CARD_BG,
    DUMMY_MENU,
    FONT_BODY,
    FONT_HEADER,
    GOLD_ACCENT,
    HEART_LIKED,
    HEART_PINK,
    LOKASI_LIST,
    METODE_BAYAR_LIST,
    ONGKIR,
    ORDER_GREEN,
    PRIMARY_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    ambil_delta,
    buat_ikon_keranjang_badge,
    cari_menu_linear,
    format_rp,
    hitung_ringkasan,
    total_item_cart,
    urutkan_menu,
)
from gui.views import (
    build_alamat_form_view,
    build_alamat_view,
    build_beranda_controls,
    build_cart_view,
    build_cod_view,
    build_detail_view,
    build_ewallet_loading_view,
    build_ewallet_view,
    build_menu_controls,
    build_pembayaran_berhasil_view,
    build_pembayaran_gagal_view,
    build_pembayaran_view,
    build_pengaturan_view,
    build_profile_view,
    build_qris_view,
    build_search_cta,
    build_search_header,
    build_search_view,
    build_sidebar_view,
    build_transfer_view,
    build_ubah_profile_view,
    jalankan_animasi_berhasil,
    jalankan_animasi_gagal,
)

BULAN_ID = (
    "",
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
)


def _format_waktu_id(dt: datetime) -> str:
    return f"{dt.day} {BULAN_ID[dt.month]} {dt.year} {dt.strftime('%H:%M')}"


def _safe_update(*ctrls):
    for c in ctrls:
        try:
            c.update()
        except Exception:
            pass


def _buat_default_alamat_list() -> list:
    defaults = [
        {
            "id": "rumah",
            "label": "Rumah",
            "penerima": "PABLO ES GEBER",
            "hp": "08123456789",
            "alamat": "Jl. Ir. H. Juanda No. 101, Kec. Coblong, Kota Bandung, Jawa Barat 40135",
            "catatan": "Lantai 2, pagar hijau",
            "estimasi": "Estimasi tiba 20-30 mnt",
        },
        {
            "id": "kantor",
            "label": "Kantor",
            "penerima": "Jane Laitlyn",
            "hp": "08129876543",
            "alamat": "Jl. Alkateri Braga, Kec. Sumur Bandung, Kota Bandung, Jawa Barat, Indonesia",
            "catatan": "",
            "estimasi": "Estimasi tiba 15-25 mnt",
        },
        {
            "id": "kos",
            "label": "Kos",
            "penerima": "Jane Laitlyn",
            "hp": "08129876543",
            "alamat": "Jl. Dipati Ukur No. 45, Kec. Coblong, Kota Bandung, Jawa Barat 40132",
            "catatan": "",
            "estimasi": "Estimasi tiba 20-30 mnt",
        },
    ]
    hasil = []
    for i, d in enumerate(defaults):
        if i < len(ALAMAT_LIST):
            item = dict(ALAMAT_LIST[i])
            item.update(
                {
                    "id": item.get("id", d["id"]),
                    "label": item.get("label", d["label"]),
                    "penerima": d["penerima"],
                    "hp": d["hp"],
                    "alamat": d["alamat"],
                    "catatan": d["catatan"],
                    "estimasi": item.get("estimasi", d["estimasi"]),
                }
            )
            hasil.append(item)
        else:
            hasil.append(d)
    return hasil


def customer_page(page: ft.Page, on_back=None, user_data: dict | None = None):
    page.clean()
    page.title = "K5FooD - Beranda"
    page.window.width = 400
    page.window.height = 800
    page.bgcolor = BG_COLOR
    page.padding = ft.Padding.all(0)
    page.spacing = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

    default_alamat_list = _buat_default_alamat_list()

    state = {
        "tab": "beranda",
        "prev_tab": "beranda",
        "search_origin_tab": "menu",
        "search_mode": "idle",
        "search_kategori": "Semua",
        "search_history": ["Nasi goreng", "Es kopi susu", "Seblak"],
        "keyword": "",
        "sort_mode": "populer",
        "show_sort": False,
        "kategori": "Semua",
        "cart": [],
        "promo": False,
        "lokasi": LOKASI_LIST[0],
        "show_lokasi": False,
        "show_menu_search": False,
        "show_notif": False,
        "menu_show_all": False,
        "detail_item": None,
        "detail_qty": 0,
        "detail_addons": set(),
        "favorit": set(),
        "alamat_id": default_alamat_list[0]["id"],
        "show_ubah_alamat": False,
        "metode_bayar": None,
        "last_order": None,
        "simulasi_gagal": False,
        "anim_token": 0,
        # State Profile
        "profile_nama": user_data["nama"] if user_data else "PABLO ES GEBER",
        "edit_profile": False,
        "is_vip": True,
        "order_count": 0,
        "notif_aktif": True,
        "bahasa": "Indonesia",
        "profile_section": None,
        # State Pengaturan
        "pengaturan_origin_tab": "beranda",
        "pengaturan_section": None,
        "notif_pesanan": True,
        "notif_promo": True,
        "notif_email": False,
        "ukuran_teks": "Sedang",
        "izin_lokasi": True,
        # State Ubah Profile
        "ubah_profile_origin_tab": "pengaturan",
        "profile_email": user_data["email"] if user_data else "nama@email.com",
        "profile_hp": user_data["hp"] if user_data else "08123456789",
        "profile_avatar_path": None,
        "temp_avatar_path": None,
        "profile_poin": 1250,
        "show_kelola_alamat_profile": False,
        # State Alamat
        "alamat_origin_tab": "pengaturan",
        "alamat_list": default_alamat_list,
        "hapus_alamat_id": None,
        "alamat_form_id": None,
        "alamat_form_label": "Rumah",
        "alamat_form_utama": False,
        "confirm_hapus_form": False,
        "map_pin_dx": 0.0,
        "map_pin_dy": 0.0,
        "map_hint": "Geser peta untuk atur titik",
        "map_preset_idx": 0,
        # State Sidebar Drawer
        "show_drawer": False,
        "drawer_token": 0,
        "order_history": [
            {
                "waktu": "14 April 2026 14:30",
                "nama": "Nasi goreng",
                "qty": 1,
                "total": 18000,
            },
            {
                "waktu": "14 April 2026 14:30",
                "nama": "Nasi goreng",
                "qty": 1,
                "total": 18000,
            },
        ],
    }
    pending_anim = {"data": None}

    header_area = ft.Container(
        padding=ft.Padding.symmetric(horizontal=16, vertical=6),
        bgcolor=BG_COLOR,
    )
    search_header_area = ft.Container(
        visible=False,
        padding=ft.Padding.only(left=16, right=16, top=12, bottom=8),
        bgcolor=BG_COLOR,
    )
    info_area = ft.Container(visible=False)

    content_area = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        spacing=10,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
    menu_row = ft.Row(scroll=ft.ScrollMode.HIDDEN, spacing=14)

    def jalankan_pending_animasi():
        data = pending_anim["data"]
        pending_anim["data"] = None
        if not data:
            return
        anim_fn, refs, token, target_tab = data
        page.run_task(
            anim_fn,
            refs,
            lambda: state["anim_token"] == token and state["tab"] == target_tab,
        )

    async def drag_beranda(e):
        delta = ambil_delta(e, "y")
        if delta:
            res = content_area.scroll_to(delta=-delta, duration=0)
            if inspect.isawaitable(res):
                await res

    async def drag_menu(e):
        delta = ambil_delta(e, "x")
        if delta:
            res = menu_row.scroll_to(delta=-delta, duration=0)
            if inspect.isawaitable(res):
                await res

    content_wrapper = ft.Container(
        expand=True,
        padding=ft.Padding.only(left=16, right=16, top=2, bottom=10),
        content=ft.GestureDetector(
            on_vertical_drag_update=drag_beranda,
            content=ft.Container(expand=True, bgcolor=BG_COLOR, content=content_area),
        ),
    )

    detail_bottom_area = ft.Container(
        visible=False,
        bgcolor=BG_COLOR,
        padding=ft.Padding.only(left=16, right=16, top=8, bottom=14),
        border=ft.Border.only(top=ft.BorderSide(1, BORDER_LIGHT)),
    )

    bottom_nav_area = ft.Container(
        bgcolor=CARD_BG,
        border=ft.Border.only(top=ft.BorderSide(1, BORDER_LIGHT)),
        padding=ft.Padding.symmetric(horizontal=8, vertical=8),
    )

    # CTA melayang khusus halaman Hasil Pencarian (hanya muncul jika keranjang > 0)
    search_cta_overlay = ft.Container(
        visible=False,
        left=16,
        right=16,
        bottom=16,
    )

    # Drawer overlay (slide-in dari kiri tanpa bergantung ke page.drawer)
    drawer_backdrop = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        bgcolor="#66000000",
        opacity=0.0,
        animate_opacity=ft.Animation(220, ft.AnimationCurve.EASE_OUT),
    )
    drawer_panel = ft.Container(
        left=0,
        top=0,
        bottom=0,
        width=295,
        offset=ft.Offset(-1.0, 0),
        animate_offset=ft.Animation(260, ft.AnimationCurve.EASE_OUT_CUBIC),
    )
    drawer_overlay = ft.Container(
        visible=False,
        left=0,
        right=0,
        top=0,
        bottom=0,
        content=ft.Stack(
            expand=True,
            controls=[drawer_backdrop, drawer_panel],
        ),
    )

    def ambil_menu_terfilter() -> list:
        data = list(DUMMY_MENU)
        if state["kategori"] != "Semua":
            data = [m for m in data if m["kategori"] == state["kategori"]]
        data = cari_menu_linear(data, state["keyword"])
        return urutkan_menu(data, state["sort_mode"])

    def ambil_hasil_search() -> list:
        data = list(DUMMY_MENU)
        kat = state.get("search_kategori", "Semua")
        if kat == "Paket Hemat":
            data = [
                m
                for m in data
                if (m.get("badge") or m.get("tag") or "").upper() == "HEMAT"
                or "hemat" in m.get("nama", "").lower()
                or "paket" in (m.get("sub") or m.get("deskripsi") or "").lower()
            ]
        elif kat != "Semua":
            data = [m for m in data if m.get("kategori") == kat]
        data = cari_menu_linear(data, state["keyword"])
        return urutkan_menu(data, state["sort_mode"])

    def simpan_riwayat_search(query: str):
        q = query.strip()
        if not q:
            return
        hist = [h for h in state["search_history"] if h.lower() != q.lower()]
        hist.insert(0, q)
        state["search_history"] = hist[:5]

    def on_search_focus(e):
        buka_search()

    search_field = ft.TextField(
        hint_text="Cari menu...",
        value=state["keyword"],
        border=ft.InputBorder.NONE,
        dense=True,
        read_only=True,
        text_size=14,
        content_padding=ft.Padding.symmetric(horizontal=4, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=14, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=14, font_family=FONT_BODY),
        on_focus=on_search_focus,
    )

    def on_search_page_change(e):
        val = e.control.value or ""
        state["keyword"] = val
        search_clear_btn.visible = bool(val)
        state["search_mode"] = "typing" if val.strip() else "idle"
        tampilkan_info("")
        render_content()
        page.update()

    def on_search_page_submit(e):
        val = (e.control.value or "").strip()
        if not val:
            state["search_mode"] = "idle"
            render_content()
            page.update()
            return
        submit_search(val)

    search_page_field = ft.TextField(
        hint_text="Cari menu atau makanan...",
        value=state["keyword"],
        border=ft.InputBorder.NONE,
        dense=True,
        text_size=14,
        content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=13.5, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=14, font_family=FONT_BODY),
        on_change=on_search_page_change,
        on_submit=on_search_page_submit,
    )

    def reset_search(e=None):
        state["keyword"] = ""
        state["search_mode"] = "idle"
        state["search_kategori"] = "Semua"
        state["show_sort"] = False
        search_page_field.value = ""
        search_clear_btn.visible = False
        tampilkan_info("")
        render_content()
        page.update()

    search_clear_btn = ft.Container(
        visible=False,
        padding=ft.Padding.all(4),
        on_click=reset_search,
        content=ft.Icon(ft.Icons.CLOSE, size=16, color=TEXT_MUTED),
    )

    nama_field = ft.TextField(
        hint_text="Nama tampilan...",
        value=state["profile_nama"],
        border=ft.InputBorder.NONE,
        dense=True,
        text_size=14,
        content_padding=ft.Padding.symmetric(horizontal=4, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=14, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=14, font_family=FONT_BODY),
    )

    file_picker = ft.FilePicker()
    if hasattr(page, "services"):
        page.services.append(file_picker)

    ubah_nama_check_icon = ft.Icon(
        ft.Icons.CHECK_CIRCLE_OUTLINE,
        size=20,
        color="#9E7A22",
        visible=bool(state["profile_nama"].strip()),
    )

    def _on_ubah_nama_change(e):
        ubah_nama_check_icon.visible = bool((e.control.value or "").strip())
        _safe_update(ubah_nama_check_icon)

    ubah_nama_field = ft.TextField(
        hint_text="Nama lengkap...",
        value=state["profile_nama"],
        border=ft.InputBorder.NONE,
        dense=True,
        text_size=14,
        content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=14, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=14, font_family=FONT_BODY),
        on_change=_on_ubah_nama_change,
    )

    ubah_email_field = ft.TextField(
        hint_text="nama@email.com",
        value=state["profile_email"],
        border=ft.InputBorder.NONE,
        dense=True,
        keyboard_type=ft.KeyboardType.EMAIL,
        text_size=14,
        content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=14, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=14, font_family=FONT_BODY),
    )

    ubah_hp_field = ft.TextField(
        hint_text="08123456789",
        value=state["profile_hp"],
        border=ft.InputBorder.NONE,
        dense=True,
        keyboard_type=ft.KeyboardType.PHONE,
        text_size=14,
        content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=14, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=14, font_family=FONT_BODY),
    )

    alamat_penerima_field = ft.TextField(
        hint_text="Nama penerima...",
        border=ft.InputBorder.NONE,
        dense=True,
        text_size=13.5,
        content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=13.5, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=13.5, font_family=FONT_BODY),
    )

    alamat_hp_field = ft.TextField(
        hint_text="08xxxxxxxxxx",
        border=ft.InputBorder.NONE,
        dense=True,
        keyboard_type=ft.KeyboardType.PHONE,
        text_size=13.5,
        content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=13.5, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=13.5, font_family=FONT_BODY),
    )

    alamat_lengkap_field = ft.TextField(
        hint_text="Nama jalan, nomor, kecamatan, kota, kode pos...",
        border=ft.InputBorder.NONE,
        dense=True,
        multiline=True,
        min_lines=2,
        max_lines=3,
        text_size=13.5,
        content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=13.5, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=13.5, font_family=FONT_BODY),
    )

    alamat_catatan_field = ft.TextField(
        hint_text="Lantai 2, pagar hijau...",
        border=ft.InputBorder.NONE,
        dense=True,
        text_size=13.5,
        content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
        hint_style=ft.TextStyle(color=TEXT_MUTED, size=13.5, font_family=FONT_BODY),
        text_style=ft.TextStyle(color=TEXT_DARK, size=13.5, font_family=FONT_BODY),
    )

    def tampilkan_info(pesan: str):
        info_area.visible = bool(pesan)
        info_area.content = (
            ft.Container(
                bgcolor="#EAF2EE",
                border_radius=10,
                padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                content=ft.Text(pesan, size=12, color=PRIMARY_GREEN),
            )
            if pesan
            else None
        )

    def render_search_cta():
        jml = total_item_cart(state["cart"])
        show_cta = (
            state["tab"] == "search"
            and state["search_mode"] == "result"
            and jml > 0
        )
        search_cta_overlay.visible = show_cta
        search_cta_overlay.content = build_search_cta(state, callbacks) if show_cta else None
        if state["tab"] == "search":
            content_wrapper.padding = ft.Padding.only(
                left=16,
                right=16,
                top=6,
                bottom=84 if show_cta else 16,
            )

    def buka_search(e=None):
        sembunyikan_drawer_instan()
        if state["tab"] in ("beranda", "menu"):
            state["search_origin_tab"] = state["tab"]
        state["tab"] = "search"
        state["keyword"] = ""
        state["search_mode"] = "idle"
        state["search_kategori"] = "Semua"
        state["show_sort"] = False
        state["show_notif"] = False
        search_page_field.value = ""
        search_clear_btn.visible = False
        tampilkan_info("")
        page.title = "K5FooD - Pencarian"
        render_content()
        page.update()

    def tutup_search(e=None):
        if state["search_mode"] in ("typing", "result"):
            reset_search()
            return
        tujuan = state["search_origin_tab"] if state["search_origin_tab"] in ("beranda", "menu") else "menu"
        state["keyword"] = ""
        search_field.value = ""
        search_page_field.value = ""
        search_clear_btn.visible = False
        pindah_tab(tujuan)

    def submit_search(query: str):
        q = (query or "").strip()
        if not q:
            return
        simpan_riwayat_search(q)
        state["keyword"] = q
        state["search_mode"] = "result"
        state["search_kategori"] = "Semua"
        state["show_sort"] = False
        search_page_field.value = q
        search_clear_btn.visible = True
        tampilkan_info("")
        render_content()
        page.update()

    def isi_search_input(query: str):
        state["keyword"] = query
        state["search_mode"] = "typing"
        search_page_field.value = query
        search_clear_btn.visible = bool(query)
        render_content()
        page.update()

    def hapus_riwayat_search(query: str):
        state["search_history"] = [
            h for h in state["search_history"] if h.lower() != query.lower()
        ]
        render_content()
        page.update()

    def hapus_semua_riwayat_search(e=None):
        state["search_history"].clear()
        render_content()
        page.update()

    def pilih_search_kategori(kat: str):
        state["search_kategori"] = kat
        render_content()
        page.update()

    # Logika Pengaturan
    def buka_pengaturan(e=None):
        sembunyikan_drawer_instan()
        if state["tab"] in ("beranda", "menu", "profile"):
            state["pengaturan_origin_tab"] = state["tab"]
        state["tab"] = "pengaturan"
        state["pengaturan_section"] = None
        tampilkan_info("")
        page.title = "K5FooD - Pengaturan"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def tutup_pengaturan(e=None):
        tujuan = state.get("pengaturan_origin_tab", "beranda")
        pindah_tab(tujuan)

    def toggle_pengaturan_section(sec: str):
        if sec == "edit_profil":
            buka_ubah_profile()
            return
        if sec == "alamat":
            buka_alamat()
            return
        state["pengaturan_section"] = None if state["pengaturan_section"] == sec else sec
        render_content()
        page.update()

    def toggle_pengaturan_switch(key: str):
        state[key] = not state.get(key, False)
        render_content()
        page.update()

    def toggle_ukuran_teks(e=None):
        pilihan = ["Kecil", "Sedang", "Besar"]
        idx = pilihan.index(state.get("ukuran_teks", "Sedang"))
        state["ukuran_teks"] = pilihan[(idx + 1) % len(pilihan)]
        tampilkan_info(f"Ukuran teks diatur ke {state['ukuran_teks']}.")
        render_content()
        page.update()

    def hapus_akun_konfirmasi(e=None):
        state["cart"].clear()
        state["favorit"].clear()
        state["order_history"].clear()
        state["search_history"].clear()
        state["order_count"] = 0
        state["pengaturan_section"] = None
        tampilkan_info("Semua data & riwayat pesanan lokal berhasil dihapus (mode demo).")
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    # Logika Ubah Profile
    def buka_ubah_profile(e=None):
        sembunyikan_drawer_instan()
        if state["tab"] in ("beranda", "menu", "profile", "pengaturan"):
            state["ubah_profile_origin_tab"] = state["tab"]
        state["tab"] = "ubah_profile"
        state["temp_avatar_path"] = None
        state["show_kelola_alamat_profile"] = False
        ubah_nama_field.value = state["profile_nama"]
        ubah_email_field.value = state["profile_email"]
        ubah_hp_field.value = state["profile_hp"]
        ubah_nama_check_icon.visible = bool(state["profile_nama"].strip())
        tampilkan_info("")
        page.title = "K5FooD - Ubah Profile"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def tutup_ubah_profile(e=None):
        state["temp_avatar_path"] = None
        state["show_kelola_alamat_profile"] = False
        tujuan = state.get("ubah_profile_origin_tab", "pengaturan")
        if tujuan == "pengaturan":
            buka_pengaturan()
        else:
            pindah_tab(tujuan)

    def simpan_ubah_profile(e=None):
        nama_baru = (ubah_nama_field.value or "").strip()
        email_baru = (ubah_email_field.value or "").strip()
        hp_baru = (ubah_hp_field.value or "").strip()

        if not nama_baru:
            tampilkan_info("Nama lengkap tidak boleh kosong.")
            page.update()
            return
        if "@" not in email_baru or "." not in email_baru:
            tampilkan_info("Format email belum valid.")
            page.update()
            return
        if not hp_baru:
            tampilkan_info("Nomor HP tidak boleh kosong.")
            page.update()
            return

        state["profile_nama"] = nama_baru.upper()
        state["profile_email"] = email_baru
        state["profile_hp"] = hp_baru
        if state.get("temp_avatar_path"):
            state["profile_avatar_path"] = state["temp_avatar_path"]
            state["temp_avatar_path"] = None
        state["show_kelola_alamat_profile"] = False

        tujuan = state.get("ubah_profile_origin_tab", "pengaturan")
        if tujuan == "pengaturan":
            buka_pengaturan()
        else:
            pindah_tab(tujuan)
        tampilkan_info("Perubahan profil berhasil disimpan.")
        page.update()

    def toggle_kelola_alamat_profile(e=None):
        buka_alamat()

    async def _do_pick_foto():
        try:
            files = await file_picker.pick_files(
                allow_multiple=False,
                file_type=ft.FilePickerFileType.CUSTOM,
                allowed_extensions=["jpg", "jpeg", "png"],
                dialog_title="Pilih Foto Profil (maks. 5MB)",
            )
        except Exception as ex:
            tampilkan_info(f"Gagal membuka pemilih file: {ex}")
            page.update()
            return
        if not files:
            return
        f = files[0]
        path = getattr(f, "path", None)
        if not path or not os.path.exists(path):
            tampilkan_info("Path foto tidak tersedia pada platform ini.")
            page.update()
            return
        ukuran = getattr(f, "size", None)
        if ukuran is None:
            ukuran = os.path.getsize(path)
        if ukuran > 5 * 1024 * 1024:
            tampilkan_info("Ukuran foto melebihi batas maksimal 5MB.")
            page.update()
            return
        if state["tab"] == "alamat":
            state["profile_avatar_path"] = path
            tampilkan_info("Foto profil berhasil diperbarui.")
        else:
            state["temp_avatar_path"] = path
            tampilkan_info("Foto dipilih. Klik Simpan Perubahan untuk menerapkan.")
        render_content()
        page.update()

    def pilih_foto_profile(e=None):
        page.run_task(_do_pick_foto)

    # Logika Kelola Alamat & Form Alamat
    PRESET_LOKASI_PETA = [
        "Jl. Asia Afrika No. 12, Bandung, Jawa Barat 40111",
        "Jl. Ir. H. Juanda No. 101, Kec. Coblong, Kota Bandung, Jawa Barat 40135",
        "Jl. Alkateri Braga, Kec. Sumur Bandung, Kota Bandung, Jawa Barat 40111",
    ]

    def _sync_alamat_theme():
        if isinstance(ALAMAT_LIST, list):
            ALAMAT_LIST[:] = [dict(a) for a in state["alamat_list"]]

    _sync_alamat_theme()

    def buka_alamat(e=None):
        sembunyikan_drawer_instan()
        if state["tab"] in ("beranda", "menu", "profile", "pengaturan", "ubah_profile"):
            state["alamat_origin_tab"] = state["tab"]
        state["tab"] = "alamat"
        state["hapus_alamat_id"] = None
        state["confirm_hapus_form"] = False
        tampilkan_info("")
        page.title = "K5FooD - Alamat Tersimpan"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def tutup_alamat(e=None):
        state["hapus_alamat_id"] = None
        tujuan = state.get("alamat_origin_tab", "pengaturan")
        if tujuan == "pengaturan":
            buka_pengaturan()
        elif tujuan == "ubah_profile":
            buka_ubah_profile()
        else:
            pindah_tab(tujuan)

    def jadikan_alamat_utama(alamat_id: str):
        state["alamat_id"] = alamat_id
        state["hapus_alamat_id"] = None
        tampilkan_info("Alamat utama berhasil diperbarui.")
        render_content()
        page.update()

    def minta_hapus_alamat(alamat_id: str):
        if len(state["alamat_list"]) <= 1:
            tampilkan_info("Minimal harus ada 1 alamat tersimpan.")
            page.update()
            return
        state["hapus_alamat_id"] = alamat_id
        render_content()
        page.update()

    def batal_hapus_alamat(e=None):
        state["hapus_alamat_id"] = None
        render_content()
        page.update()

    def konfirmasi_hapus_alamat(alamat_id: str):
        if len(state["alamat_list"]) <= 1:
            tampilkan_info("Minimal harus ada 1 alamat tersimpan.")
            page.update()
            return
        state["alamat_list"] = [
            a for a in state["alamat_list"] if a["id"] != alamat_id
        ]
        if state["alamat_id"] == alamat_id and state["alamat_list"]:
            state["alamat_id"] = state["alamat_list"][0]["id"]
        state["hapus_alamat_id"] = None
        _sync_alamat_theme()
        tampilkan_info("Alamat berhasil dihapus.")
        render_content()
        page.update()

    def buka_alamat_form(alamat_id: str | None = None):
        state["hapus_alamat_id"] = None
        state["confirm_hapus_form"] = False
        state["map_pin_dx"] = 0.0
        state["map_pin_dy"] = 0.0
        state["map_hint"] = "Geser peta untuk atur titik"
        state["alamat_form_id"] = alamat_id

        if alamat_id is None:
            state["alamat_form_label"] = "Rumah"
            state["alamat_form_utama"] = False
            alamat_penerima_field.value = state.get("profile_nama", "")
            alamat_hp_field.value = state.get("profile_hp", "")
            alamat_lengkap_field.value = ""
            alamat_catatan_field.value = ""
            page.title = "K5FooD - Tambah Alamat"
        else:
            item = next(
                (a for a in state["alamat_list"] if a["id"] == alamat_id),
                None,
            )
            if not item:
                return
            lbl = item.get("label", "Rumah")
            state["alamat_form_label"] = lbl if lbl in ("Rumah", "Kantor") else "Lainnya"
            state["alamat_form_utama"] = item["id"] == state["alamat_id"]
            alamat_penerima_field.value = item.get("penerima", "")
            alamat_hp_field.value = item.get("hp", "")
            alamat_lengkap_field.value = item.get("alamat", "")
            alamat_catatan_field.value = item.get("catatan", "")
            page.title = "K5FooD - Ubah Alamat"

        state["tab"] = "alamat_form"
        tampilkan_info("")
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def tutup_alamat_form(e=None):
        state["confirm_hapus_form"] = False
        state["tab"] = "alamat"
        tampilkan_info("")
        page.title = "K5FooD - Alamat Tersimpan"
        render_content()
        page.update()

    def pilih_label_alamat(label_baru: str):
        state["alamat_form_label"] = label_baru
        render_content()
        page.update()

    def toggle_alamat_utama_form(e=None):
        state["alamat_form_utama"] = not state.get("alamat_form_utama", False)
        render_content()
        page.update()

    def geser_peta_alamat(e):
        dx = ambil_delta(e, "x") or 0
        dy = ambil_delta(e, "y") or 0
        state["map_pin_dx"] = max(-55.0, min(55.0, state.get("map_pin_dx", 0.0) + dx))
        state["map_pin_dy"] = max(-32.0, min(32.0, state.get("map_pin_dy", 0.0) + dy))
        state["map_hint"] = "Titik peta disesuaikan"
        render_content()
        page.update()

    def gunakan_lokasi_saya(e=None):
        state["map_pin_dx"] = 0.0
        state["map_pin_dy"] = 0.0
        state["map_hint"] = "Lokasi saat ini aktif"
        alamat_lengkap_field.value = PRESET_LOKASI_PETA[0]
        tampilkan_info("Titik peta & alamat disesuaikan ke lokasi saat ini (demo).")
        render_content()
        page.update()

    def ubah_di_peta(e=None):
        idx = (state.get("map_preset_idx", 0) + 1) % len(PRESET_LOKASI_PETA)
        state["map_preset_idx"] = idx
        state["map_pin_dx"] = (idx - 1) * 18.0
        state["map_pin_dy"] = -8.0 if idx % 2 else 6.0
        state["map_hint"] = "Titik dipindah di peta"
        alamat_lengkap_field.value = PRESET_LOKASI_PETA[idx]
        tampilkan_info("Pin peta & alamat berhasil diperbarui (demo).")
        render_content()
        page.update()

    def simpan_alamat_form(e=None):
        penerima = (alamat_penerima_field.value or "").strip()
        hp = (alamat_hp_field.value or "").strip()
        alamat_txt = (alamat_lengkap_field.value or "").strip()
        catatan = (alamat_catatan_field.value or "").strip()
        label = state.get("alamat_form_label", "Rumah")

        if not penerima or not hp or not alamat_txt:
            tampilkan_info("Nama penerima, No. HP, dan Alamat Lengkap wajib diisi.")
            page.update()
            return

        edit_id = state.get("alamat_form_id")
        if edit_id is None:
            existing_ids = {a["id"] for a in state["alamat_list"]}
            new_id = f"alamat_{random.randint(1000, 9999)}"
            while new_id in existing_ids:
                new_id = f"alamat_{random.randint(1000, 9999)}"
            state["alamat_list"].append(
                {
                    "id": new_id,
                    "label": label,
                    "penerima": penerima,
                    "hp": hp,
                    "alamat": alamat_txt,
                    "catatan": catatan,
                    "estimasi": "Estimasi tiba 20-30 mnt",
                }
            )
            if state.get("alamat_form_utama") or len(state["alamat_list"]) == 1:
                state["alamat_id"] = new_id
            pesan = "Alamat baru berhasil ditambahkan."
        else:
            for a in state["alamat_list"]:
                if a["id"] == edit_id:
                    a["label"] = label
                    a["penerima"] = penerima
                    a["hp"] = hp
                    a["alamat"] = alamat_txt
                    a["catatan"] = catatan
                    break
            if state.get("alamat_form_utama"):
                state["alamat_id"] = edit_id
            elif state["alamat_id"] == edit_id and len(state["alamat_list"]) > 1:
                pengganti = next(
                    (a["id"] for a in state["alamat_list"] if a["id"] != edit_id),
                    edit_id,
                )
                state["alamat_id"] = pengganti
            pesan = "Perubahan alamat berhasil disimpan."

        _sync_alamat_theme()
        state["confirm_hapus_form"] = False
        state["tab"] = "alamat"
        tampilkan_info(pesan)
        page.title = "K5FooD - Alamat Tersimpan"
        render_content()
        page.update()

    def minta_hapus_alamat_form(e=None):
        if len(state["alamat_list"]) <= 1:
            tampilkan_info("Minimal harus ada 1 alamat tersimpan.")
            page.update()
            return
        state["confirm_hapus_form"] = True
        render_content()
        page.update()

    def batal_hapus_alamat_form(e=None):
        state["confirm_hapus_form"] = False
        render_content()
        page.update()

    def konfirmasi_hapus_alamat_form(e=None):
        edit_id = state.get("alamat_form_id")
        if not edit_id or len(state["alamat_list"]) <= 1:
            tampilkan_info("Minimal harus ada 1 alamat tersimpan.")
            page.update()
            return
        state["confirm_hapus_form"] = False
        state["tab"] = "alamat"
        page.title = "K5FooD - Alamat Tersimpan"
        konfirmasi_hapus_alamat(edit_id)

    # Logika animasi Sidebar Drawer
    def sembunyikan_drawer_instan():
        state["drawer_token"] += 1
        state["show_drawer"] = False
        drawer_overlay.visible = False
        drawer_backdrop.opacity = 0.0
        drawer_panel.offset = ft.Offset(-1.0, 0)

    async def anim_buka_drawer(token: int):
        await asyncio.sleep(0.02)
        if state["drawer_token"] != token or not state["show_drawer"]:
            return
        drawer_backdrop.opacity = 1.0
        drawer_panel.offset = ft.Offset(0, 0)
        _safe_update(drawer_backdrop, drawer_panel)

    async def anim_tutup_drawer(token: int):
        drawer_backdrop.opacity = 0.0
        drawer_panel.offset = ft.Offset(-1.0, 0)
        _safe_update(drawer_backdrop, drawer_panel)
        await asyncio.sleep(0.26)
        if state["drawer_token"] != token or state["show_drawer"]:
            return
        drawer_overlay.visible = False
        _safe_update(drawer_overlay)

    def buka_drawer(e=None):
        state["drawer_token"] += 1
        token = state["drawer_token"]
        state["show_drawer"] = True
        drawer_panel.content = build_sidebar_view(state, callbacks)
        drawer_backdrop.opacity = 0.0
        drawer_panel.offset = ft.Offset(-1.0, 0)
        drawer_overlay.visible = True
        _safe_update(drawer_overlay)
        page.run_task(anim_buka_drawer, token)

    def tutup_drawer(e=None):
        if not state["show_drawer"]:
            return
        state["drawer_token"] += 1
        token = state["drawer_token"]
        state["show_drawer"] = False
        page.run_task(anim_tutup_drawer, token)

    drawer_backdrop.on_click = tutup_drawer

    def drawer_ubah_profile(e=None):
        buka_ubah_profile()

    def drawer_ganti_penjual(e=None):
        sembunyikan_drawer_instan()
        if on_back:
            on_back()
            return
        tampilkan_info("Mode Penjual belum terhubung di halaman ini.")
        page.update()

    def drawer_pengaturan(e=None):
        buka_pengaturan()

    def drawer_bantuan(e=None):
        tutup_drawer()
        info_bantuan("Pusat Bantuan")

    def drawer_sign_out(e=None):
        sembunyikan_drawer_instan()
        if on_back:
            on_back()
            return
        tampilkan_info("Mode demonstrasi tanpa login (PRD Rev 1.1).")
        page.update()

    def masukkan_ke_cart(item: dict, qty: int = 1, addons=None):
        addons = sorted(addons or [])
        for line in state["cart"]:
            if line["id"] == item["id"] and line["addons"] == addons:
                line["qty"] += qty
                return
        state["cart"].append({"id": item["id"], "qty": qty, "addons": addons})

    def tambah_ke_cart(item: dict):
        masukkan_ke_cart(item, 1)
        if state["tab"] == "search":
            tampilkan_info("")
            render_search_cta()
        else:
            tampilkan_info(f"{item['nama']} ditambahkan ke keranjang.")
        render_header()
        render_bottom_nav()
        page.update()

    def buka_detail(item: dict):
        state["prev_tab"] = state["tab"]
        state["detail_item"] = item
        state["detail_qty"] = 0
        state["detail_addons"] = set()
        state["tab"] = "detail"
        tampilkan_info("")
        page.title = f"K5FooD - {item['nama']}"
        render_content()
        page.update()

    def tutup_detail(e=None):
        state["tab"] = state["prev_tab"]
        state["detail_item"] = None
        page.title = f"K5FooD - {state['tab'].capitalize()}"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def ubah_qty_detail(delta: int):
        state["detail_qty"] = max(0, state["detail_qty"] + delta)
        render_content()
        page.update()

    def toggle_addon(addon_id: str):
        if addon_id in state["detail_addons"]:
            state["detail_addons"].remove(addon_id)
        else:
            state["detail_addons"].add(addon_id)
        render_content()
        page.update()

    async def animasi_like(menu_id: int, ikon_ref: ft.Icon, btn_ref: ft.Container):
        sedang_liked = menu_id in state["favorit"]
        if not sedang_liked:
            state["favorit"].add(menu_id)
            btn_ref.scale = 1.38
            btn_ref.animate_scale = ft.Animation(10, ft.AnimationCurve.EASE_OUT)
            ikon_ref.color = HEART_PINK
            btn_ref.update()
            await asyncio.sleep(0.025)

            btn_ref.scale = 1.0
            btn_ref.animate_scale = ft.Animation(992, ft.AnimationCurve.ELASTIC_OUT)
            ikon_ref.color = HEART_LIKED
            btn_ref.update()
        else:
            state["favorit"].remove(menu_id)
            btn_ref.scale = 1.0
            btn_ref.animate_scale = ft.Animation(300, ft.AnimationCurve.EASE_OUT)
            ikon_ref.color = ORDER_GREEN
            btn_ref.update()

    def toggle_favorit(menu_id: int, ikon_ref: ft.Icon, btn_ref: ft.Container):
        page.run_task(animasi_like, menu_id, ikon_ref, btn_ref)

    def submit_order_detail(e):
        item = state["detail_item"]
        qty = state["detail_qty"]
        if not item or qty <= 0:
            return
        masukkan_ke_cart(item, qty, state["detail_addons"])
        state["detail_item"] = None
        state["show_notif"] = False
        state["show_sort"] = False
        state["tab"] = "keranjang"
        tampilkan_info(f"{qty}x {item['nama']} berhasil ditambahkan ke keranjang.")
        page.title = "K5FooD - Keranjang"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    # Logika Keranjang, Pembayaran & Status
    def buka_keranjang():
        if state["tab"] not in (
            "detail",
            "keranjang",
            "pembayaran",
            "pembayaran_qris",
            "pembayaran_ewallet",
            "pembayaran_ewallet_loading",
            "pembayaran_transfer",
            "pembayaran_cod",
            "pembayaran_berhasil",
            "pembayaran_gagal",
        ):
            state["prev_tab"] = state["tab"]
        state["tab"] = "keranjang"
        state["detail_item"] = None
        state["show_notif"] = False
        state["show_sort"] = False
        tampilkan_info("")
        page.title = "K5FooD - Keranjang"
        render_content()
        page.update()

    def tutup_keranjang(e=None):
        state["tab"] = state["prev_tab"]
        page.title = f"K5FooD - {state['tab'].capitalize()}"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def ubah_qty_cart(idx: int, delta: int):
        line = state["cart"][idx]
        line["qty"] += delta
        if line["qty"] <= 0:
            state["cart"].pop(idx)
        render_content()
        page.update()

    def kosongkan_cart(e=None):
        state["cart"].clear()
        state["promo"] = False
        state["metode_bayar"] = None
        state["show_ubah_alamat"] = False
        if state["tab"] == "pembayaran":
            state["tab"] = "keranjang"
            page.title = "K5FooD - Keranjang"
        render_content()
        page.update()

    def toggle_promo(e=None):
        state["promo"] = not state["promo"]
        render_content()
        page.update()

    def checkout(e=None):
        if not state["cart"]:
            return
        state["tab"] = "pembayaran"
        state["show_ubah_alamat"] = False
        tampilkan_info("")
        page.title = "K5FooD - Pembayaran"
        render_content()
        page.update()

    def tutup_pembayaran(e=None):
        state["tab"] = "keranjang"
        state["show_ubah_alamat"] = False
        tampilkan_info("")
        page.title = "K5FooD - Keranjang"
        render_content()
        page.update()

    def toggle_ubah_alamat(e=None):
        if state["tab"] in ("pengaturan", "profile"):
            buka_alamat()
            return
        state["show_ubah_alamat"] = not state["show_ubah_alamat"]
        render_content()
        page.update()

    def pilih_alamat(alamat_id: str):
        state["alamat_id"] = alamat_id
        state["show_ubah_alamat"] = False
        state["show_kelola_alamat_profile"] = False
        if state.get("pengaturan_section") == "alamat":
            state["pengaturan_section"] = None
        render_content()
        page.update()

    def pilih_metode_bayar(metode_id: str):
        state["metode_bayar"] = metode_id
        render_content()
        page.update()

    def info_ongkir(e=None):
        tampilkan_info(f"Ongkos kirim tetap {format_rp(ONGKIR)} untuk area Bandung.")
        page.update()

    def konfirmasi_pembayaran(e=None, is_retry: bool = False):
        if not state["cart"] or not state["metode_bayar"]:
            return

        metode = next(
            (m for m in METODE_BAYAR_LIST if m["id"] == state["metode_bayar"]),
            METODE_BAYAR_LIST[0],
        )
        alamat = next(
            (a for a in state["alamat_list"] if a["id"] == state["alamat_id"]),
            state["alamat_list"][0] if state["alamat_list"] else ALAMAT_LIST[0],
        )
        bagian = [b.strip() for b in alamat["alamat"].split(",")]
        alamat_jalan = bagian[0]
        kota_raw = bagian[1] if len(bagian) > 1 else "Bandung"
        alamat_kota = "Bandung, Jawa Barat" if kota_raw == "Bandung" else f"{kota_raw}, Bandung"
        estimasi = alamat["estimasi"].replace("Estimasi tiba ", "").replace("mnt", "menit")
        _, _, _, total = hitung_ringkasan(state["cart"], state["promo"])

        first_item = next(
            (m for m in DUMMY_MENU if m["id"] == state["cart"][0]["id"]),
            None,
        )
        nama_aktivitas = first_item["nama"] if first_item else "Pesanan K5FooD"
        total_qty = sum(line["qty"] for line in state["cart"])

        kode_lama = state["last_order"]["kode"] if (is_retry and state["last_order"]) else None
        state["last_order"] = {
            "kode": kode_lama or f"K5F-{random.randint(100000, 999999)}",
            "metode_id": metode["id"],
            "metode_nama": metode["nama"],
            "metode_icon": metode["icon"],
            "estimasi": estimasi,
            "alamat_jalan": alamat_jalan,
            "alamat_kota": alamat_kota,
            "total": total,
        }

        if metode["id"].lower() == "qris" and not is_retry:
            state["tab"] = "pembayaran_qris"
            page.title = "K5FooD - Scan QRIS"
            tampilkan_info("")
            render_content()
            page.update()
            jalankan_timer_qris()
            return

        if metode["id"].lower() == "ewallet" and not is_retry:
            state["tab"] = "pembayaran_ewallet"
            page.title = "K5FooD - Pembayaran E-Wallet"
            tampilkan_info("")
            render_content()
            page.update()
            jalankan_timer_ewallet()
            return

        if metode["id"].lower() == "bank" and not is_retry:
            state["tab"] = "pembayaran_transfer"
            page.title = "K5FooD - Transfer Bank"
            tampilkan_info("")
            render_content()
            page.update()
            jalankan_timer_transfer()
            return

        if metode["id"].lower() == "cod" and not is_retry:
            state["cod_uang"] = None
            state["tab"] = "pembayaran_cod"
            page.title = "K5FooD - Bayar di Tempat (COD)"
            tampilkan_info("")
            render_content()
            page.update()
            return

        if state["simulasi_gagal"]:
            state["tab"] = "pembayaran_gagal"
            page.title = "K5FooD - Pembayaran Gagal"
            tampilkan_info(
                "Percobaan ulang belum berhasil (mode simulasi gagal aktif)."
                if is_retry
                else ""
            )
            render_content()
            page.update()
            jalankan_pending_animasi()
            return

        state["order_history"].insert(
            0,
            {
                "waktu": _format_waktu_id(datetime.now()),
                "nama": nama_aktivitas,
                "qty": total_qty,
                "total": total,
            },
        )
        state["cart"].clear()
        state["promo"] = False
        state["metode_bayar"] = None
        state["show_ubah_alamat"] = False
        state["order_count"] += 1
        state["tab"] = "pembayaran_berhasil"
        page.title = "K5FooD - Pesanan Berhasil"
        tampilkan_info("")
        render_header()
        render_content()
        render_bottom_nav()
        page.update()
        jalankan_pending_animasi()

    def tutup_qris(e=None):
        state["tab"] = "pembayaran"
        tampilkan_info("")
        page.title = "K5FooD - Pembayaran"
        render_content()
        page.update()

    async def _loop_timer_qris(token: int):
        while state["tab"] == "pembayaran_qris" and state.get("qris_timer_token") == token:
            await asyncio.sleep(1)
            if state["tab"] != "pembayaran_qris" or state.get("qris_timer_token") != token:
                break
            refs = state.get("qris_timer_refs")
            if not refs:
                break
            deadline = refs["deadline"]
            durasi = refs["durasi"]
            sisa = max(0, int((deadline - datetime.now()).total_seconds() + 0.5))
            menit, detik = divmod(sisa, 60)

            refs["text"].value = f"{menit:02d}:{detik:02d}"
            refs["aktif"].expand = max(1, sisa)
            refs["aktif"].visible = sisa > 0
            refs["sisa"].expand = max(1, durasi - sisa)
            refs["sisa"].visible = sisa < durasi
            _safe_update(refs["text"], refs["bar"])

            if sisa <= 0:
                tampilkan_info("Batas waktu pembayaran QRIS habis. Silakan buat pesanan ulang.")
                _safe_update(info_area)
                break

    def jalankan_timer_qris():
        state["qris_timer_token"] = state.get("qris_timer_token", 0) + 1
        page.run_task(_loop_timer_qris, state["qris_timer_token"])

    def konfirmasi_qris_selesai(e=None):
        if state["simulasi_gagal"]:
            state["tab"] = "pembayaran_gagal"
            page.title = "K5FooD - Pembayaran Gagal"
            render_content()
            page.update()
            jalankan_pending_animasi()
            return

        lo = state["last_order"] or {"total": 0}
        if state["cart"]:
            first_item = next(
                (m for m in DUMMY_MENU if m["id"] == state["cart"][0]["id"]),
                None,
            )
            nama_aktivitas = first_item["nama"] if first_item else "Pesanan K5FooD"
            total_qty = sum(line["qty"] for line in state["cart"])
        else:
            nama_aktivitas = "Pesanan K5FooD"
            total_qty = 0

        state["order_history"].insert(
            0,
            {
                "waktu": _format_waktu_id(datetime.now()),
                "nama": nama_aktivitas,
                "qty": total_qty,
                "total": lo["total"],
            },
        )
        state["cart"].clear()
        state["promo"] = False
        state["metode_bayar"] = None
        state["show_ubah_alamat"] = False
        state["order_count"] += 1
        state["tab"] = "pembayaran_berhasil"
        page.title = "K5FooD - Pesanan Berhasil"
        tampilkan_info("")
        render_header()
        render_content()
        render_bottom_nav()
        page.update()
        jalankan_pending_animasi()

    def tutup_ewallet(e=None):
        state["ewallet_deadline"] = None
        state["ewallet_order_kode"] = None
        state["tab"] = "pembayaran"
        tampilkan_info("")
        page.title = "K5FooD - Pembayaran"
        render_content()
        page.update()

    def pilih_ewallet_provider(provider_id: str):
        state["ewallet_provider"] = provider_id
        tampilkan_info("")
        render_content()
        page.update()

    async def _loop_timer_ewallet(token: int):
        ewallet_tabs = ("pembayaran_ewallet", "pembayaran_ewallet_loading")
        while state["tab"] in ewallet_tabs and state.get("ewallet_timer_token") == token:
            await asyncio.sleep(1)
            if state["tab"] not in ewallet_tabs or state.get("ewallet_timer_token") != token:
                break
            refs = state.get("ewallet_timer_refs")
            if not refs:
                break
            deadline = refs["deadline"]
            durasi = refs["durasi"]
            sisa = max(0, int((deadline - datetime.now()).total_seconds() + 0.5))
            menit, detik = divmod(sisa, 60)

            refs["text"].value = f"{menit:02d}:{detik:02d}"
            refs["aktif"].expand = max(1, sisa)
            refs["aktif"].visible = sisa > 0
            refs["sisa"].expand = max(1, durasi - sisa)
            refs["sisa"].visible = sisa < durasi
            _safe_update(refs["text"], refs["bar"])

            if sisa <= 0:
                tampilkan_info("Batas waktu pembayaran E-Wallet habis. Silakan buat pesanan ulang.")
                _safe_update(info_area)
                break

    def jalankan_timer_ewallet():
        state["ewallet_timer_token"] = state.get("ewallet_timer_token", 0) + 1
        page.run_task(_loop_timer_ewallet, state["ewallet_timer_token"])

    def mulai_bayar_ewallet(e=None):
        hp_raw = state.get("ewallet_hp")
        if hp_raw is None:
            hp_raw = state.get("profile_hp") or ""
        hp_bersih = hp_raw.strip().replace(" ", "").replace("-", "").replace("+", "")
        if not hp_bersih.isdigit() or len(hp_bersih) < 8:
            tampilkan_info("Masukkan nomor HP e-wallet yang valid (minimal 8 digit).")
            page.update()
            return

        state["ewallet_hp"] = hp_raw.strip()
        label_provider = {
            "gopay": "GoPay",
            "ovo": "OVO",
            "dana": "DANA",
            "shopeepay": "ShopeePay",
        }.get(state.get("ewallet_provider", "gopay"), "GoPay")
        if state["last_order"]:
            state["last_order"]["metode_nama"] = f"E-Wallet ({label_provider})"

        state["tab"] = "pembayaran_ewallet_loading"
        page.title = f"K5FooD - Menunggu {label_provider}"
        tampilkan_info("")
        render_content()
        page.update()
        jalankan_timer_ewallet()

    def tutup_ewallet_loading(e=None):
        state["tab"] = "pembayaran_ewallet"
        tampilkan_info("")
        page.title = "K5FooD - Pembayaran E-Wallet"
        render_content()
        page.update()
        jalankan_timer_ewallet()

    def ewallet_simulasi_berhasil(e=None):
        state["ewallet_deadline"] = None
        state["ewallet_order_kode"] = None

        lo = state["last_order"] or {"total": 0}
        if state["cart"]:
            first_item = next(
                (m for m in DUMMY_MENU if m["id"] == state["cart"][0]["id"]),
                None,
            )
            nama_aktivitas = first_item["nama"] if first_item else "Pesanan K5FooD"
            total_qty = sum(line["qty"] for line in state["cart"])
        else:
            nama_aktivitas = "Pesanan K5FooD"
            total_qty = 0

        state["order_history"].insert(
            0,
            {
                "waktu": _format_waktu_id(datetime.now()),
                "nama": nama_aktivitas,
                "qty": total_qty,
                "total": lo["total"],
            },
        )
        state["cart"].clear()
        state["promo"] = False
        state["metode_bayar"] = None
        state["show_ubah_alamat"] = False
        state["order_count"] += 1
        state["tab"] = "pembayaran_berhasil"
        page.title = "K5FooD - Pesanan Berhasil"
        tampilkan_info("")
        render_header()
        render_content()
        render_bottom_nav()
        page.update()
        jalankan_pending_animasi()

    def ewallet_simulasi_gagal(e=None):
        state["ewallet_deadline"] = None
        state["ewallet_order_kode"] = None
        state["tab"] = "pembayaran_gagal"
        page.title = "K5FooD - Pembayaran Gagal"
        tampilkan_info("")
        render_content()
        page.update()
        jalankan_pending_animasi()

    def tutup_transfer(e=None):
        state["transfer_deadline"] = None
        state["transfer_order_kode"] = None
        state["tab"] = "pembayaran"
        tampilkan_info("")
        page.title = "K5FooD - Pembayaran"
        render_content()
        page.update()

    def pilih_transfer_bank(bank_id: str):
        state["transfer_bank"] = bank_id
        tampilkan_info("")
        render_content()
        page.update()

    async def _loop_timer_transfer(token: int):
        while (
            state["tab"] == "pembayaran_transfer"
            and state.get("transfer_timer_token") == token
        ):
            await asyncio.sleep(1)
            if (
                state["tab"] != "pembayaran_transfer"
                or state.get("transfer_timer_token") != token
            ):
                break
            refs = state.get("transfer_timer_refs")
            if not refs:
                break
            deadline = refs["deadline"]
            durasi = refs["durasi"]
            sisa = max(0, int((deadline - datetime.now()).total_seconds() + 0.5))
            menit, detik = divmod(sisa, 60)

            refs["text"].value = f"{menit:02d}:{detik:02d}"
            refs["aktif"].expand = max(1, sisa)
            refs["aktif"].visible = sisa > 0
            refs["sisa"].expand = max(1, durasi - sisa)
            refs["sisa"].visible = sisa < durasi
            _safe_update(refs["text"], refs["bar"])

            if sisa <= 0:
                tampilkan_info(
                    "Batas waktu transfer habis. Silakan buat pesanan ulang."
                )
                _safe_update(info_area)
                break

    def jalankan_timer_transfer():
        state["transfer_timer_token"] = state.get("transfer_timer_token", 0) + 1
        page.run_task(_loop_timer_transfer, state["transfer_timer_token"])

    def konfirmasi_transfer_selesai(e=None):
        state["transfer_deadline"] = None
        state["transfer_order_kode"] = None

        if state["simulasi_gagal"]:
            state["tab"] = "pembayaran_gagal"
            page.title = "K5FooD - Pembayaran Gagal"
            render_content()
            page.update()
            jalankan_pending_animasi()
            return

        nama_bank = {
            "bca": "BCA",
            "mandiri": "Mandiri",
            "bni": "BNI",
            "bri": "BRI",
        }.get(state.get("transfer_bank", "bca"), "BCA")
        if state["last_order"]:
            state["last_order"]["metode_nama"] = f"Transfer Bank ({nama_bank})"

        lo = state["last_order"] or {"total": 0}
        if state["cart"]:
            first_item = next(
                (m for m in DUMMY_MENU if m["id"] == state["cart"][0]["id"]),
                None,
            )
            nama_aktivitas = first_item["nama"] if first_item else "Pesanan K5FooD"
            total_qty = sum(line["qty"] for line in state["cart"])
        else:
            nama_aktivitas = "Pesanan K5FooD"
            total_qty = 0

        state["order_history"].insert(
            0,
            {
                "waktu": _format_waktu_id(datetime.now()),
                "nama": nama_aktivitas,
                "qty": total_qty,
                "total": lo["total"],
            },
        )
        state["cart"].clear()
        state["promo"] = False
        state["metode_bayar"] = None
        state["show_ubah_alamat"] = False
        state["order_count"] += 1
        state["tab"] = "pembayaran_berhasil"
        page.title = "K5FooD - Pesanan Berhasil"
        tampilkan_info("")
        render_header()
        render_content()
        render_bottom_nav()
        page.update()
        jalankan_pending_animasi()

    def tutup_cod(e=None):
        state["cod_uang"] = None
        state["tab"] = "pembayaran"
        tampilkan_info("")
        page.title = "K5FooD - Pembayaran"
        render_content()
        page.update()

    def pilih_cod_uang(nominal: int):
        state["cod_uang"] = nominal
        tampilkan_info("")
        render_content()
        page.update()

    def konfirmasi_cod_selesai(e=None):
        if state["simulasi_gagal"]:
            state["cod_uang"] = None
            state["tab"] = "pembayaran_gagal"
            page.title = "K5FooD - Pembayaran Gagal"
            render_content()
            page.update()
            jalankan_pending_animasi()
            return

        lo = state["last_order"] or {"total": 0}
        total_num = int(lo.get("total", 0))
        uang_cod = state.get("cod_uang")
        if not isinstance(uang_cod, (int, float)) or uang_cod < total_num:
            uang_cod = total_num
        if state["last_order"]:
            state["last_order"]["metode_nama"] = (
                "COD (Uang Pas)"
                if uang_cod == total_num
                else f"COD (Siap {format_rp(int(uang_cod))})"
            )

        if state["cart"]:
            first_item = next(
                (m for m in DUMMY_MENU if m["id"] == state["cart"][0]["id"]),
                None,
            )
            nama_aktivitas = first_item["nama"] if first_item else "Pesanan K5FooD"
            total_qty = sum(line["qty"] for line in state["cart"])
        else:
            nama_aktivitas = "Pesanan K5FooD"
            total_qty = 0

        state["order_history"].insert(
            0,
            {
                "waktu": _format_waktu_id(datetime.now()),
                "nama": nama_aktivitas,
                "qty": total_qty,
                "total": lo["total"],
            },
        )
        state["cod_uang"] = None
        state["cart"].clear()
        state["promo"] = False
        state["metode_bayar"] = None
        state["show_ubah_alamat"] = False
        state["order_count"] += 1
        state["tab"] = "pembayaran_berhasil"
        page.title = "K5FooD - Pesanan Berhasil"
        tampilkan_info("")
        render_header()
        render_content()
        render_bottom_nav()
        page.update()
        jalankan_pending_animasi()

    def lacak_pesanan(e=None):
        tampilkan_info("Halaman lacak pesanan belum dibuat, itu next step.")
        page.update()

    def kembali_ke_beranda(e=None):
        state["tab"] = "beranda"
        tampilkan_info("")
        page.title = "K5FooD - Beranda"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    def coba_lagi_pembayaran(e=None):
        konfirmasi_pembayaran(is_retry=True)

    def ganti_metode_pembayaran(e=None):
        state["tab"] = "pembayaran"
        tampilkan_info("")
        page.title = "K5FooD - Pembayaran"
        render_content()
        page.update()

    def coba_ewallet(e=None):
        state["metode_bayar"] = "ewallet"
        state["tab"] = "pembayaran"
        tampilkan_info("")
        page.title = "K5FooD - Pembayaran"
        render_content()
        page.update()

    def kembali_ke_keranjang(e=None):
        state["tab"] = "keranjang"
        tampilkan_info("")
        page.title = "K5FooD - Keranjang"
        render_content()
        page.update()

    # Logika Profile
    def tutup_profile(e=None):
        tujuan = state["prev_tab"] if state["prev_tab"] in ("beranda", "menu") else "beranda"
        pindah_tab(tujuan)

    def toggle_edit_profile(e=None):
        buka_ubah_profile()

    def simpan_profile(e=None):
        baru = (nama_field.value or "").strip()
        if baru:
            state["profile_nama"] = baru.upper()
        state["edit_profile"] = False
        if state.get("pengaturan_section") == "edit_profil":
            state["pengaturan_section"] = None
        tampilkan_info("Profil berhasil diperbarui.")
        render_content()
        page.update()

    def toggle_vip(e=None):
        state["is_vip"] = not state["is_vip"]
        tampilkan_info(
            "Selamat! Membership VIP K5FooD aktif."
            if state["is_vip"]
            else "Status VIP dinonaktifkan."
        )
        render_content()
        page.update()

    def toggle_profile_section(sec: str):
        if sec == "alamat":
            buka_alamat()
            return
        state["profile_section"] = None if state["profile_section"] == sec else sec
        render_content()
        page.update()

    def info_favorit(e=None):
        if state["favorit"]:
            nama_fav = [m["nama"] for m in DUMMY_MENU if m["id"] in state["favorit"]]
            tampilkan_info(f"Favorit sesi ini: {', '.join(nama_fav)}.")
        else:
            tampilkan_info("Belum ada menu favorit baru di sesi ini.")
        page.update()

    def toggle_notif_setting(e=None):
        state["notif_aktif"] = not state["notif_aktif"]
        tampilkan_info(
            "Notifikasi pesanan & promo diaktifkan."
            if state["notif_aktif"]
            else "Notifikasi dimatikan."
        )
        render_content()
        page.update()

    def toggle_bahasa(e=None):
        state["bahasa"] = "English" if state["bahasa"] == "Indonesia" else "Indonesia"
        tampilkan_info(f"Bahasa aplikasi diatur ke {state['bahasa']}.")
        render_content()
        page.update()

    def info_bantuan(judul: str):
        pesan_map = {
            "Pusat Bantuan": "Hubungi CS K5FooD (08:00–22:00 WIB) untuk kendala pesanan.",
            "Syarat & Ketentuan": "Pesanan diproses sesuai urutan antrean dapur (FCFS/SJF).",
            "Tentang K5FooD": "K5FooD v1.0.0 • Simulasi Antrean & Pemesanan Makanan UMKM.",
            "Ganti Kata Sandi": "Mode demonstrasi tanpa login, kata sandi tidak diperlukan.",
            "Kebijakan Privasi": "Data pesanan disimpan sementara di memori lokal selama demo.",
            "Hubungi Kami": "Hubungi tim K5FooD di jam operasional 08:00–22:00 WIB.",
            "Beri Nilai Aplikasi": "Terima kasih! Feedback kamu sangat membantu K5FooD.",
        }
        tampilkan_info(pesan_map.get(judul, judul))
        page.update()

    def keluar_akun(e=None):
        if on_back:
            on_back()
            return
        tampilkan_info("Mode demonstrasi tanpa login (PRD Rev 1.1).")
        page.update()

    def toggle_sort(e):
        state["show_sort"] = not state["show_sort"]
        render_content()
        page.update()

    def pilih_sort(mode: str):
        state["sort_mode"] = mode
        render_content()
        page.update()

    def pilih_kategori(kat: str):
        state["kategori"] = kat
        render_content()
        page.update()

    def reset_filter(e):
        state["kategori"] = "Semua"
        state["keyword"] = ""
        state["sort_mode"] = "populer"
        search_field.value = ""
        state["show_notif"] = False
        tampilkan_info("")
        render_content()
        page.update()

    def toggle_lokasi(e):
        state["show_lokasi"] = not state["show_lokasi"]
        render_content()
        page.update()

    def pilih_lokasi(lok: str):
        state["lokasi"] = lok
        state["show_lokasi"] = False
        render_content()
        page.update()

    # Ikon kaca pembesar di tab Menu langsung membuka halaman Search penuh
    def toggle_menu_search(e):
        buka_search()

    def toggle_notif(e):
        state["show_notif"] = not state["show_notif"]
        tampilkan_info("Belum ada notifikasi baru saat ini." if state["show_notif"] else "")
        render_content()
        page.update()

    def toggle_menu_show_all(e):
        state["menu_show_all"] = not state["menu_show_all"]
        render_content()
        page.update()

    callbacks = {
        "buka_detail": buka_detail,
        "tutup_detail": tutup_detail,
        "tambah_ke_cart": tambah_ke_cart,
        "tutup_keranjang": tutup_keranjang,
        "ubah_qty_cart": ubah_qty_cart,
        "kosongkan_cart": kosongkan_cart,
        "toggle_promo": toggle_promo,
        "checkout": checkout,
        "tutup_pembayaran": tutup_pembayaran,
        "toggle_ubah_alamat": toggle_ubah_alamat,
        "pilih_alamat": pilih_alamat,
        "pilih_metode_bayar": pilih_metode_bayar,
        "info_ongkir": info_ongkir,
        "konfirmasi_pembayaran": konfirmasi_pembayaran,
        "tutup_qris": tutup_qris,
        "konfirmasi_qris_selesai": konfirmasi_qris_selesai,
        "tutup_ewallet": tutup_ewallet,
        "pilih_ewallet_provider": pilih_ewallet_provider,
        "mulai_bayar_ewallet": mulai_bayar_ewallet,
        "tutup_ewallet_loading": tutup_ewallet_loading,
        "ewallet_simulasi_berhasil": ewallet_simulasi_berhasil,
        "ewallet_simulasi_gagal": ewallet_simulasi_gagal,
        "tutup_transfer": tutup_transfer,
        "pilih_transfer_bank": pilih_transfer_bank,
        "konfirmasi_transfer_selesai": konfirmasi_transfer_selesai,
        "tutup_cod": tutup_cod,
        "pilih_cod_uang": pilih_cod_uang,
        "konfirmasi_cod_selesai": konfirmasi_cod_selesai,
        "lacak_pesanan": lacak_pesanan,
        "kembali_ke_beranda": kembali_ke_beranda,
        "coba_lagi_pembayaran": coba_lagi_pembayaran,
        "ganti_metode_pembayaran": ganti_metode_pembayaran,
        "coba_ewallet": coba_ewallet,
        "kembali_ke_keranjang": kembali_ke_keranjang,
        "tutup_profile": tutup_profile,
        "toggle_edit_profile": toggle_edit_profile,
        "simpan_profile": simpan_profile,
        "toggle_vip": toggle_vip,
        "toggle_profile_section": toggle_profile_section,
        "info_favorit": info_favorit,
        "toggle_notif_setting": toggle_notif_setting,
        "toggle_bahasa": toggle_bahasa,
        "info_bantuan": info_bantuan,
        "keluar_akun": keluar_akun,
        "buka_pengaturan": buka_pengaturan,
        "tutup_pengaturan": tutup_pengaturan,
        "toggle_pengaturan_section": toggle_pengaturan_section,
        "toggle_pengaturan_switch": toggle_pengaturan_switch,
        "toggle_ukuran_teks": toggle_ukuran_teks,
        "hapus_akun_konfirmasi": hapus_akun_konfirmasi,
        "buka_ubah_profile": buka_ubah_profile,
        "tutup_ubah_profile": tutup_ubah_profile,
        "simpan_ubah_profile": simpan_ubah_profile,
        "toggle_kelola_alamat_profile": toggle_kelola_alamat_profile,
        "pilih_foto_profile": pilih_foto_profile,
        "buka_alamat": buka_alamat,
        "tutup_alamat": tutup_alamat,
        "jadikan_alamat_utama": jadikan_alamat_utama,
        "minta_hapus_alamat": minta_hapus_alamat,
        "batal_hapus_alamat": batal_hapus_alamat,
        "konfirmasi_hapus_alamat": konfirmasi_hapus_alamat,
        "buka_alamat_form": buka_alamat_form,
        "tutup_alamat_form": tutup_alamat_form,
        "pilih_label_alamat": pilih_label_alamat,
        "toggle_alamat_utama_form": toggle_alamat_utama_form,
        "geser_peta_alamat": geser_peta_alamat,
        "gunakan_lokasi_saya": gunakan_lokasi_saya,
        "ubah_di_peta": ubah_di_peta,
        "simpan_alamat_form": simpan_alamat_form,
        "minta_hapus_alamat_form": minta_hapus_alamat_form,
        "batal_hapus_alamat_form": batal_hapus_alamat_form,
        "konfirmasi_hapus_alamat_form": konfirmasi_hapus_alamat_form,
        "drawer_ubah_profile": drawer_ubah_profile,
        "drawer_ganti_penjual": drawer_ganti_penjual,
        "drawer_pengaturan": drawer_pengaturan,
        "drawer_bantuan": drawer_bantuan,
        "drawer_sign_out": drawer_sign_out,
        "buka_search": buka_search,
        "tutup_search": tutup_search,
        "submit_search": submit_search,
        "isi_search_input": isi_search_input,
        "hapus_riwayat_search": hapus_riwayat_search,
        "hapus_semua_riwayat_search": hapus_semua_riwayat_search,
        "pilih_search_kategori": pilih_search_kategori,
        "reset_search": reset_search,
        "toggle_sort": toggle_sort,
        "pilih_sort": pilih_sort,
        "pilih_kategori": pilih_kategori,
        "reset_filter": reset_filter,
        "toggle_lokasi": toggle_lokasi,
        "pilih_lokasi": pilih_lokasi,
        "toggle_menu_search": toggle_menu_search,
        "toggle_notif": toggle_notif,
        "toggle_menu_show_all": toggle_menu_show_all,
        "ubah_qty": ubah_qty_detail,
        "toggle_addon": toggle_addon,
        "toggle_favorit": toggle_favorit,
        "submit_order": submit_order_detail,
        "pindah_tab": lambda tab: pindah_tab(tab),
    }

    search_header_area.content = build_search_header(
        search_page_field, search_clear_btn, callbacks
    )

    def render_header():
        header_area.content = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.IconButton(
                    icon=ft.Icons.MENU,
                    icon_color=TEXT_DARK,
                    on_click=buka_drawer,
                ),
                ft.Text(
                    "K5FooD",
                    font_family=FONT_HEADER,
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_DARK,
                ),
                ft.Container(
                    padding=6,
                    on_click=lambda e: pindah_tab("keranjang"),
                    content=buat_ikon_keranjang_badge(state["cart"], TEXT_DARK, size=24),
                ),
            ],
        )

    def render_content():
        is_detail = state["tab"] == "detail"
        is_cart = state["tab"] == "keranjang"
        is_pay = state["tab"] == "pembayaran"
        is_qris = state["tab"] == "pembayaran_qris"
        is_ewallet = state["tab"] == "pembayaran_ewallet"
        is_ewallet_loading = state["tab"] == "pembayaran_ewallet_loading"
        is_transfer = state["tab"] == "pembayaran_transfer"
        is_cod = state["tab"] == "pembayaran_cod"
        is_pay_ok = state["tab"] == "pembayaran_berhasil"
        is_pay_fail = state["tab"] == "pembayaran_gagal"
        is_profile = state["tab"] == "profile"
        is_search = state["tab"] == "search"
        is_pengaturan = state["tab"] == "pengaturan"
        is_ubah_profile = state["tab"] == "ubah_profile"
        is_alamat = state["tab"] == "alamat"
        is_alamat_form = state["tab"] == "alamat_form"
        is_status = is_pay_ok or is_pay_fail
        full = (
            is_detail
            or is_cart
            or is_pay
            or is_qris
            or is_ewallet
            or is_ewallet_loading
            or is_transfer
            or is_cod
            or is_status
            or is_search
            or is_pengaturan
            or is_ubah_profile
            or is_alamat
            or is_alamat_form
        )

        header_area.visible = not full and not is_profile
        search_header_area.visible = is_search
        bottom_nav_area.visible = not full
        detail_bottom_area.visible = (
            is_detail
            or is_cart
            or is_pay
            or is_qris
            or is_ewallet
            or is_ewallet_loading
            or is_transfer
            or is_cod
            or is_ubah_profile
            or is_alamat
            or is_alamat_form
        )

        if is_search:
            content_area.spacing = 12
            data_hasil = ambil_hasil_search() if state["search_mode"] == "result" else []
            content_area.controls = build_search_view(
                state, data_hasil, info_area, callbacks
            )
            render_search_cta()
            return

        render_search_cta()

        if is_ubah_profile:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 14
            content_area.controls = build_ubah_profile_view(
                state,
                info_area,
                ubah_nama_field,
                ubah_email_field,
                ubah_hp_field,
                ubah_nama_check_icon,
                detail_bottom_area,
                callbacks,
            )
            return

        if is_alamat:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_alamat_view(
                state, info_area, detail_bottom_area, callbacks
            )
            return

        if is_alamat_form:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=12, bottom=12)
            content_area.spacing = 14
            content_area.controls = build_alamat_form_view(
                state,
                info_area,
                alamat_penerima_field,
                alamat_hp_field,
                alamat_lengkap_field,
                alamat_catatan_field,
                detail_bottom_area,
                callbacks,
            )
            return

        detail_bottom_area.bgcolor = BG_COLOR
        detail_bottom_area.padding = ft.Padding.only(left=16, right=16, top=8, bottom=14)

        if is_pengaturan:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=14)
            content_area.spacing = 12
            content_area.controls = build_pengaturan_view(
                state, info_area, nama_field, callbacks
            )
            return

        if is_status:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=18)
            content_area.spacing = 14
            state["anim_token"] += 1
            if is_pay_ok:
                controls, anim_refs = build_pembayaran_berhasil_view(
                    state, info_area, callbacks
                )
                pending_anim["data"] = (
                    jalankan_animasi_berhasil,
                    anim_refs,
                    state["anim_token"],
                    "pembayaran_berhasil",
                )
            else:
                controls, anim_refs = build_pembayaran_gagal_view(
                    state, info_area, callbacks
                )
                pending_anim["data"] = (
                    jalankan_animasi_gagal,
                    anim_refs,
                    state["anim_token"],
                    "pembayaran_gagal",
                )
            content_area.controls = controls
            return

        if is_pay:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_pembayaran_view(
                state, info_area, detail_bottom_area, callbacks
            )
            return

        if is_qris:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_qris_view(
                state, info_area, detail_bottom_area, callbacks
            )
            return

        if is_ewallet:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_ewallet_view(
                state, info_area, detail_bottom_area, callbacks
            )
            return

        if is_ewallet_loading:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_ewallet_loading_view(
                state, info_area, detail_bottom_area, callbacks
            )
            return

        if is_transfer:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_transfer_view(
                state, info_area, detail_bottom_area, callbacks
            )
            return

        if is_cod:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_cod_view(
                state, info_area, detail_bottom_area, callbacks
            )
            return

        if is_cart:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=10)
            content_area.spacing = 12
            content_area.controls = build_cart_view(
                state, info_area, detail_bottom_area, callbacks
            )
            return

        if is_detail:
            content_wrapper.padding = ft.Padding.all(0)
            content_area.spacing = 0
            content_area.controls = build_detail_view(state, detail_bottom_area, callbacks)
            return

        if is_profile:
            content_wrapper.padding = ft.Padding.only(left=16, right=16, top=14, bottom=14)
            content_area.spacing = 12
            content_area.controls = build_profile_view(
                state, info_area, nama_field, callbacks
            )
            return

        content_wrapper.padding = ft.Padding.only(left=16, right=16, top=2, bottom=10)
        content_area.spacing = 10
        data_menu = ambil_menu_terfilter()

        if state["tab"] == "beranda":
            content_area.controls = build_beranda_controls(
                state, data_menu, search_field, info_area, callbacks
            )
        elif state["tab"] == "menu":
            content_area.controls = build_menu_controls(
                state, data_menu, search_field, info_area, menu_row, drag_menu, callbacks
            )

    def render_bottom_nav():
        daftar_tab = [
            ("beranda", "Beranda", ft.Icons.HOME),
            ("menu", "Menu", ft.Icons.RESTAURANT),
            ("keranjang", "Keranjang", ft.Icons.SHOPPING_CART_OUTLINED),
            ("profile", "Profile", ft.Icons.PERSON_OUTLINE),
        ]
        tombol_tab = []
        for key, label, ikon in daftar_tab:
            aktif = state["tab"] == key
            warna = GOLD_ACCENT if aktif else TEXT_MUTED
            visual_ikon = (
                buat_ikon_keranjang_badge(state["cart"], warna, size=22)
                if key == "keranjang"
                else ft.Container(
                    height=30,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ikon, color=warna, size=22),
                )
            )
            tombol_tab.append(
                ft.Container(
                    expand=True,
                    on_click=lambda e, k=key: pindah_tab(k),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=2,
                        tight=True,
                        controls=[
                            visual_ikon,
                            ft.Text(
                                label,
                                size=11,
                                color=warna,
                                weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.NORMAL,
                            ),
                        ],
                    ),
                )
            )
        bottom_nav_area.content = ft.Row(controls=tombol_tab)

    def pindah_tab(tab_baru: str):
        sembunyikan_drawer_instan()
        if tab_baru == "keranjang":
            buka_keranjang()
            return
        if tab_baru == "profile" and state["tab"] in ("beranda", "menu"):
            state["prev_tab"] = state["tab"]
        state["tab"] = tab_baru
        state["detail_item"] = None
        state["show_notif"] = False
        state["show_sort"] = False
        state["edit_profile"] = False
        state["pengaturan_section"] = None
        state["show_kelola_alamat_profile"] = False
        state["temp_avatar_path"] = None
        state["hapus_alamat_id"] = None
        state["confirm_hapus_form"] = False
        tampilkan_info("")
        page.title = f"K5FooD - {tab_baru.capitalize()}"
        render_header()
        render_content()
        render_bottom_nav()
        page.update()

    render_header()
    render_content()
    render_bottom_nav()

    main_column = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
        bgcolor=BG_COLOR,
        content=ft.Column(
            expand=True,
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                header_area,
                search_header_area,
                content_wrapper,
                detail_bottom_area,
                bottom_nav_area,
            ],
        ),
    )

    page.add(
        ft.Stack(
            expand=True,
            controls=[main_column, search_cta_overlay, drawer_overlay],
        )
    )
    jalankan_pending_animasi()