import flet as ft
from db import main_db


def main_page(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    buy_list = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=15)
    filter_type = "all"

    def load_buy():
        buy_list.controls.clear()
        items = main_db.get_buy(filter_type)
        for buy_id, buy, completed in items:
            buy_list.controls.append(view_buy(buy_id, buy, completed))
        page.update()

    def add_buy(e):
        if buy_input.value.strip():
            main_db.add_buy_db(buy_input.value.strip())
            buy_input.value = ""
            load_buy()

    def toggle_buy(buy_id, is_completed):
        main_db.update_buy(buy_id, completed=int(is_completed))
        load_buy()

    def delete_buy(buy_id):
        main_db.delete_buy(buy_id)
        load_buy()

    def view_buy(buy_id, buy_text, completed):
        buy_field = ft.TextField(value=buy_text, expand=True, read_only=True)

        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_buy(buy_id, e.control.value)
        )

        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE_FOREVER,
            icon_color=ft.Colors.BLACK,
            on_click=lambda e: delete_buy(buy_id)
        )

        return ft.Row([checkbox, buy_field, delete_button])

    def set_filter(value):
        nonlocal filter_type
        filter_type = value
        load_buy()
        page.update()

    buy_input = ft.TextField(label="Введите новый товар", expand=True, on_submit=add_buy)
    add_button = ft.IconButton(icon=ft.Icons.ADD, on_click=add_buy)

    filter_buttons = ft.Row([
        ft.TextButton("Все", on_click=lambda e: set_filter("all")),
        ft.TextButton("Купленные", on_click=lambda e: set_filter("completed")),
        ft.TextButton("Не купленные", on_click=lambda e: set_filter("uncompleted")),
    ])

    page.add(
        ft.Row([buy_input, add_button]),
        filter_buttons,
        buy_list
    )

    load_buy()
    page.update()


if __name__ == "__main__":
    main_db.init_db()
    ft.app(main_page)