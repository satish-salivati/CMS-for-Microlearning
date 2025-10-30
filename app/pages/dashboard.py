import reflex as rx
from app.states.dashboard_state import DashboardState, StatCard, RecentModule, Activity
from app.components.stats_card import stats_card


def chart_card(
    title: str, data: rx.Var[list], data_key: str, color: str
) -> rx.Component:
    return rx.el.div(
        rx.el.h3(title, class_name="text-lg font-semibold text-gray-800"),
        rx.el.div(
            rx.recharts.area_chart(
                rx.recharts.cartesian_grid(
                    stroke_dasharray="3 3", horizontal=True, vertical=False
                ),
                rx.recharts.graphing_tooltip(
                    cursor=False,
                    content_style={
                        "background": "white",
                        "border": "1px solid #e5e7eb",
                        "borderRadius": "0.5rem",
                    },
                ),
                rx.recharts.x_axis(
                    data_key="name",
                    axis_line=False,
                    tick_line=False,
                    class_name="text-xs",
                ),
                rx.recharts.y_axis(
                    axis_line=False, tick_line=False, class_name="text-xs"
                ),
                rx.recharts.area(
                    type_="monotone",
                    data_key=data_key,
                    stroke=color,
                    fill=color,
                    fill_opacity=0.3,
                ),
                data=data,
                height=300,
                class_name="[&_.recharts-tooltip-cursor]:hidden",
            ),
            class_name="-ml-4",
        ),
        class_name="bg-white p-6 rounded-xl border border-gray-200 shadow-sm col-span-1 lg:col-span-2",
    )


def recent_module_item(module: RecentModule) -> rx.Component:
    status_colors = {
        "published": "bg-green-100 text-green-800",
        "draft": "bg-yellow-100 text-yellow-800",
        "archived": "bg-gray-100 text-gray-800",
    }
    return rx.el.div(
        rx.el.div(
            rx.image(src=module["author_avatar"], class_name="h-10 w-10 rounded-full"),
            rx.el.div(
                rx.el.p(module["title"], class_name="font-semibold text-gray-900"),
                rx.el.p(
                    f"By {module['author']} • {module['last_updated']}",
                    class_name="text-sm text-gray-500",
                ),
                class_name="flex-1",
            ),
            class_name="flex items-center gap-4",
        ),
        rx.el.div(
            rx.el.span(
                module["status"].capitalize(),
                class_name=rx.match(
                    module["status"],
                    (
                        "published",
                        "px-2 py-1 text-xs font-medium rounded-full bg-green-100 text-green-800",
                    ),
                    (
                        "draft",
                        "px-2 py-1 text-xs font-medium rounded-full bg-yellow-100 text-yellow-800",
                    ),
                    (
                        "archived",
                        "px-2 py-1 text-xs font-medium rounded-full bg-gray-100 text-gray-800",
                    ),
                    "",
                ),
            ),
            rx.el.button(
                rx.icon("send_horizontal", class_name="h-4 w-4"),
                class_name="p-1 rounded-md hover:bg-gray-100",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="flex items-center justify-between p-4 border-b border-gray-100",
    )


def activity_item(activity: Activity) -> rx.Component:
    return rx.el.div(
        rx.image(src=activity["user_avatar"], class_name="h-9 w-9 rounded-full"),
        rx.el.div(
            rx.el.p(
                rx.el.strong(activity["user"], class_name="font-semibold"),
                f" {activity['action']} ",
                rx.el.strong(
                    activity["target"], class_name="font-semibold text-teal-600"
                ),
                class_name="text-sm text-gray-600",
            ),
            rx.el.p(activity["timestamp"], class_name="text-xs text-gray-400"),
        ),
        class_name="flex items-start gap-3",
    )


def dashboard_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1("Dashboard", class_name="text-3xl font-bold text-gray-800"),
                rx.el.p(
                    "Welcome back! Here's a snapshot of your platform.",
                    class_name="text-gray-600 mt-1",
                ),
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("cloud_upload", class_name="h-4 w-4 mr-2"),
                    "Upload Content",
                    class_name="flex items-center bg-white border border-gray-300 text-gray-800 font-semibold py-2 px-4 rounded-lg hover:bg-gray-50 transition-colors shadow-sm",
                ),
                rx.el.button(
                    rx.icon("circle_plus", class_name="h-4 w-4 mr-2"),
                    "Create Module",
                    on_click=lambda: rx.redirect("/create-module"),
                    class_name="flex items-center bg-teal-600 text-white font-semibold py-2 px-4 rounded-lg hover:bg-teal-700 transition-colors shadow-sm",
                ),
                class_name="flex items-center gap-4",
            ),
            class_name="flex flex-col md:flex-row items-start md:items-center justify-between mb-8 gap-4",
        ),
        rx.el.div(
            rx.foreach(DashboardState.stats, stats_card),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            chart_card(
                "Completion Rate Trend",
                DashboardState.completion_chart_data,
                "value",
                "#14b8a6",
            ),
            chart_card(
                "Engagement Score Trend",
                DashboardState.engagement_chart_data,
                "value",
                "#0ea5e9",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "Recent Modules",
                        class_name="text-lg font-semibold text-gray-800",
                    ),
                    rx.el.div(
                        rx.el.button(
                            "All",
                            on_click=lambda: DashboardState.set_module_filter("all"),
                            class_name=rx.cond(
                                DashboardState.module_filter == "all",
                                "px-3 py-1 text-sm font-medium rounded-md bg-teal-100 text-teal-700",
                                "px-3 py-1 text-sm font-medium rounded-md hover:bg-gray-100",
                            ),
                        ),
                        rx.el.button(
                            "Published",
                            on_click=lambda: DashboardState.set_module_filter(
                                "published"
                            ),
                            class_name=rx.cond(
                                DashboardState.module_filter == "published",
                                "px-3 py-1 text-sm font-medium rounded-md bg-teal-100 text-teal-700",
                                "px-3 py-1 text-sm font-medium rounded-md hover:bg-gray-100",
                            ),
                        ),
                        rx.el.button(
                            "Draft",
                            on_click=lambda: DashboardState.set_module_filter("draft"),
                            class_name=rx.cond(
                                DashboardState.module_filter == "draft",
                                "px-3 py-1 text-sm font-medium rounded-md bg-teal-100 text-teal-700",
                                "px-3 py-1 text-sm font-medium rounded-md hover:bg-gray-100",
                            ),
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    class_name="flex items-center justify-between mb-4",
                ),
                rx.foreach(DashboardState.filtered_modules, recent_module_item),
                class_name="bg-white p-0 rounded-xl border border-gray-200 shadow-sm col-span-1 lg:col-span-3",
            ),
            rx.el.div(
                rx.el.h3(
                    "Activity Feed",
                    class_name="text-lg font-semibold text-gray-800 mb-4",
                ),
                rx.el.div(
                    rx.foreach(DashboardState.activities, activity_item),
                    class_name="flex flex-col gap-6",
                ),
                class_name="bg-white p-6 rounded-xl border border-gray-200 shadow-sm col-span-1",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-4 gap-6",
        ),
        class_name="w-full",
    )