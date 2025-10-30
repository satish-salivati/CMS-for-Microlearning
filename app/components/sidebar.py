import reflex as rx
from app.states.base import State, NavItem


def nav_item(item: NavItem) -> rx.Component:
    return rx.el.button(
        rx.icon(item["icon"], class_name="h-5 w-5"),
        rx.el.span(
            item["name"],
            class_name=rx.cond(
                State.sidebar_collapsed,
                "w-0 opacity-0",
                "w-auto opacity-100 transition-all duration-300 ease-in-out",
            ),
        ),
        class_name=rx.cond(
            State.current_page == item["page"],
            "flex items-center gap-3 rounded-lg px-3 py-2 text-white bg-teal-600 transition-all w-full text-left",
            "flex items-center gap-3 rounded-lg px-3 py-2 text-gray-600 hover:bg-gray-100 hover:text-gray-900 transition-all w-full text-left",
        ),
        on_click=lambda: State.set_current_page(item["page"]),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.a(
                rx.icon("book-open-check", class_name="h-8 w-8 text-teal-600"),
                rx.el.span(
                    "Microlearn",
                    class_name=rx.cond(
                        State.sidebar_collapsed,
                        "w-0 opacity-0",
                        "text-xl font-bold w-auto opacity-100 transition-all duration-300 ease-in-out",
                    ),
                ),
                href="/",
                class_name="flex items-center gap-2 font-semibold",
            ),
            class_name="flex items-center justify-center h-16 border-b px-4",
        ),
        rx.el.nav(
            rx.foreach(State.nav_items, nav_item),
            class_name="flex-1 flex flex-col gap-1 p-4",
        ),
        rx.el.div(nav_item(State.settings_nav_item), class_name="mt-auto p-4 border-t"),
        class_name=rx.cond(
            State.sidebar_collapsed,
            "hidden md:flex flex-col fixed inset-y-0 left-0 z-10 w-20 bg-white border-r transition-all duration-300 ease-in-out shadow-sm",
            "hidden md:flex flex-col fixed inset-y-0 left-0 z-10 w-64 bg-white border-r transition-all duration-300 ease-in-out shadow-sm",
        ),
    )