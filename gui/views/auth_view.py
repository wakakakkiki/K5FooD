import re
import flet as ft

from gui.theme import (
    BG_COLOR,
    CARD_BG,
    FONT_BODY,
    FONT_HEADER,
    ORDER_GREEN,
    PRIMARY_GREEN,
    TEXT_DARK,
    TEXT_MUTED,
    soft_shadow,
)

GOLD_LIGHT = "#E6C76E"
GOLD_DOT = "#E9DD79"
GOLD_DARK = "#8B6718"
RING_OUTER = "#24E6C76E"
RING_INNER = "#34E6C76E"
LINE_SOFT = "#E4E1DA"
BAR_OFF = "#DCDAD3"
DANGER_RED = "#C62828"


def _safe_update(*ctrls):
    for c in ctrls:
        try:
            c.update()
        except Exception:
            pass


def hitung_kekuatan_sandi(pw: str) -> tuple[int, str, str, str]:
    """Mengembalikan (level 0..3, label_kiri, label_kanan, warna_aktif)."""
    if not pw:
        return (0, "Kekuatan: -", "", BAR_OFF)

    skor_kelas = 0
    if re.search(r"[a-z]", pw):
        skor_kelas += 1
    if re.search(r"[A-Z]", pw):
        skor_kelas += 1
    if re.search(r"\d", pw):
        skor_kelas += 1
    if re.search(r"[^A-Za-z0-9]", pw):
        skor_kelas += 1

    if len(pw) < 8 or skor_kelas <= 1:
        return (1, "Kekuatan: Lemah", "Kurang", DANGER_RED)
    if skor_kelas == 2:
        return (2, "Kekuatan: Sedang", "Bagus", GOLD_DARK)
    return (3, "Kekuatan: Kuat", "Mantap", ORDER_GREEN)


def _bangun_strength_meter(pw: str) -> ft.Column:
    level, label_kiri, label_kanan, warna = hitung_kekuatan_sandi(pw)
    bars = [
        ft.Container(
            expand=True,
            height=4,
            border_radius=2,
            bgcolor=warna if i < level else BAR_OFF,
        )
        for i in range(3)
    ]
    return ft.Column(
        spacing=6,
        tight=True,
        controls=[
            ft.Row(spacing=6, controls=bars),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(label_kiri, size=11.5, color=TEXT_DARK),
                    ft.Text(
                        label_kanan,
                        size=11.5,
                        weight=ft.FontWeight.BOLD,
                        color=warna if level > 0 else TEXT_MUTED,
                    ),
                ],
            ),
        ],
    )


def _input_group(
    label: str,
    leading_icon,
    field: ft.TextField,
    trailing=None,
) -> ft.Column:
    row_controls = [
        ft.Container(
            padding=ft.Padding.only(left=16, right=8),
            content=ft.Icon(leading_icon, size=19, color="#4B514D"),
        ),
        ft.Container(expand=True, content=field),
    ]
    if trailing is not None:
        row_controls.append(trailing)

    return ft.Column(
        spacing=7,
        tight=True,
        controls=[
            ft.Text(
                label,
                size=12.5,
                weight=ft.FontWeight.BOLD,
                color=ORDER_GREEN,
            ),
            ft.Container(
                height=52,
                bgcolor=CARD_BG,
                border_radius=16,
                shadow=soft_shadow(),
                alignment=ft.Alignment.CENTER,
                content=ft.Row(
                    spacing=0,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=row_controls,
                ),
            ),
        ],
    )


def _eye_toggle_btn(icon_ctrl: ft.Icon, on_click) -> ft.Container:
    return ft.Container(
        padding=ft.Padding.only(left=8, right=14, top=10, bottom=10),
        on_click=on_click,
        content=icon_ctrl,
    )


