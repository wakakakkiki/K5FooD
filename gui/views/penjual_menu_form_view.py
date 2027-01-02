import os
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

INPUT_BORDER = "#D5DBD7"
REQUIRED_RED = "#C04A38"
CAMERA_CIRCLE_BG = "#D3ECDC"
CAMERA_BORDER = "#A8C6B1"
STEPPER_OFF_BG = "#EFECE6"
TOGGLE_OFF_BG = "#E5E1D9"
DIVIDER_SOFT = "#ECE9E2"
PREVIEW_PLACEHOLDER_BG = "#F3F0EA"
BTN_DISABLED_BG = "#85948B"
BTN_DOT_GOLD = "#E8CF8E"
BADGE_BG = "#082717"
ERROR_BG = "#FDE1DF"
ERROR_FG = "#B83933"

MAX_NAMA = 30
MAX_DESC = 40
MAX_FOTO_MB = 2.0

KATEGORI_OPTIONS = [
    ("Makanan", ft.Icons.RESTAURANT),
    ("Minuman", ft.Icons.LOCAL_CAFE_OUTLINED),
    ("Paket", ft.Icons.INVENTORY_2_OUTLINED),
    ("Snack", ft.Icons.COOKIE_OUTLINED),
]

BADGE_OPTIONS = ["Tanpa Badge", "Terlaris", "Hemat", "Pilihan Chef"]


def _format_rp_padat(angka: int) -> str:
    return f"Rp{int(angka):,}".replace(",", ".")


def _parse_harga(raw) -> int:
    bersih = (
        str(raw or "")
        .replace(".", "")
        .replace(",", "")
        .replace("Rp", "")
        .replace("rp", "")
        .strip()
    )
    try:
        val = int(bersih)
        return val if val > 0 else 0
    except ValueError:
        return 0


def _pilih_file_gambar_lokal() -> tuple[str | None, str | None]:
    try:
        import tkinter as tk
        from tkinter import filedialog

        root = tk.Tk()
        root.withdraw()
        try:
            root.attributes("-topmost", True)
        except Exception:
            pass
        path = filedialog.askopenfilename(
            title="Pilih Foto Menu",
            filetypes=[("Gambar", "*.png *.jpg *.jpeg *.webp")],
        )
        root.destroy()
    except Exception as err:
        return None, f"Gagal membuka dialog file: {err}"

    if not path:
        return None, None

    try:
        ukuran_mb = os.path.getsize(path) / (1024 * 1024)
    except OSError:
        return None, "File gambar tidak bisa dibaca."

    if ukuran_mb > MAX_FOTO_MB:
        return None, f"Ukuran file {ukuran_mb:.1f} MB melebihi batas maks. 2 MB."

    return path, None


def _label_field(judul: str, wajib: bool = False, counter_ctrl: ft.Text | None = None) -> ft.Row:
    kiri = [
        ft.Text(judul, size=12, weight=ft.FontWeight.W_600, color=TEXT_DARK),
    ]
    if wajib:
        kiri.append(
            ft.Text("*", size=12, weight=ft.FontWeight.BOLD, color=REQUIRED_RED)
        )
    kanan = counter_ctrl if counter_ctrl is not None else ft.Container()
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Row(spacing=3, tight=True, controls=kiri),
            kanan,
        ],
    )


def _toggle_switch(tersedia: bool, on_click) -> ft.Container:
    return ft.Container(
        width=46,
        height=26,
        border_radius=13,
        bgcolor=ORDER_GREEN if tersedia else TOGGLE_OFF_BG,
        padding=ft.Padding.all(3),
        alignment=ft.Alignment.CENTER_RIGHT if tersedia else ft.Alignment.CENTER_LEFT,
        on_click=on_click,
        content=ft.Container(
            width=20,
            height=20,
            border_radius=10,
            bgcolor=CARD_BG,
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=4,
                color=ft.Colors.with_opacity(0.14, "#000000"),
                offset=ft.Offset(0, 1),
            ),
        ),
    )


