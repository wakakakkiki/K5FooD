from gui.views.beranda_view import build_beranda_controls, buat_baris_grid, buat_search_bar
from gui.views.detail_view import build_detail_view
from gui.views.keranjang_view import build_cart_view
from gui.views.menu_view import build_menu_controls
from gui.views.pembayaran_view import (
    build_cod_view,
    build_ewallet_loading_view,
    build_ewallet_view,
    build_pembayaran_view,
    build_qris_view,
    build_transfer_view,
)
from gui.views.pengaturan_view import build_pengaturan_view
from gui.views.profile_view import build_profile_view
from gui.views.search_view import (
    build_search_cta,
    build_search_header,
    build_search_view,
)
from gui.views.sidebar_view import build_sidebar_view
from gui.views.status_view import (
    build_pembayaran_berhasil_view,
    build_pembayaran_gagal_view,
    jalankan_animasi_berhasil,
    jalankan_animasi_gagal,
)

from gui.views.ubah_profile_view import build_ubah_profile_view

from gui.views.alamat_view import build_alamat_form_view, build_alamat_view

from gui.views.auth_view import (
    auth_page,
    build_login_view,
    build_register_view,
)

__all__ = [
    "build_beranda_controls",
    "build_cart_view",
    "build_detail_view",
    "build_menu_controls",
    "build_ewallet_loading_view",
    "build_ewallet_view",
    "build_pembayaran_view",
    "build_qris_view",
    "build_transfer_view",
    "build_pembayaran_berhasil_view",
    "build_pembayaran_gagal_view",
    "build_pengaturan_view",
    "build_profile_view",
    "build_search_cta",
    "build_search_header",
    "build_search_view",
    "build_sidebar_view",
    "build_ubah_profile_view",
    "jalankan_animasi_berhasil",
    "jalankan_animasi_gagal",
    "buat_baris_grid",
    "buat_search_bar",
    "build_alamat_form_view",
    "build_alamat_view",
    "auth_page",
    "build_login_view",
    "build_register_view",
]