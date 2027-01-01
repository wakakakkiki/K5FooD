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

PENJUAL_DOT_SIAP = "#3B6E8C"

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
        "penjual_tab": "ringkasan",
        "penjual_status_filter": "baru",
        "antrean_filter": "semua",
        "penjual_metode": "FIFO",
        "show_penjual_menu": False,
        "show_metode_dropdown": False,
        "penjual_pesanan": buat_data_pesanan_awal(),
        "penjual_ringkasan": {
            "total": 0,
            "online": 0,
            "offline": 0,
            "terlambat": 0,
            "avg_tunggu_detik": 0,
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
        padding=ft.Padding.only(left=20, right=20, top=10, bottom=4),
    )
    scroll_area = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        spacing=14,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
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
        }
        state["penjual_status_list"] = [
            {"id": "baru", "label": "Baru", "count": counts["baru"], "dot": PENJUAL_DOT_GOLD},
            {"id": "dimasak", "label": "Dimasak", "count": counts["dimasak"], "dot": PENJUAL_DOT_DIMASAK},
            {"id": "siap", "label": "Siap", "count": counts["siap"], "dot": PENJUAL_DOT_SIAP},
            {"id": "selesai", "label": "Selesai", "count": counts["selesai"], "dot": ORDER_GREEN},
        ]
        state["penjual_hasil_algo"] = hasil

    def _tampilkan_info(pesan: str):
        info_area.visible = True
        info_area.content = ft.Container(
            bgcolor="#EAF2EE",
            border_radius=12,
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

    def _buat_header() -> ft.Row:
        return ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=40,
                    height=40,
                    border_radius=20,
                    alignment=ft.Alignment.CENTER,
                    on_click=buka_menu_penjual,
                    content=ft.Icon(ft.Icons.MENU, size=24, color=TEXT_DARK),
                ),
                ft.Text(
                    "K5FooD",
                    font_family=FONT_HEADER,
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Container(width=40, height=40),
            ],
        )

    def _buat_panel_menu() -> ft.Container:
        return ft.Container(
            bgcolor=CARD_BG,
            border_radius=16,
            border=ft.Border.all(1, BORDER_LIGHT),
            shadow=soft_shadow(),
            padding=ft.Padding.symmetric(horizontal=14, vertical=10),
            content=ft.Column(
                spacing=8,
                tight=True,
                controls=[
                    ft.Container(
                        padding=ft.Padding.symmetric(horizontal=8, vertical=8),
                        border_radius=10,
                        on_click=lambda e: on_back() if on_back else None,
                        content=ft.Row(
                            spacing=10,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(ft.Icons.SWAP_HORIZ, size=19, color=ORDER_GREEN),
                                ft.Text(
                                    "Kembali ke Pilih Peran",
                                    size=13,
                                    weight=ft.FontWeight.W_600,
                                    color=TEXT_DARK,
                                ),
                            ],
                        ),
                    ),
                ],
            ),
        )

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
        state["show_penjual_menu"] = not state["show_penjual_menu"]
        render()

    def lihat_antrean(e=None):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        state["antrean_filter"] = "semua"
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
        if status_id == "terlambat":
            state["antrean_filter"] = "terlambat"
            state["penjual_tab"] = "antrean"
        _sembunyikan_info()
        render()

    def ganti_tab_penjual(tab_id: str):
        state["show_penjual_menu"] = False
        state["show_metode_dropdown"] = False
        _sembunyikan_info()
        state["sim_info"] = None
        state["sim_export_info"] = None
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
        if tab_aktif == "ringkasan":
            konten = build_dashboard_penjual_view(state, callbacks, bottom_nav_area)[1:]
        elif tab_aktif == "antrean":
            konten = build_antrean_penjual_view(state, callbacks, bottom_nav_area)[1:]
        elif tab_aktif == "hasil":
            konten = build_hasil_penjual_view(state, callbacks, bottom_nav_area)[1:]
        else:
            konten = _buat_placeholder_tab(tab_aktif)

        sisipan = []
        if state.get("show_penjual_menu"):
            sisipan.append(_buat_panel_menu())
        if info_area.visible:
            sisipan.append(info_area)

        if sisipan:
            overlay_area.visible = True
            overlay_area.content = ft.Column(
                spacing=8,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=sisipan,
            )
        else:
            overlay_area.visible = False
            overlay_area.content = None

        scroll_area.controls = [
            ft.Container(height=0),
            *konten,
            ft.Container(height=4),
        ]
        page.update()

    top_area = ft.Container(
        bgcolor=BG_COLOR,
        content=ft.Column(
            spacing=0,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    padding=ft.Padding.only(left=20, right=20, top=12, bottom=10),
                    content=_buat_header(),
                ),
                ft.Container(height=1, bgcolor=BORDER_LIGHT),
                overlay_area,
            ],
        ),
    )

    page.clean()
    page.add(
        ft.Column(
            expand=True,
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                top_area,
                ft.Container(
                    expand=True,
                    padding=ft.Padding.symmetric(horizontal=20),
                    content=scroll_area,
                ),
                bottom_nav_area,
            ],
        )
    )
    render()