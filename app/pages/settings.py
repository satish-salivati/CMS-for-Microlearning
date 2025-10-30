import reflex as rx
from app.states.settings_state import SettingsState, Member


def setting_section(title: str, *children) -> rx.Component:
    return rx.el.div(
        rx.el.h2(title, class_name="text-xl font-semibold text-gray-800 mb-4"),
        rx.el.div(*children, class_name="grid grid-cols-1 md:grid-cols-2 gap-6"),
        class_name="bg-white p-6 rounded-xl border border-gray-200 shadow-sm mb-8",
    )


def text_input_field(
    label: str, placeholder: str, value: rx.Var, on_change
) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="block text-sm font-medium text-gray-700 mb-1"),
        rx.el.input(
            placeholder=placeholder,
            default_value=value,
            on_change=on_change,
            class_name="w-full bg-gray-50 border-gray-300 rounded-lg text-sm focus:ring-teal-500 focus:border-teal-500",
        ),
    )


def team_member_row(member: Member) -> rx.Component:
    return rx.el.div(
        rx.image(src=member["avatar"], class_name="h-10 w-10 rounded-full"),
        rx.el.div(
            rx.el.p(member["name"], class_name="font-semibold"),
            rx.el.p(member["email"], class_name="text-sm text-gray-500"),
        ),
        rx.el.div(
            member["role"],
            class_name="text-sm font-medium px-2 py-1 bg-gray-100 rounded-full",
        ),
        rx.el.button(
            "Remove",
            on_click=lambda: SettingsState.remove_team_member(member["email"]),
            class_name="text-sm text-red-500 hover:underline",
        ),
        class_name="flex items-center gap-4 p-2 border-b",
    )


def settings_tab(name: str, label: str) -> rx.Component:
    return rx.el.button(
        label,
        on_click=lambda: SettingsState.set_active_tab(name),
        class_name=rx.cond(
            SettingsState.active_tab == name,
            "px-4 py-2 font-semibold border-b-2 border-teal-600 text-teal-600",
            "px-4 py-2 font-medium text-gray-500 hover:text-gray-700",
        ),
    )


def profile_settings() -> rx.Component:
    return setting_section(
        "User Profile",
        text_input_field(
            "Full Name",
            "Your full name",
            SettingsState.full_name,
            SettingsState.set_full_name,
        ),
        text_input_field(
            "Email Address",
            "Your email address",
            SettingsState.email,
            SettingsState.set_email,
        ),
    )


def notifications_settings() -> rx.Component:
    return setting_section(
        "Notifications",
        rx.el.div(
            rx.el.label(
                rx.el.div(
                    rx.el.input(
                        type="checkbox",
                        checked=SettingsState.email_notifications,
                        on_change=SettingsState.set_email_notifications,
                        class_name="h-4 w-4 text-teal-600 border-gray-300 rounded",
                    ),
                    class_name="mr-2",
                ),
                rx.el.div(
                    rx.el.p(
                        "Email Notifications", class_name="font-medium text-gray-800"
                    ),
                    rx.el.p(
                        "Receive updates about your modules and learners.",
                        class_name="text-sm text-gray-500",
                    ),
                ),
                class_name="flex items-center",
            )
        ),
        rx.el.div(
            rx.el.label(
                rx.el.div(
                    rx.el.input(
                        type="checkbox",
                        checked=SettingsState.push_notifications,
                        on_change=SettingsState.set_push_notifications,
                        class_name="h-4 w-4 text-teal-600 border-gray-300 rounded",
                    ),
                    class_name="mr-2",
                ),
                rx.el.div(
                    rx.el.p(
                        "Push Notifications", class_name="font-medium text-gray-800"
                    ),
                    rx.el.p(
                        "Get real-time alerts on your devices.",
                        class_name="text-sm text-gray-500",
                    ),
                ),
                class_name="flex items-center",
            )
        ),
    )


def branding_settings() -> rx.Component:
    return setting_section(
        "Branding",
        rx.el.div(
            rx.el.label(
                "Brand Color", class_name="block text-sm font-medium text-gray-700 mb-1"
            ),
            rx.el.input(
                type="color",
                default_value=SettingsState.brand_color,
                on_change=SettingsState.set_brand_color,
                class_name="w-24 h-10 p-1 border rounded-md",
            ),
        ),
        rx.upload.root(
            rx.el.div(
                rx.icon("image-up", class_name="h-6 w-6 mr-2"),
                rx.cond(
                    SettingsState.brand_logo,
                    rx.el.span(f"Logo: {SettingsState.brand_logo}"),
                    rx.el.span("Upload Logo"),
                ),
                class_name="flex items-center justify-center p-4 border-2 border-dashed rounded-md cursor-pointer hover:bg-gray-50",
            ),
            id="logo_upload_settings",
            on_drop=SettingsState.handle_logo_upload(
                rx.upload_files(upload_id="logo_upload_settings")
            ),
        ),
    )


def team_management_settings() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Team Management", class_name="text-xl font-semibold text-gray-800 mb-4"
        ),
        rx.el.div(
            rx.el.div(
                rx.el.input(
                    placeholder="new.member@example.com",
                    class_name="flex-grow p-2 border rounded-l-md",
                    on_change=SettingsState.set_new_member_email,
                    default_value=SettingsState.new_member_email,
                ),
                rx.el.select(
                    ["Admin", "Editor", "Viewer"],
                    class_name="p-2 border-y bg-white",
                    on_change=SettingsState.set_new_member_role,
                    default_value=SettingsState.new_member_role,
                ),
                rx.el.button(
                    "Add Member",
                    class_name="bg-teal-600 text-white px-4 py-2 rounded-r-md hover:bg-teal-700",
                    on_click=SettingsState.add_team_member,
                ),
                class_name="flex mb-4",
            ),
            rx.el.div(rx.foreach(SettingsState.team_members, team_member_row)),
            class_name="space-y-2",
        ),
        class_name="bg-white p-6 rounded-xl border border-gray-200 shadow-sm mb-8",
    )


def settings_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1("Settings", class_name="text-3xl font-bold text-gray-800"),
            rx.el.p(
                "Configure your account and platform settings.",
                class_name="text-gray-600 mt-1",
            ),
            class_name="mb-8",
        ),
        rx.el.div(
            rx.el.div(
                settings_tab("profile", "User Profile"),
                settings_tab("notifications", "Notifications"),
                settings_tab("branding", "Branding"),
                settings_tab("team", "Team Management"),
                class_name="flex border-b mb-8",
            ),
            rx.match(
                SettingsState.active_tab,
                ("profile", profile_settings()),
                ("notifications", notifications_settings()),
                ("branding", branding_settings()),
                ("team", team_management_settings()),
                profile_settings(),
            ),
        ),
        rx.el.div(
            rx.el.button(
                "Save All Settings",
                on_click=SettingsState.save_settings,
                class_name="px-6 py-2 bg-teal-600 text-white rounded-md hover:bg-teal-700 font-semibold",
            ),
            class_name="flex justify-end mt-8",
        ),
        class_name="w-full max-w-4xl mx-auto",
    )