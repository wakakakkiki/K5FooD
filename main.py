import flet as ft
from gui.customer import customer_page
from gui.seller import seller_page


def show_home(page: ft.Page):
    page.clean()
    page.title = "K5FooD"
    page.window.width = 400
    page.window.height = 800
    page.bgcolor = "#FAF7F2"
    page.padding = ft.Padding.all(0)
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.add(
        ft.Container(
            padding=24,
            content=ft.Column(
                controls=[
                    ft.Container(height=160),
                    ft.Text(
                        "K5FooD",
                        font_family="Playfair Display SC",
                        size=36,
                        weight=ft.FontWeight.BOLD,
                        color="#143628",
                    ),
                    ft.Text(
                        "Pesan makanan favoritmu dengan mudah.",
                        size=14,
                        color="#757575",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Container(height=32),
                    ft.Button(
                        "Customer App",
                        width=280,
                        on_click=lambda e: customer_page(
                            page, on_back=lambda: show_home(page)
                        ),
                    ),
                    ft.Button(
                        "Seller Dashboard",
                        width=280,
                        on_click=lambda e: seller_page(
                            page, on_back=lambda: show_home(page)
                        ),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
            ),
        )
    )


def main(page: ft.Page):
    page.fonts = {
        "Playfair Display SC": "fonts/PlayfairDisplaySC-Bold.ttf",
        "Plus Jakarta Sans": "fonts/PlusJakartaSans-Regular.ttf",
    }
    page.theme = ft.Theme(font_family="Plus Jakarta Sans")
    show_home(page)


ft.run(main, assets_dir="assets")