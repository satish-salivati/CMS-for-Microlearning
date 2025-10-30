import reflex as rx
from app.states.library_state import LibraryState, Module


def module_card(module: Module) -> rx.Component:
    status_colors = {
        "published": "bg-green-100 text-green-800 border-green-200",
        "draft": "bg-yellow-100 text-yellow-800 border-yellow-200",
        "archived": "bg-gray-100 text-gray-800 border-gray-200",
    }
    return rx.el.div(
        rx.el.a(
            rx.image(
                src=module["thumbnail_url"],
                class_name="w-full h-40 object-cover rounded-t-lg",
            ),
            href="#",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    module["status"].capitalize(),
                    class_name=rx.match(
                        module["status"],
                        (
                            "published",
                            "px-2 py-1 text-xs font-medium rounded-full "
                            + status_colors["published"],
                        ),
                        (
                            "draft",
                            "px-2 py-1 text-xs font-medium rounded-full "
                            + status_colors["draft"],
                        ),
                        (
                            "archived",
                            "px-2 py-1 text-xs font-medium rounded-full "
                            + status_colors["archived"],
                        ),
                        "",
                    ),
                ),
                rx.el.button(
                    rx.icon("send_horizontal", class_name="h-4 w-4"),
                    class_name="p-1 rounded-md hover:bg-gray-200",
                ),
                class_name="flex justify-between items-center mb-2",
            ),
            rx.el.h3(
                module["title"],
                class_name="text-lg font-semibold text-gray-900 truncate",
            ),
            rx.el.p(
                module["description"],
                class_name="text-sm text-gray-600 h-10 overflow-hidden mb-3",
            ),
            rx.el.div(
                rx.foreach(
                    module["tags"],
                    lambda tag: rx.el.span(
                        tag,
                        class_name="text-xs bg-gray-100 text-gray-700 px-2 py-1 rounded-full",
                    ),
                ),
                class_name="flex flex-wrap gap-2 mb-4 h-6 overflow-hidden",
            ),
            rx.el.div(
                rx.el.div(
                    rx.image(
                        src=f"https://api.dicebear.com/9.x/notionists/svg?seed={module['author']}",
                        class_name="h-8 w-8 rounded-full",
                    ),
                    rx.el.div(
                        rx.el.p(
                            module["author"],
                            class_name="text-sm font-medium text-gray-800",
                        ),
                        rx.el.p(
                            module["last_updated"], class_name="text-xs text-gray-500"
                        ),
                    ),
                    class_name="flex items-center gap-2",
                ),
                rx.el.div(
                    rx.el.p(
                        f"{module['completion_rate']}%",
                        class_name="text-sm font-semibold",
                    ),
                    class_name="w-10 h-10 flex items-center justify-center rounded-full border-2 border-teal-500",
                ),
                class_name="flex justify-between items-center pt-3 border-t",
            ),
            class_name="p-4",
        ),
        class_name="bg-white rounded-lg border border-gray-200 shadow-sm hover:shadow-lg transition-shadow duration-300 flex flex-col",
    )


def filter_button(text: str, filter_value: str) -> rx.Component:
    return rx.el.button(
        text,
        on_click=lambda: LibraryState.set_active_filter(filter_value),
        class_name=rx.cond(
            LibraryState.active_filter == filter_value,
            "px-4 py-2 text-sm font-semibold rounded-md bg-teal-100 text-teal-700 border border-teal-200",
            "px-4 py-2 text-sm font-medium rounded-md hover:bg-gray-100 text-gray-600 border border-gray-200",
        ),
    )


def library_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1("Content Library", class_name="text-3xl font-bold text-gray-800"),
            rx.el.p(
                "Manage all your learning modules and content assets.",
                class_name="text-gray-600 mt-1",
            ),
            class_name="mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search",
                        class_name="absolute left-3 top-1/2 -translate-y-1/2 h-5 w-5 text-gray-400",
                    ),
                    rx.el.input(
                        placeholder="Search by title, description, or tag...",
                        on_change=LibraryState.set_search_query.debounce(300),
                        class_name="w-full bg-white border border-gray-300 rounded-lg pl-10 pr-4 py-2 text-sm focus:ring-2 focus:ring-teal-500",
                    ),
                    class_name="relative flex-1 max-w-lg",
                )
            ),
            rx.el.div(
                filter_button("All", "all"),
                filter_button("Published", "published"),
                filter_button("Draft", "draft"),
                filter_button("Archived", "archived"),
                class_name="flex items-center gap-2",
            ),
            class_name="flex flex-col md:flex-row justify-between items-center gap-4 mb-6 p-4 bg-gray-50 rounded-lg border",
        ),
        rx.el.div(
            rx.foreach(LibraryState.filtered_modules, module_card),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6",
        ),
        rx.cond(
            LibraryState.filtered_modules.length() == 0,
            rx.el.div(
                rx.icon("search-x", class_name="h-16 w-16 text-gray-400 mb-4"),
                rx.el.h3(
                    "No Modules Found", class_name="text-xl font-semibold text-gray-700"
                ),
                rx.el.p(
                    "Try adjusting your search or filters.",
                    class_name="text-gray-500 mt-1",
                ),
                class_name="flex flex-col items-center justify-center text-center p-16 bg-gray-50 rounded-lg border-2 border-dashed",
            ),
        ),
        class_name="w-full",
    )