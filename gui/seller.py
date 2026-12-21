import flet as ft


def seller_page(page: ft.Page):
    page.clean()

    page.add(
        ft.Text(
            "K5FooD",
            size=30,
            weight=ft.FontWeight.BOLD,
            color="#1B4332"
        ),
        ft.Text("Seller Dashboard"),
        ft.Text("Kelola menu dan antrean pesanan.")
    )