def build_menu_form_view(
    state: dict,
    callbacks: dict,
    bottom_nav_area: ft.Container,
) -> list:
    is_edit = state.get("menu_edit_id") is not None
    form = state.setdefault("menu_form", {})
    form.setdefault("nama", "")
    form.setdefault("deskripsi", "")
    form.setdefault("kategori", "Makanan")
    form.setdefault("harga", "")
    form.setdefault("waktu", "10")
    form.setdefault("tersedia", True)
    form.setdefault("badge", "Tanpa Badge")
    form.setdefault("foto", None)

    try:
        waktu_val = max(1, min(180, int(str(form.get("waktu", "10")).strip() or "10")))
    except ValueError:
        waktu_val = 10
        form["waktu"] = "10"

    nama_awal = str(form["nama"])
    desc_awal = str(form["deskripsi"])
    harga_awal_int = _parse_harga(form["harga"])
    badge_awal = str(form["badge"])
    foto_path = form.get("foto")
    ada_foto = bool(foto_path and os.path.exists(str(foto_path)))

    # === Refs untuk update in-place tanpa reset scroll / fokus ===
    counter_nama = ft.Text(f"{len(nama_awal)}/{MAX_NAMA}", size=11, color=TEXT_MUTED)
    counter_desc = ft.Text(f"{len(desc_awal)}/{MAX_DESC}", size=11, color=TEXT_MUTED)

    preview_nama = ft.Text(
        nama_awal.strip() or "Nama Menu",
        size=13,
        weight=ft.FontWeight.BOLD,
        color=TEXT_DARK if nama_awal.strip() else "#6F7470",
        max_lines=1,
        overflow=ft.TextOverflow.ELLIPSIS,
    )
    preview_desc = ft.Text(
        desc_awal.strip() or "Deskripsi singkat",
        size=10.5,
        color=TEXT_MUTED,
        max_lines=1,
        overflow=ft.TextOverflow.ELLIPSIS,
    )
    preview_harga = ft.Text(
        _format_rp_padat(harga_awal_int),
        size=13,
        weight=ft.FontWeight.BOLD,
        color=ORDER_GREEN,
    )
    preview_badge_text = ft.Text(
        badge_awal if badge_awal != "Tanpa Badge" else "",
        size=9.5,
        weight=ft.FontWeight.W_600,
        color=CARD_BG,
    )
    preview_badge = ft.Container(
        left=8,
        top=8,
        visible=(badge_awal != "Tanpa Badge"),
        bgcolor=BADGE_BG,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=8, vertical=3),
        content=preview_badge_text,
    )

    error_text = ft.Text(
        str(state.get("menu_form_error") or ""),
        size=11.5,
        color=ERROR_FG,
        text_align=ft.TextAlign.CENTER,
    )
    error_banner = ft.Container(
        visible=bool(state.get("menu_form_error")),
        bgcolor=ERROR_BG,
        border_radius=12,
        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        content=error_text,
    )

    dot_simpan = ft.Container(
        width=7,
        height=7,
        border_radius=4,
        bgcolor=BTN_DOT_GOLD,
    )
    lbl_simpan = ft.Text(
        "Simpan Perubahan" if is_edit else "Simpan Menu",
        size=13.5,
        weight=ft.FontWeight.W_600,
        color=CARD_BG,
    )
    btn_simpan = ft.Container(
        height=46,
        border_radius=23,
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["simpan_form_menu"],
        content=ft.Row(
            spacing=8,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[dot_simpan, lbl_simpan],
        ),
    )

    def _refresh_simpan_state(e=None):
        valid = (
            bool(str(form.get("nama", "")).strip())
            and bool(str(form.get("deskripsi", "")).strip())
            and _parse_harga(form.get("harga", "")) > 0
        )
        btn_simpan.bgcolor = ORDER_GREEN if valid else BTN_DISABLED_BG
        dot_simpan.visible = not valid
        if e:
            e.page.update()

    # === 1. Upload Foto ===
    def _on_pilih_foto(e):
        path, err = _pilih_file_gambar_lokal()
        if err:
            error_text.value = err
            error_banner.visible = True
            error_banner.update()
            return
        if path:
            callbacks["pilih_foto_menu"](path)

    if ada_foto:
        isi_foto = ft.Stack(
            height=176,
            controls=[
                ft.Container(
                    left=0,
                    right=0,
                    top=0,
                    bottom=0,
                    border_radius=14,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    on_click=_on_pilih_foto,
                    content=ft.Image(
                        src=str(foto_path),
                        width=400,
                        height=176,
                        fit=ft.BoxFit.COVER,
                    ),
                ),
                ft.Container(
                    right=10,
                    top=10,
                    width=30,
                    height=30,
                    border_radius=15,
                    bgcolor=ft.Colors.with_opacity(0.65, "#000000"),
                    alignment=ft.Alignment.CENTER,
                    on_click=callbacks["hapus_foto_menu"],
                    content=ft.Icon(ft.Icons.CLOSE, size=16, color=CARD_BG),
                ),
                ft.Container(
                    right=10,
                    bottom=10,
                    bgcolor=ft.Colors.with_opacity(0.75, "#1F3D2B"),
                    border_radius=16,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                    on_click=_on_pilih_foto,
                    content=ft.Row(
                        spacing=4,
                        tight=True,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(ft.Icons.CAMERA_ALT_OUTLINED, size=13, color=CARD_BG),
                            ft.Text("Ganti Foto", size=11, weight=ft.FontWeight.W_600, color=CARD_BG),
                        ],
                    ),
                ),
            ],
        )
    else:
        isi_foto = ft.Container(
            height=176,
            border_radius=14,
            border=ft.Border.all(1.5, CAMERA_BORDER),
            alignment=ft.Alignment.CENTER,
            on_click=_on_pilih_foto,
            content=ft.Column(
                spacing=8,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=52,
                        height=52,
                        border_radius=26,
                        bgcolor=CAMERA_CIRCLE_BG,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Icon(
                            ft.Icons.CAMERA_ALT_OUTLINED,
                            size=24,
                            color=ORDER_GREEN,
                        ),
                    ),
                    ft.Text(
                        "Tambah Foto Menu",
                        size=14,
                        weight=ft.FontWeight.W_600,
                        color=ORDER_GREEN,
                    ),
                    ft.Text(
                        "Foto piring dari atas, background polos,\nmaks. 2 MB",
                        size=11,
                        color=TEXT_MUTED,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
            ),
        )

    section_foto = ft.Column(
        spacing=6,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=20,
                shadow=soft_shadow(),
                padding=ft.Padding.all(12),
                content=isi_foto,
            ),
            ft.Text(
                "Foto ini tampil di kartu menu pelanggan.",
                size=10.5,
                color=TEXT_MUTED,
            ),
        ],
    )

    # === 2. Nama Menu ===
    def _on_nama_change(e):
        val = e.control.value or ""
        if len(val) > MAX_NAMA:
            val = val[:MAX_NAMA]
            e.control.value = val
            e.control.update()
        form["nama"] = val
        counter_nama.value = f"{len(val)}/{MAX_NAMA}"
        counter_nama.update()
        nama_bersih = val.strip()
        preview_nama.value = nama_bersih or "Nama Menu"
        preview_nama.color = TEXT_DARK if nama_bersih else "#6F7470"
        preview_nama.update()
        if error_banner.visible:
            error_banner.visible = False
            error_banner.update()
        _refresh_simpan_state(e)

    section_nama = ft.Column(
        spacing=6,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            _label_field("Nama Menu", wajib=True, counter_ctrl=counter_nama),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=14,
                border=ft.Border.all(1, INPUT_BORDER),
                padding=ft.Padding.symmetric(horizontal=14, vertical=4),
                content=ft.Row(
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.RESTAURANT, size=19, color="#5F6662"),
                        ft.TextField(
                            value=nama_awal,
                            hint_text="Contoh: Nasi Goreng Spesial",
                            hint_style=ft.TextStyle(color="#9AA09C", size=13),
                            border=ft.InputBorder.NONE,
                            dense=True,
                            expand=True,
                            content_padding=ft.Padding.symmetric(vertical=9, horizontal=0),
                            text_size=13.5,
                            color=TEXT_DARK,
                            cursor_color=ORDER_GREEN,
                            on_change=_on_nama_change,
                        ),
                    ],
                ),
            ),
        ],
    )

    # === 3. Deskripsi Singkat ===
    def _on_desc_change(e):
        val = e.control.value or ""
        if len(val) > MAX_DESC:
            val = val[:MAX_DESC]
            e.control.value = val
            e.control.update()
        form["deskripsi"] = val
        counter_desc.value = f"{len(val)}/{MAX_DESC}"
        counter_desc.update()
        preview_desc.value = val.strip() or "Deskripsi singkat"
        preview_desc.update()
        _refresh_simpan_state(e)

    section_desc = ft.Column(
        spacing=6,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            _label_field("Deskripsi Singkat", wajib=True, counter_ctrl=counter_desc),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=14,
                border=ft.Border.all(1, INPUT_BORDER),
                padding=ft.Padding.symmetric(horizontal=14, vertical=4),
                content=ft.Row(
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.NOTES, size=19, color="#5F6662"),
                        ft.TextField(
                            value=desc_awal,
                            hint_text="Contoh: Telur + sate ayam",
                            hint_style=ft.TextStyle(color="#9AA09C", size=13),
                            border=ft.InputBorder.NONE,
                            dense=True,
                            expand=True,
                            content_padding=ft.Padding.symmetric(vertical=9, horizontal=0),
                            text_size=13.5,
                            color=TEXT_DARK,
                            cursor_color=ORDER_GREEN,
                            on_change=_on_desc_change,
                        ),
                    ],
                ),
            ),
            ft.Text(
                "Satu baris, tampil di bawah nama menu.",
                size=10.5,
                color=TEXT_MUTED,
            ),
        ],
    )

    # === 4. Kategori ===
    kat_refs = {}

    def _on_pilih_kat(e, kat_nama: str):
        form["kategori"] = kat_nama
        for nama_k, (box, ico, txt) in kat_refs.items():
            aktif = nama_k == kat_nama
            box.bgcolor = ORDER_GREEN if aktif else CARD_BG
            box.border = None if aktif else ft.Border.all(1, INPUT_BORDER)
            ico.color = CARD_BG if aktif else "#4C524E"
            txt.color = CARD_BG if aktif else TEXT_DARK
            txt.weight = ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500
            box.update()

    kat_chips = []
    for kat_nama, kat_ikon in KATEGORI_OPTIONS:
        aktif = kat_nama == form.get("kategori", "Makanan")
        ico = ft.Icon(kat_ikon, size=16, color=CARD_BG if aktif else "#4C524E")
        txt = ft.Text(
            kat_nama,
            size=12,
            weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
            color=CARD_BG if aktif else TEXT_DARK,
        )
        box = ft.Container(
            bgcolor=ORDER_GREEN if aktif else CARD_BG,
            border=None if aktif else ft.Border.all(1, INPUT_BORDER),
            border_radius=20,
            padding=ft.Padding.symmetric(horizontal=14, vertical=8),
            on_click=lambda e, k=kat_nama: _on_pilih_kat(e, k),
            content=ft.Row(
                spacing=6,
                tight=True,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[ico, txt],
            ),
        )
        kat_refs[kat_nama] = (box, ico, txt)
        kat_chips.append(box)

    section_kategori = ft.Column(
        spacing=8,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            _label_field("Kategori", wajib=True),
            ft.Row(
                wrap=True,
                spacing=8,
                run_spacing=8,
                controls=kat_chips,
            ),
        ],
    )

    # === 5. Harga ===
    def _on_harga_change(e):
        val = e.control.value or ""
        form["harga"] = val
        preview_harga.value = _format_rp_padat(_parse_harga(val))
        preview_harga.update()
        if error_banner.visible:
            error_banner.visible = False
            error_banner.update()
        _refresh_simpan_state(e)

    section_harga = ft.Column(
        spacing=6,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            _label_field("Harga", wajib=True),
            ft.Container(
                bgcolor=CARD_BG,
                border_radius=14,
                border=ft.Border.all(1, INPUT_BORDER),
                padding=ft.Padding.symmetric(horizontal=14, vertical=4),
                content=ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.PAYMENTS_OUTLINED, size=19, color="#5F6662"),
                        ft.Text(
                            "Rp",
                            size=13.5,
                            weight=ft.FontWeight.W_600,
                            color=TEXT_DARK,
                        ),
                        ft.TextField(
                            value=str(form.get("harga", "")),
                            hint_text="0",
                            hint_style=ft.TextStyle(color="#9AA09C", size=13.5),
                            border=ft.InputBorder.NONE,
                            dense=True,
                            expand=True,
                            keyboard_type=ft.KeyboardType.NUMBER,
                            content_padding=ft.Padding.symmetric(vertical=9, horizontal=0),
                            text_size=13.5,
                            color=TEXT_DARK,
                            cursor_color=ORDER_GREEN,
                            on_change=_on_harga_change,
                        ),
                    ],
                ),
            ),
        ],
    )

    # === 6. Pengaturan Menu (Stepper Waktu & Toggle Ketersediaan) ===
    lbl_waktu = ft.Text(
        f"{waktu_val} mnt",
        size=13,
        weight=ft.FontWeight.BOLD,
        color=ORDER_GREEN,
        text_align=ft.TextAlign.CENTER,
    )
    ikon_minus = ft.Icon(
        ft.Icons.REMOVE,
        size=16,
        color="#9BA19D" if waktu_val <= 1 else ORDER_GREEN,
    )
    btn_minus = ft.Container(
        width=32,
        height=32,
        border_radius=16,
        bgcolor=STEPPER_OFF_BG if waktu_val <= 1 else "#E6ECE8",
        alignment=ft.Alignment.CENTER,
        content=ikon_minus,
    )

    def _ubah_waktu(delta: int):
        try:
            sekarang = int(str(form.get("waktu", "10")).strip() or "10")
        except ValueError:
            sekarang = 10
        baru = max(1, min(180, sekarang + delta))
        form["waktu"] = str(baru)
        lbl_waktu.value = f"{baru} mnt"
        lbl_waktu.update()
        btn_minus.bgcolor = STEPPER_OFF_BG if baru <= 1 else "#E6ECE8"
        ikon_minus.color = "#9BA19D" if baru <= 1 else ORDER_GREEN
        btn_minus.update()

    btn_minus.on_click = lambda e: _ubah_waktu(-1)
    btn_plus = ft.Container(
        width=32,
        height=32,
        border_radius=16,
        bgcolor=ORDER_GREEN,
        alignment=ft.Alignment.CENTER,
        on_click=lambda e: _ubah_waktu(1),
        content=ft.Icon(ft.Icons.ADD, size=16, color=CARD_BG),
    )

    tersedia_awal = bool(form.get("tersedia", True))
    lbl_tersedia_sub = ft.Text(
        "Menu bisa dipesan pelanggan" if tersedia_awal else "Menu disembunyikan sementara",
        size=10.5,
        color=TEXT_MUTED,
    )
    lbl_tersedia_status = ft.Text(
        "Tersedia" if tersedia_awal else "Habis",
        size=11.5,
        weight=ft.FontWeight.W_600,
        color=ORDER_GREEN if tersedia_awal else TEXT_MUTED,
    )
    switch_tersedia = _toggle_switch(tersedia_awal, on_click=None)

    def _on_toggle_tersedia(e):
        baru = not bool(form.get("tersedia", True))
        form["tersedia"] = baru
        switch_tersedia.bgcolor = ORDER_GREEN if baru else TOGGLE_OFF_BG
        switch_tersedia.alignment = (
            ft.Alignment.CENTER_RIGHT if baru else ft.Alignment.CENTER_LEFT
        )
        switch_tersedia.update()
        lbl_tersedia_status.value = "Tersedia" if baru else "Habis"
        lbl_tersedia_status.color = ORDER_GREEN if baru else TEXT_MUTED
        lbl_tersedia_status.update()
        lbl_tersedia_sub.value = (
            "Menu bisa dipesan pelanggan" if baru else "Menu disembunyikan sementara"
        )
        lbl_tersedia_sub.update()

    switch_tersedia.on_click = _on_toggle_tersedia

    card_pengaturan = ft.Container(
        bgcolor=CARD_BG,
        border_radius=20,
        shadow=soft_shadow(),
        padding=ft.Padding.symmetric(horizontal=18, vertical=18),
        content=ft.Column(
            spacing=14,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Text(
                    "Pengaturan Menu",
                    font_family=FONT_HEADER,
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color=ORDER_GREEN,
                ),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            expand=True,
                            spacing=10,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(ft.Icons.SCHEDULE, size=19, color=ORDER_GREEN),
                                ft.Text(
                                    "Estimasi Waktu Siap",
                                    size=12.5,
                                    weight=ft.FontWeight.W_500,
                                    color=TEXT_DARK,
                                ),
                            ],
                        ),
                        ft.Row(
                            spacing=8,
                            tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                btn_minus,
                                ft.Container(width=54, content=lbl_waktu),
                                btn_plus,
                            ],
                        ),
                    ],
                ),
                ft.Container(height=1, bgcolor=DIVIDER_SOFT),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            expand=True,
                            spacing=10,
                            vertical_alignment=ft.CrossAxisAlignment.START,
                            controls=[
                                ft.Container(
                                    padding=ft.Padding.only(top=2),
                                    content=ft.Icon(
                                        ft.Icons.CHECK_CIRCLE_OUTLINE,
                                        size=19,
                                        color=ORDER_GREEN,
                                    ),
                                ),
                                ft.Column(
                                    expand=True,
                                    spacing=1,
                                    tight=True,
                                    controls=[
                                        ft.Text(
                                            "Ketersediaan",
                                            size=12.5,
                                            weight=ft.FontWeight.W_600,
                                            color=TEXT_DARK,
                                        ),
                                        lbl_tersedia_sub,
                                    ],
                                ),
                            ],
                        ),
                        ft.Row(
                            spacing=8,
                            tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[lbl_tersedia_status, switch_tersedia],
                        ),
                    ],
                ),
            ],
        ),
    )

    # === 7. Badge Menu (opsional) ===
    badge_refs = {}

    def _on_pilih_badge(e, badge_nama: str):
        form["badge"] = badge_nama
        for nama_b, (box, txt) in badge_refs.items():
            aktif = nama_b == badge_nama
            box.bgcolor = ORDER_GREEN if aktif else CARD_BG
            box.border = None if aktif else ft.Border.all(1, INPUT_BORDER)
            txt.color = CARD_BG if aktif else TEXT_DARK
            txt.weight = ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500
            box.update()
        if badge_nama == "Tanpa Badge":
            preview_badge.visible = False
        else:
            preview_badge.visible = True
            preview_badge.bgcolor = BADGE_BG
            preview_badge_text.value = badge_nama
        preview_badge.update()

    badge_chips = []
    for badge_nama in BADGE_OPTIONS:
        aktif = badge_nama == badge_awal
        txt = ft.Text(
            badge_nama,
            size=11.5,
            weight=ft.FontWeight.W_600 if aktif else ft.FontWeight.W_500,
            color=CARD_BG if aktif else TEXT_DARK,
        )
        box = ft.Container(
            bgcolor=ORDER_GREEN if aktif else CARD_BG,
            border=None if aktif else ft.Border.all(1, INPUT_BORDER),
            border_radius=20,
            padding=ft.Padding.symmetric(horizontal=14, vertical=8),
            on_click=lambda e, b=badge_nama: _on_pilih_badge(e, b),
            content=txt,
        )
        badge_refs[badge_nama] = (box, txt)
        badge_chips.append(box)

    section_badge = ft.Column(
        spacing=8,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Text(
                "Badge Menu (opsional)",
                font_family=FONT_HEADER,
                size=16,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Row(
                wrap=True,
                spacing=8,
                run_spacing=8,
                controls=badge_chips,
            ),
            ft.Text(
                "Badge tampil di pojok foto kartu.",
                size=10.5,
                color=TEXT_MUTED,
            ),
        ],
    )

    # === 8. Pratinjau Kartu ===
    if ada_foto:
        foto_preview_base = ft.Container(
            height=124,
            border_radius=13,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Image(
                src=str(foto_path),
                width=160,
                height=124,
                fit=ft.BoxFit.COVER,
            ),
        )
    else:
        foto_preview_base = ft.Container(
            height=124,
            bgcolor=PREVIEW_PLACEHOLDER_BG,
            border_radius=13,
            alignment=ft.Alignment.CENTER,
            content=ft.Icon(ft.Icons.IMAGE_OUTLINED, size=30, color="#B2AFA8"),
        )

    kartu_preview = ft.Container(
        width=176,
        bgcolor=CARD_BG,
        border_radius=18,
        border=ft.Border.all(1, "#ECE8E0"),
        shadow=soft_shadow(),
        padding=ft.Padding.all(10),
        content=ft.Column(
            spacing=8,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Stack(
                    height=124,
                    controls=[foto_preview_base, preview_badge],
                ),
                ft.Column(
                    spacing=2,
                    tight=True,
                    controls=[preview_nama, preview_desc],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        preview_harga,
                        ft.Container(
                            width=26,
                            height=26,
                            border_radius=13,
                            bgcolor=ORDER_GREEN,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.ADD, size=15, color=CARD_BG),
                        ),
                    ],
                ),
            ],
        ),
    )

    section_preview = ft.Column(
        spacing=10,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.START,
        controls=[
            ft.Text(
                "Pratinjau Kartu",
                font_family=FONT_HEADER,
                size=16,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            kartu_preview,
            ft.Text(
                "Begini tampilan menu di aplikasi pelanggan.",
                size=10.5,
                color=TEXT_MUTED,
            ),
        ],
    )

    # === Footer Sticky (menggantikan Bottom Nav saat form terbuka) ===
    footer_controls = [
        error_banner,
        btn_simpan,
        ft.Container(
            border_radius=12,
            padding=ft.Padding.symmetric(vertical=7),
            alignment=ft.Alignment.CENTER,
            on_click=callbacks["batal_form_menu"],
            content=ft.Text(
                "Batal",
                size=12.5,
                weight=ft.FontWeight.W_600,
                color="#4E5450",
            ),
        ),
    ]

    bottom_nav_area.padding = ft.Padding.all(0)
    bottom_nav_area.bgcolor = CARD_BG
    bottom_nav_area.content = ft.Container(
        bgcolor=CARD_BG,
        border=ft.Border.all(1, BORDER_LIGHT),
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=14,
            color=ft.Colors.with_opacity(0.08, "#000000"),
            offset=ft.Offset(0, -4),
        ),
        padding=ft.Padding.only(left=20, right=20, top=12, bottom=10),
        content=ft.Column(
            spacing=4,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=footer_controls,
        ),
    ) 

    _refresh_simpan_state()

    return [
        ft.Container(height=10),
        section_foto,
        section_nama,
        section_desc,
        section_kategori,
        section_harga,
        card_pengaturan,
        section_badge,
        section_preview,
        ft.Container(height=18),
    ]