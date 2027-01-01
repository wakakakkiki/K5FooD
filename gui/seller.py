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
    TEXT_MUTED,
    soft_shadow,
)
from gui.views.penjual_antrean_view import build_antrean_penjual_view
from gui.views.penjual_dashboard_view import (
    PENJUAL_DOT_DIMASAK,
    PENJUAL_DOT_GOLD,
    build_dashboard_penjual_view,
    build_penjual_bottom_nav,
)
from gui.views.penjual_hasil_view import build_hasil_penjual_view
from gui.views.penjual_sidebar_view import build_penjual_sidebar

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PENJUAL_DOT_SIAP = "#3B6E8C"
HEADER_GOLD_TITLE = "#D9B55A"
HEADER_LIGHT_ICON = "#EAECE8"
SCROLL_THRESHOLD_HEADER = 125

_JUDUL_TAB = {
    "menu": (
        "Kelola Menu",
        "Tambah, edit harga, dan atur ketersediaan menu siap disambung.",
        ft.Icons.RESTAURANT,
    ),
}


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
        "penjual_pesanan": buat_data_pesanan_awal(),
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
    info_area = ft.Container(visible=False)
    overlay_area = ft.Container(
        visible=False,
        padding=ft.Padding.only(left=20, right=20, top=4, bottom=10),
    )
    sidebar_layer = ft.Container(
        left=0,
        right=0,
        top=0,
        bottom=0,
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
        warna_hamburger = HEADER_LIGHT_ICON if is_dark else TEXT_DARK
        warna_judul = HEADER_GOLD_TITLE if is_dark else ORDER_GREEN

        tombol_kiri = ft.Container(
            width=38,
            height=38,
            border_radius=19,
            alignment=ft.Alignment.CENTER_LEFT,
            on_click=buka_menu_penjual,
            content=ft.Icon(ft.Icons.MENU, size=24, color=warna_hamburger),
        )

        if is_ringkasan:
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
                        size=19 if is_ringkasan else 18,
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
        header_divider.visible = not is_dark

    def _buat_placeholder_tab(tab_id: str) -> list:
        judul, deskripsi, icon = _JUDUL_TAB[tab_id]
        kartu = ft.Container(
            bgcolor=CARD_BG,
            border_radius=22,
            shadow=soft_shadow(),
            padding=ft.Padding.symmetric(horizontal=22, vertical=28),
            content=ft.Column(
                spacing=10,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=54,
                        height=54,
                        border_radius=27,
                        bgcolor="#EAF2EE",
                        alignment=ft.Alignment.CENTER,
                        content=ft.Icon(icon, size=26, color=ORDER_GREEN),
                    ),
                    ft.Text(
                        judul,
                        font_family=FONT_HEADER,
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ORDER_GREEN,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        deskripsi,
                        size=12.5,
                        color=TEXT_MUTED,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
            ),
        )

        bottom_nav_area.padding = ft.Padding.all(0)
        bottom_nav_area.bgcolor = CARD_BG
        bottom_nav_area.content = build_penjual_bottom_nav(tab_id, ganti_tab_penjual)

        return [kartu]

    def buka_menu_penjual(e=None):
        state["show_metode_dropdown"] = False
        _sembunyikan_info()
        state["show_penjual_menu"] = not state["show_penjual_menu"]
        render()

    def tutup_menu_penjual(e=None):
        state["show_penjual_menu"] = False
        render()

    def kembali_pilih_peran(e=None):
        state["show_penjual_menu"] = False
        if on_back:
            on_back()
        else:
            render()

    def keluar_penjual(e=None):
        state["show_penjual_menu"] = False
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
        state["antrean_filter"] = "semua"
        state["header_scrolled"] = False
        _sembunyikan_info()
        state["penjual_tab"] = "antrean"
        render()

    def tambah_pesanan_offline(e=None):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        _tampilkan_info("Form Tambah Pesanan Offline siap dilanjut di step berikutnya.")
        render()

    def pilih_status_penjual(status_id: str):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        state["penjual_status_filter"] = status_id
        state["antrean_filter"] = status_id
        state["header_scrolled"] = False
        state["penjual_tab"] = "antrean"
        _sembunyikan_info()
        render()

    def ganti_tab_penjual(tab_id: str):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        _sembunyikan_info()
        state["sim_info"] = None
        state["sim_export_info"] = None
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
                break
        render()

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
            render()
            return

        if not (5 <= jumlah <= 500):
            state["sim_info"] = "Jumlah Pesanan harus antara 5 sampai 500."
            state["sim_error"] = True
            render()
            return
        if not (0 <= persen <= 100):
            state["sim_info"] = "Persen Ojol harus antara 0 sampai 100%."
            state["sim_error"] = True
            render()
            return
        if not (1 <= batas <= 180):
            state["sim_info"] = "Batas Toleransi harus antara 1 sampai 180 menit."
            state["sim_error"] = True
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
        state["sim_info"] = (
            f"Simulasi selesai. Rata-rata tunggu terendah: {hasil['strategi_terbaik']}."
        )
        state["sim_error"] = False
        state["sim_export_info"] = None
        state["sim_export_error"] = False
        render()

    def ekspor_simulasi_csv(e=None):
        sim_hasil = state.get("sim_hasil")
        if not sim_hasil:
            state["sim_export_info"] = "Belum ada hasil simulasi untuk diekspor."
            state["sim_export_error"] = True
            render()
            return
        try:
            path_csv = simpan_simulasi_csv(sim_hasil)
            rel_path = os.path.join("exports", os.path.basename(path_csv))
            state["sim_export_info"] = f"Berhasil diekspor ke {rel_path}"
            state["sim_export_error"] = False
        except OSError as err:
            state["sim_export_info"] = f"Gagal ekspor CSV: {err}"
            state["sim_export_error"] = True
        render()

    callbacks = {
        "buka_menu_penjual": buka_menu_penjual,
        "tutup_menu_penjual": tutup_menu_penjual,
        "kembali_pilih_peran": kembali_pilih_peran,
        "keluar_penjual": keluar_penjual,
        "ubah_profil_penjual": ubah_profil_penjual,
        "buka_pengaturan_penjual": buka_pengaturan_penjual,
        "buka_bantuan_penjual": buka_bantuan_penjual,
        "buka_notif_penjual": buka_notif_penjual,
        "lihat_antrean": lihat_antrean,
        "tambah_pesanan_offline": tambah_pesanan_offline,
        "pilih_status_penjual": pilih_status_penjual,
        "ganti_tab_penjual": ganti_tab_penjual,
        "toggle_metode_dropdown": toggle_metode_dropdown,
        "pilih_metode_antrean": pilih_metode_antrean,
        "pilih_filter_antrean": pilih_filter_antrean,
        "ubah_status_pesanan": ubah_status_pesanan,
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
        elif tab_aktif == "antrean":
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=63)
            scroll_area.spacing = 14
            konten = build_antrean_penjual_view(state, callbacks, bottom_nav_area)[1:]
            scroll_area.controls = [ft.Container(height=0), *konten, ft.Container(height=4)]
        elif tab_aktif == "hasil":
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=63)
            scroll_area.spacing = 14
            konten = build_hasil_penjual_view(state, callbacks, bottom_nav_area)[1:]
            scroll_area.controls = [ft.Container(height=0), *konten, ft.Container(height=4)]
        else:
            scroll_wrapper.padding = ft.Padding.only(left=20, right=20, top=63)
            scroll_area.spacing = 14
            konten = _buat_placeholder_tab(tab_aktif)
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
                sidebar_layer,
            ],
        )
    )
    render()