import reflex as rx
from app.states.dashboard_state import StatCard


def stats_card(stat: StatCard) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(stat["name"], class_name="text-sm font-medium text-gray-500"),
            rx.icon(stat["icon"], class_name="h-6 w-6 text-gray-400"),
            class_name="flex items-center justify-between",
        ),
        rx.el.div(
            rx.el.p(stat["value"], class_name="text-3xl font-bold text-gray-900"),
            rx.el.div(
                rx.icon(
                    rx.cond(
                        stat["change_type"] == "increase",
                        "arrow-up-right",
                        "arrow-down-right",
                    ),
                    class_name="h-4 w-4",
                ),
                rx.el.span(stat["change"]),
                class_name=rx.cond(
                    stat["change_type"] == "increase",
                    "flex items-center text-sm font-semibold text-green-600",
                    "flex items-center text-sm font-semibold text-red-600",
                ),
            ),
            class_name="flex items-end justify-between mt-2",
        ),
        class_name="bg-white p-6 rounded-xl border border-gray-200 shadow-sm hover:shadow-lg transition-shadow duration-300",
    )