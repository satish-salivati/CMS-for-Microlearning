import reflex as rx
from app.states.base import State


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.button(
                rx.icon("menu", class_name="h-6 w-6"),
                on_click=State.toggle_sidebar,
                class_name="p-2 rounded-full hover:bg-gray-100 md:hidden",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("search", class_name="h-5 w-5 text-gray-500"),
                    class_name="absolute left-3 top-1/2 -translate-y-1/2",
                ),
                rx.el.input(
                    placeholder="Search modules...",
                    class_name="w-full bg-gray-100 border-none rounded-lg pl-10 pr-4 py-2 text-sm focus:ring-2 focus:ring-teal-500",
                ),
                class_name="relative flex-1 max-w-md",
            ),
            class_name="flex items-center gap-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("bell", class_name="h-6 w-6"),
                class_name="p-2 rounded-full hover:bg-gray-100 relative",
            ),
            rx.el.button(
                rx.image(
                    src=f"https://api.dicebear.com/9.x/notionists/svg?seed=admin@example.com",
                    class_name="h-9 w-9 rounded-full",
                ),
                class_name="p-1 rounded-full hover:bg-gray-100",
            ),
            class_name="flex items-center gap-4",
        ),
        class_name="sticky top-0 z-10 flex h-16 items-center justify-between gap-4 border-b bg-white px-4 md:px-6 shadow-sm",
    )