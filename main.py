import flet as ft 
from db import main_db

def main_page(page: ft.Page):
    page.title = 'ToDo List'
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=15)

    filter_type = 'all'

    def load_tasks():
        task_list.controls.clear()
        for task_id, task, completed in main_db.get_tasks(filter_type):
            task_list.controls.append(view_task(task_id=task_id, task_text=task, completed=completed))

    def view_task(task_id, task_text, completed=None):
        task_field = ft.TextField(value=task_text, expand=True, read_only=True)

        checkbox = ft.Checkbox(value=bool(completed), on_change=lambda e: toggle_task(task_id=task_id, is_completed=e.control.value))

        def save_edit(_):
            main_db.update_task(task_id=task_id, new_task=task_field.value)
            task_field.read_only = True

        save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=save_edit)
        def  delete_task(_):
            main_db.delete_task(task_id)
            load_tasks()
            page.update()
        delete_button = ft.IconButton(icon=ft.Icons.DELETE, icon_color=ft.Colors.RED, on_click=delete_task)


        def enable_edit(_):
            if task_field.read_only == True:
                task_field.read_only = False
            else:
                task_field.read_only = True

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit)

        return ft.Row([checkbox, task_field, edit_button, save_button, delete_button])

    def toggle_task(task_id, is_completed):
        main_db.update_task(task_id=task_id, completed=int(is_completed))

    def add_task(_):
        if task_input.value:
            task_text = task_input.value.strip()
            task_id = main_db.add_task_db(task=task_text)
            # print(task_id)
            task_list.controls.append(view_task(task_id=task_id, task_text=task_text))
            task_input.value = ''

    task_input = ft.TextField(label='Введите задачу', on_submit=add_task, expand=True)
    add_task_button = ft.IconButton(icon=ft.Icons.SEND, on_click=add_task)

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_tasks()
    def autoclean_task(_):
        main_db.autoclean_task()
        load_tasks()
        page.update()

    filter_buttons = ft.Row([
        ft.ElevatedButton('Все задачи', on_click=lambda e: set_filter('all')),
        ft.ElevatedButton('В работе', on_click=lambda e: set_filter('uncompleted')),
        ft.ElevatedButton('Готово ✅', on_click=lambda e: set_filter('completed'))
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)
    clean_button = ft.ElevatedButton("Очистить выполненные", icon=ft.Icons.CLEANING_SERVICES, on_click=autoclean_task)




    row_main = ft.Row([task_input, add_task_button])

    page.add(row_main, filter_buttons, clean_button, task_list)
    load_tasks()    

if __name__ == "__main__":
    main_db.init_db()
    ft.run(main_page)
