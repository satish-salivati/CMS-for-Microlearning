import reflex as rx
from app.states.base import State
from app.components.sidebar import sidebar
from app.components.navbar import navbar
from app.pages.dashboard import dashboard_page
from app.pages.modules import modules_page
from app.pages.library import library_page
from app.pages.analytics import analytics_page
from app.pages.settings import settings_page
from app.pages.publish import publish_page
from app.pages.create_module import create_module_page


def index() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.div(
            navbar(),
            rx.el.main(
                rx.match(
                    State.current_page,
                    ("Dashboard", dashboard_page()),
                    ("Modules", modules_page()),
                    ("Content Library", library_page()),
                    ("Analytics", analytics_page()),
                    ("Settings", settings_page()),
                    ("Publish", publish_page()),
                    dashboard_page(),
                ),
                class_name="p-4 md:p-6 lg:p-8",
            ),
            class_name=rx.cond(
                State.sidebar_collapsed,
                "transition-all md:ml-20",
                "transition-all md:ml-64",
            ),
        ),
        class_name="min-h-screen w-full bg-gray-50 font-['Lora']",
    )


@rx.page(route="/create-module")
def create_module() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.div(
            navbar(),
            rx.el.main(create_module_page(), class_name="p-4 md:p-6 lg:p-8"),
            class_name=rx.cond(
                State.sidebar_collapsed,
                "transition-all md:ml-20",
                "transition-all md:ml-64",
            ),
        ),
        class_name="min-h-screen w-full bg-gray-50 font-['Lora']",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Lora:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, on_load=State.on_load)
app.add_page(create_module, on_load=State.on_load)