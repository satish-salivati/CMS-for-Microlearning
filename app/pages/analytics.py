import reflex as rx
from app.states.analytics_state import AnalyticsState


def chart_container(title: str, chart: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.h3(title, class_name="text-lg font-semibold text-gray-800 mb-4"),
        chart,
        class_name="bg-white p-6 rounded-xl border border-gray-200 shadow-sm",
    )


def analytics_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1("Analytics", class_name="text-3xl font-bold text-gray-800"),
            rx.el.p(
                "Track learner engagement and module performance.",
                class_name="text-gray-600 mt-1",
            ),
            class_name="mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.button(
                    rx.icon("download", class_name="h-4 w-4 mr-2"),
                    "Export PDF Report",
                    on_click=lambda: AnalyticsState.export_data("pdf"),
                    class_name="flex items-center bg-white border border-gray-300 text-gray-800 font-semibold py-2 px-4 rounded-lg hover:bg-gray-50 transition-colors shadow-sm",
                ),
                rx.el.button(
                    rx.icon("table", class_name="h-4 w-4 mr-2"),
                    "Export CSV Data",
                    on_click=lambda: AnalyticsState.export_data("csv"),
                    class_name="flex items-center bg-teal-600 text-white font-semibold py-2 px-4 rounded-lg hover:bg-teal-700 transition-colors shadow-sm",
                ),
                class_name="flex gap-4",
            ),
            class_name="flex justify-end mb-6",
        ),
        rx.el.div(
            chart_container(
                "Learner Growth",
                rx.recharts.line_chart(
                    rx.recharts.graphing_tooltip(),
                    rx.recharts.line(data_key="pv", stroke="#8884d8", type_="monotone"),
                    rx.recharts.line(data_key="uv", stroke="#82ca9d", type_="monotone"),
                    rx.recharts.x_axis(data_key="name"),
                    rx.recharts.y_axis(),
                    data=AnalyticsState.learner_data,
                    height=300,
                ),
            ),
            chart_container(
                "Module Engagement",
                rx.recharts.bar_chart(
                    rx.recharts.graphing_tooltip(),
                    rx.recharts.bar(data_key="pv", fill="#8884d8"),
                    rx.recharts.bar(data_key="uv", fill="#82ca9d"),
                    rx.recharts.x_axis(data_key="name"),
                    rx.recharts.y_axis(),
                    data=AnalyticsState.module_engagement,
                    height=300,
                ),
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6",
        ),
        chart_container(
            "Learner Progress by Module",
            rx.recharts.radar_chart(
                rx.recharts.graphing_tooltip(),
                rx.recharts.polar_grid(),
                rx.recharts.polar_angle_axis(data_key="name"),
                rx.recharts.radar(
                    data_key="completed",
                    stroke="#8884d8",
                    fill="#8884d8",
                    fill_opacity=0.6,
                ),
                data=AnalyticsState.learner_progress,
                height=400,
            ),
        ),
        class_name="w-full",
    )