def _primary_cta(label: str, on_click) -> ft.Container:
    return ft.Container(
        height=50,
        border_radius=25,
        bgcolor=ORDER_GREEN,
        shadow=soft_shadow(),
        alignment=ft.Alignment.CENTER,
        on_click=on_click,
        content=ft.Row(
            tight=True,
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    label,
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
    )


def _login_hero_header(callbacks: dict) -> ft.Container:
    stack_controls = [
        # Lingkaran konsentris luar
        ft.Container(
            left=0,
            right=0,
            top=0,
            bottom=0,
            alignment=ft.Alignment.CENTER,
            content=ft.Container(
                width=230,
                height=188,
                border_radius=165,
                border=ft.Border.all(1, RING_OUTER),
            ),
        ),
        # Lingkaran konsentris dalam
        ft.Container(
            left=0,
            right=0,
            top=0,
            bottom=0,
            alignment=ft.Alignment.CENTER,
            content=ft.Container(
                width=198,
                height=198,
                border_radius=99,
                border=ft.Border.all(1, RING_INNER),
            ),
        ),
        # Konten logo & tagline
        ft.Container(
            left=20,
            right=20,
            top=0,
            bottom=0,
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                spacing=8,
                tight=True,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=44,
                        height=44,
                        border_radius=22,
                        bgcolor="#183A27",
                        alignment=ft.Alignment.CENTER,
                        content=ft.Icon(
                            ft.Icons.LOCAL_FLORIST,
                            size=22,
                            color=GOLD_LIGHT,
                        ),
                    ),
                    ft.Text(
                        "K5FooD",
                        font_family=FONT_HEADER,
                        size=34,
                        weight=ft.FontWeight.BOLD,
                        color=GOLD_LIGHT,
                    ),
                    ft.Row(
                        tight=True,
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(width=86, height=1, bgcolor="#4CE6C76E"),
                            ft.Container(
                                width=6,
                                height=6,
                                border_radius=3,
                                bgcolor=GOLD_LIGHT,
                            ),
                            ft.Container(width=86, height=1, bgcolor="#4CE6C76E"),
                        ],
                    ),
                    ft.Container(height=2),
                    ft.Text(
                        "Pesan makanan favoritmu dengan mudah",
                        size=12.5,
                        color="#E2E8E4",
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
            ),
        ),
    ]

    if callbacks.get("kembali_dari_auth"):
        stack_controls.append(
            ft.Container(
                left=14,
                top=14,
                width=36,
                height=36,
                border_radius=18,
                bgcolor="#28FFFFFF",
                alignment=ft.Alignment.CENTER,
                on_click=callbacks["kembali_dari_auth"],
                content=ft.Icon(ft.Icons.ARROW_BACK, size=18, color=CARD_BG),
            )
        )

    return ft.Container(
        height=228,
        bgcolor=ORDER_GREEN,
        border_radius=ft.BorderRadius.only(bottom_left=36, bottom_right=36),
        shadow=soft_shadow(),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Stack(expand=True, controls=stack_controls),
    )


def _social_button(leading_ctrl: ft.Control, label: str, on_click) -> ft.Container:
    return ft.Container(
        expand=True,
        height=46,
        border_radius=23,
        bgcolor=CARD_BG,
        shadow=soft_shadow(),
        alignment=ft.Alignment.CENTER,
        on_click=on_click,
        content=ft.Row(
            tight=True,
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                leading_ctrl,
                ft.Text(
                    label,
                    size=13.5,
                    weight=ft.FontWeight.W_600,
                    color=ORDER_GREEN,
                ),
            ],
        ),
    )


def build_login_view(
    state: dict,
    info_area: ft.Container,
    login_id_field: ft.TextField,
    login_pw_field: ft.TextField,
    login_eye_icon: ft.Icon,
    callbacks: dict,
) -> list:
    hero = _login_hero_header(callbacks)

    form = ft.Container(
        padding=ft.Padding.only(left=22, right=22, top=18, bottom=18),
        content=ft.Column(
            spacing=10,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Column(
                    spacing=5,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Selamat Datang Kembali",
                            font_family=FONT_HEADER,
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            "Masuk untuk lanjut pesan makanan favoritmu.",
                            size=13.5,
                            color=TEXT_MUTED,
                        ),
                    ],
                ),
                info_area,
                ft.Container(height=2),
                _input_group(
                    "Email atau No. HP",
                    ft.Icons.MAIL_OUTLINE,
                    login_id_field,
                ),
                _input_group(
                    "Kata Sandi",
                    ft.Icons.LOCK_OUTLINE,
                    login_pw_field,
                    trailing=_eye_toggle_btn(
                        login_eye_icon, callbacks["toggle_login_pw"]
                    ),
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.END,
                    controls=[
                        ft.Container(
                            padding=ft.Padding.symmetric(vertical=2),
                            on_click=callbacks["lupa_sandi"],
                            content=ft.Text(
                                "Lupa Kata Sandi?",
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color=ORDER_GREEN,
                            ),
                        )
                    ],
                ),
                ft.Container(height=2),
                _primary_cta("Masuk", callbacks["submit_login"]),
                ft.Container(height=4),
                ft.Row(
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(expand=True, height=1, bgcolor=LINE_SOFT),
                        ft.Text(
                            "atau masuk dengan",
                            size=12,
                            color=TEXT_MUTED,
                        ),
                        ft.Container(expand=True, height=1, bgcolor=LINE_SOFT),
                    ],
                ),
                ft.Container(height=2),
                ft.Row(
                    spacing=12,
                    controls=[
                        _social_button(
                            ft.Text(
                                "G",
                                size=15,
                                weight=ft.FontWeight.BOLD,
                                color=ORDER_GREEN,
                            ),
                            "Google",
                            lambda e: callbacks["login_sosial"]("Google"),
                        ),
                        _social_button(
                            ft.Icon(ft.Icons.APPLE, size=18, color=ORDER_GREEN),
                            "Apple",
                            lambda e: callbacks["login_sosial"]("Apple"),
                        ),
                    ],
                ),
                ft.Container(height=8),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=4,
                    controls=[
                        ft.Text(
                            "Belum punya akun?",
                            size=13,
                            color=TEXT_MUTED,
                        ),
                        ft.Container(
                            on_click=callbacks["buka_register"],
                            content=ft.Text(
                                "Daftar",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color=GOLD_DARK,
                            ),
                        ),
                    ],
                ),
                ft.Container(
                    alignment=ft.Alignment.CENTER,
                    padding=ft.Padding.symmetric(vertical=2),
                    on_click=callbacks["lanjut_tamu"],
                    content=ft.Text(
                        "Lanjut sebagai tamu",
                        size=12.5,
                        color="#585E5A",
                        style=ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE),
                    ),
                ),
            ],
        ),
    )

    return [hero, form]


def build_register_view(
    state: dict,
    info_area: ft.Container,
    reg_nama_field: ft.TextField,
    reg_email_field: ft.TextField,
    reg_hp_field: ft.TextField,
    reg_pw_field: ft.TextField,
    reg_confirm_field: ft.TextField,
    reg_eye_icon: ft.Icon,
    reg_confirm_eye_icon: ft.Icon,
    strength_area: ft.Container,
    callbacks: dict,
) -> list:
    setuju = state.get("agree_terms", True)

    checkbox = ft.Container(
        width=20,
        height=20,
        border_radius=5,
        bgcolor=ORDER_GREEN if setuju else CARD_BG,
        border=None if setuju else ft.Border.all(1.5, "#B8B4AC"),
        alignment=ft.Alignment.CENTER,
        on_click=callbacks["toggle_agree_terms"],
        content=(
            ft.Icon(ft.Icons.CHECK, size=14, color=CARD_BG) if setuju else None
        ),
    )

    terms_row = ft.Row(
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.START,
        controls=[
            ft.Container(padding=ft.Padding.only(top=2), content=checkbox),
            ft.Row(
                expand=True,
                wrap=True,
                spacing=3,
                run_spacing=2,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        "Saya setuju dengan",
                        size=12,
                        color="#525753",
                    ),
                    ft.Container(
                        on_click=lambda e: callbacks["info_legal"]("Syarat & Ketentuan"),
                        content=ft.Text(
                            "Syarat & Ketentuan",
                            size=12,
                            weight=ft.FontWeight.W_600,
                            color=ORDER_GREEN,
                            style=ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE),
                        ),
                    ),
                    ft.Text("dan", size=12, color="#525753"),
                    ft.Container(
                        on_click=lambda e: callbacks["info_legal"]("Kebijakan Privasi"),
                        content=ft.Text(
                            "Kebijakan Privasi",
                            size=12,
                            weight=ft.FontWeight.W_600,
                            color=ORDER_GREEN,
                            style=ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE),
                        ),
                    ),
                ],
            ),
        ],
    )

    body = ft.Container(
        padding=ft.Padding.only(left=22, right=22, top=28, bottom=28),
        content=ft.Column(
            spacing=13,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Column(
                    spacing=5,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Buat Akun Baru",
                            font_family=FONT_HEADER,
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ORDER_GREEN,
                        ),
                        ft.Text(
                            "Daftar dulu, biar pesananmu tersimpan rapi.",
                            size=13.5,
                            color=TEXT_MUTED,
                        ),
                    ],
                ),
                info_area,
                _input_group(
                    "Nama Lengkap",
                    ft.Icons.PERSON_OUTLINE,
                    reg_nama_field,
                ),
                _input_group(
                    "Email",
                    ft.Icons.MAIL_OUTLINE,
                    reg_email_field,
                ),
                _input_group(
                    "No. HP",
                    ft.Icons.PHONE_ANDROID_OUTLINED,
                    reg_hp_field,
                ),
                _input_group(
                    "Kata Sandi",
                    ft.Icons.LOCK_OUTLINE,
                    reg_pw_field,
                    trailing=_eye_toggle_btn(
                        reg_eye_icon, callbacks["toggle_reg_pw"]
                    ),
                ),
                strength_area,
                _input_group(
                    "Konfirmasi Kata Sandi",
                    ft.Icons.LOCK_OUTLINE,
                    reg_confirm_field,
                    trailing=_eye_toggle_btn(
                        reg_confirm_eye_icon, callbacks["toggle_reg_confirm_pw"]
                    ),
                ),
                ft.Container(height=2),
                terms_row,
                ft.Container(height=4),
                _primary_cta("Daftar", callbacks["submit_register"]),
                ft.Container(height=4),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=4,
                    controls=[
                        ft.Text(
                            "Sudah punya akun?",
                            size=13,
                            color=TEXT_MUTED,
                        ),
                        ft.Container(
                            on_click=callbacks["buka_login"],
                            content=ft.Text(
                                "Masuk",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color=GOLD_DARK,
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    return [body]


def auth_page(
    page: ft.Page,
    on_success=None,
    on_guest=None,
    on_back=None,
    initial_mode: str = "login",
):
    page.clean()
    page.title = "K5FooD - Masuk" if initial_mode == "login" else "K5FooD - Daftar"
    page.window.width = 400
    page.window.height = 800
    page.bgcolor = BG_COLOR
    page.padding = ft.Padding.all(0)
    page.spacing = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

    state = {
        "mode": initial_mode,
        "show_login_pw": False,
        "show_reg_pw": False,
        "show_reg_confirm": False,
        "agree_terms": True,
        # Penyimpanan akun in-memory untuk demo
        "accounts": [
            {
                "nama": "PABLO ES GEBER",
                "email": "nama@email.com",
                "hp": "08123456789",
                "password": "password123",
            }
        ],
    }

    info_area = ft.Container(visible=False)

    def tampilkan_info(pesan: str, error: bool = False):
        info_area.visible = bool(pesan)
        info_area.content = (
            ft.Container(
                bgcolor="#FCEEEE" if error else "#EAF2EE",
                border_radius=12,
                padding=ft.Padding.symmetric(horizontal=12, vertical=9),
                content=ft.Text(
                    pesan,
                    size=12,
                    color=DANGER_RED if error else PRIMARY_GREEN,
                ),
            )
            if pesan
            else None
        )

    def _base_field(hint: str, keyboard_type=None, password: bool = False, on_change=None, on_submit=None):
        return ft.TextField(
            hint_text=hint,
            border=ft.InputBorder.NONE,
            dense=True,
            password=password,
            keyboard_type=keyboard_type,
            text_size=13.5,
            content_padding=ft.Padding.symmetric(horizontal=2, vertical=8),
            hint_style=ft.TextStyle(color="#9E9B93", size=13.5, font_family=FONT_BODY),
            text_style=ft.TextStyle(color=TEXT_DARK, size=13.5, font_family=FONT_BODY),
            on_change=on_change,
            on_submit=on_submit,
        )

    login_id_field = _base_field("nama@email.com", keyboard_type=ft.KeyboardType.EMAIL)
    login_pw_field = _base_field("Masukkan kata sandi", password=True)
    reg_nama_field = _base_field("Nama kamu")
    reg_email_field = _base_field("nama@email.com", keyboard_type=ft.KeyboardType.EMAIL)
    reg_hp_field = _base_field("08xxxxxxxxxx", keyboard_type=ft.KeyboardType.PHONE)

    strength_area = ft.Container(content=_bangun_strength_meter(""))

    def _on_reg_pw_change(e):
        strength_area.content = _bangun_strength_meter(e.control.value or "")
        _safe_update(strength_area)

    reg_pw_field = _base_field(
        "Minimal 8 karakter",
        password=True,
        on_change=_on_reg_pw_change,
    )
    reg_confirm_field = _base_field("Ulangi kata sandi", password=True)

    login_eye_icon = ft.Icon(ft.Icons.VISIBILITY_OUTLINED, size=19, color="#4B514D")
    reg_eye_icon = ft.Icon(ft.Icons.VISIBILITY_OUTLINED, size=19, color="#4B514D")
    reg_confirm_eye_icon = ft.Icon(ft.Icons.VISIBILITY_OUTLINED, size=19, color="#4B514D")

    scroll_col = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )

    def _toggle_eye(key: str, field: ft.TextField, icon_ctrl: ft.Icon):
        tampil = not state[key]
        state[key] = tampil
        field.password = not tampil
        icon_ctrl.name = (
            ft.Icons.VISIBILITY_OFF_OUTLINED
            if tampil
            else ft.Icons.VISIBILITY_OUTLINED
        )
        _safe_update(field, icon_ctrl)

    def _buka_register(e=None):
        state["mode"] = "register"
        tampilkan_info("")
        page.title = "K5FooD - Daftar"
        render()

    def _buka_login(e=None):
        state["mode"] = "login"
        tampilkan_info("")
        page.title = "K5FooD - Masuk"
        render()

    def _lupa_sandi(e=None):
        tampilkan_info(
            "Mode demo: gunakan akun nama@email.com (atau 08123456789) "
            "dengan kata sandi password123."
        )
        page.update()

    def _info_legal(judul: str):
        if judul == "Syarat & Ketentuan":
            tampilkan_info("Demo K5FooD: pesanan diproses sesuai urutan antrean dapur.")
        else:
            tampilkan_info("Demo K5FooD: data akun hanya disimpan sementara di memori.")
        page.update()

    def _toggle_agree_terms(e=None):
        state["agree_terms"] = not state["agree_terms"]
        render()

    def _selesai_masuk(user_data: dict):
        if on_success:
            on_success(user_data)
            return
        tampilkan_info(f"Berhasil masuk sebagai {user_data['nama']}.")
        page.update()

    def _submit_login(e=None):
        identitas = (login_id_field.value or "").strip()
        pw = login_pw_field.value or ""

        if not identitas or not pw:
            tampilkan_info("Email/No. HP dan kata sandi wajib diisi.", error=True)
            page.update()
            return

        cocok = next(
            (
                acc
                for acc in state["accounts"]
                if (
                    acc["email"].lower() == identitas.lower()
                    or acc["hp"] == identitas
                )
                and acc["password"] == pw
            ),
            None,
        )
        if not cocok:
            tampilkan_info(
                "Akun atau kata sandi tidak cocok. (Demo: nama@email.com / password123)",
                error=True,
            )
            page.update()
            return

        _selesai_masuk(
            {
                "nama": cocok["nama"],
                "email": cocok["email"],
                "hp": cocok["hp"],
            }
        )

    def _login_sosial(provider: str):
        _selesai_masuk(
            {
                "nama": f"PENGGUNA {provider.upper()}",
                "email": f"demo@{provider.lower()}.com",
                "hp": "08123456789",
            }
        )

    def _lanjut_tamu(e=None):
        if on_guest:
            on_guest()
            return
        if on_success:
            on_success(None)
            return
        tampilkan_info("Masuk sebagai tamu (mode demo).")
        page.update()

    def _submit_register(e=None):
        nama = (reg_nama_field.value or "").strip()
        email = (reg_email_field.value or "").strip()
        hp = (reg_hp_field.value or "").strip()
        pw = reg_pw_field.value or ""
        confirm = reg_confirm_field.value or ""

        if not nama or not email or not hp or not pw or not confirm:
            tampilkan_info("Semua kolom pendaftaran wajib diisi.", error=True)
            page.update()
            return
        if "@" not in email or "." not in email:
            tampilkan_info("Format email belum valid.", error=True)
            page.update()
            return
        if not hp.isdigit() or len(hp) < 9:
            tampilkan_info("Nomor HP minimal 9 digit angka.", error=True)
            page.update()
            return
        if len(pw) < 8:
            tampilkan_info("Kata sandi minimal 8 karakter.", error=True)
            page.update()
            return
        if pw != confirm:
            tampilkan_info("Konfirmasi kata sandi tidak sama.", error=True)
            page.update()
            return
        if not state["agree_terms"]:
            tampilkan_info("Centang persetujuan Syarat & Ketentuan terlebih dahulu.", error=True)
            page.update()
            return

        if any(a["email"].lower() == email.lower() for a in state["accounts"]):
            tampilkan_info("Email sudah terdaftar. Silakan masuk.", error=True)
            page.update()
            return

        akun_baru = {
            "nama": nama.upper(),
            "email": email,
            "hp": hp,
            "password": pw,
        }
        state["accounts"].append(akun_baru)
        _selesai_masuk(
            {
                "nama": akun_baru["nama"],
                "email": akun_baru["email"],
                "hp": akun_baru["hp"],
            }
        )

    login_pw_field.on_submit = _submit_login
    reg_confirm_field.on_submit = _submit_register

    callbacks = {
        "toggle_login_pw": lambda e: _toggle_eye("show_login_pw", login_pw_field, login_eye_icon),
        "toggle_reg_pw": lambda e: _toggle_eye("show_reg_pw", reg_pw_field, reg_eye_icon),
        "toggle_reg_confirm_pw": lambda e: _toggle_eye(
            "show_reg_confirm", reg_confirm_field, reg_confirm_eye_icon
        ),
        "lupa_sandi": _lupa_sandi,
        "info_legal": _info_legal,
        "toggle_agree_terms": _toggle_agree_terms,
        "submit_login": _submit_login,
        "login_sosial": _login_sosial,
        "lanjut_tamu": _lanjut_tamu,
        "buka_register": _buka_register,
        "buka_login": _buka_login,
        "submit_register": _submit_register,
        "kembali_dari_auth": on_back,
    }

    def render():
        if state["mode"] == "login":
            scroll_col.controls = build_login_view(
                state,
                info_area,
                login_id_field,
                login_pw_field,
                login_eye_icon,
                callbacks,
            )
        else:
            strength_area.content = _bangun_strength_meter(reg_pw_field.value or "")
            scroll_col.controls = build_register_view(
                state,
                info_area,
                reg_nama_field,
                reg_email_field,
                reg_hp_field,
                reg_pw_field,
                reg_confirm_field,
                reg_eye_icon,
                reg_confirm_eye_icon,
                strength_area,
                callbacks,
            )
        page.update()

    page.add(scroll_col)
    render()
    