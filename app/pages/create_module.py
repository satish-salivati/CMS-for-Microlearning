import reflex as rx
from app.states.module_creation_state import ModuleCreationState, Step, ContentChunk


def step_indicator(step: Step, index: rx.Var[int]) -> rx.Component:
    current_step_index = ModuleCreationState.current_step - 1
    return rx.el.div(
        rx.el.div(
            rx.cond(
                current_step_index > index,
                rx.icon("check", class_name="w-5 h-5 text-white"),
                rx.el.span(index + 1, class_name="text-sm font-semibold"),
            ),
            class_name=rx.cond(
                current_step_index > index,
                "w-8 h-8 rounded-full flex items-center justify-center bg-teal-600 text-white",
                rx.cond(
                    current_step_index == index,
                    "w-8 h-8 rounded-full flex items-center justify-center border-2 border-teal-600 bg-teal-50 text-teal-700",
                    "w-8 h-8 rounded-full flex items-center justify-center border-2 border-gray-300 bg-gray-100 text-gray-500",
                ),
            ),
        ),
        rx.el.div(
            rx.el.p(
                step["title"],
                class_name=rx.cond(
                    current_step_index >= index,
                    "text-sm font-semibold text-gray-800",
                    "text-sm font-medium text-gray-500",
                ),
            ),
            class_name="mt-2 text-center",
        ),
        class_name="flex flex-col items-center",
    )


def upload_step() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Upload Content", class_name="text-2xl font-semibold text-gray-800 mb-2"
        ),
        rx.el.p(
            "Start by uploading your learning materials. You can upload PDFs, documents, presentations, or videos.",
            class_name="text-gray-600 mb-6",
        ),
        rx.upload.root(
            rx.el.div(
                rx.icon("cloud-upload", class_name="w-12 h-12 text-gray-400 mb-4"),
                rx.el.h3(
                    "Drag & drop files or click to upload",
                    class_name="text-lg font-semibold text-gray-700",
                ),
                rx.el.p(
                    "Supported formats: PDF, DOCX, PPT, MP4, PNG, JPG",
                    class_name="text-sm text-gray-500",
                ),
                class_name="flex flex-col items-center justify-center p-12 border-2 border-dashed border-gray-300 rounded-lg hover:bg-gray-50 transition-colors",
            ),
            id="upload1",
            multiple=True,
            accept={
                "application/pdf": [".pdf"],
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document": [
                    ".docx"
                ],
                "application/vnd.ms-powerpoint": [".ppt"],
                "video/mp4": [".mp4"],
                "image/png": [".png"],
                "image/jpeg": [".jpg", ".jpeg"],
            },
            on_drop=ModuleCreationState.handle_upload(
                rx.upload_files(upload_id="upload1")
            ),
            class_name="w-full cursor-pointer",
        ),
        rx.cond(
            ModuleCreationState.is_uploading,
            rx.el.div(
                rx.el.p("Uploading... {ModuleCreationState.upload_progress}%"),
                rx.progress(
                    value=ModuleCreationState.upload_progress, class_name="w-full mt-2"
                ),
                class_name="w-full mt-4",
            ),
        ),
        rx.el.div(
            rx.el.h3("Selected Files:", class_name="font-semibold mt-6 mb-2"),
            rx.el.ul(
                rx.foreach(
                    rx.selected_files("upload1"),
                    lambda file: rx.el.li(
                        rx.icon("file", class_name="h-4 w-4 mr-2"),
                        file,
                        class_name="flex items-center p-2 bg-gray-100 rounded-md text-sm",
                    ),
                ),
                class_name="space-y-2",
            ),
            class_name="w-full",
        ),
        class_name="w-full max-w-2xl mx-auto",
    )


def configure_step() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Configure Module", class_name="text-2xl font-semibold text-gray-800 mb-2"
        ),
        rx.el.p(
            "Provide details about your new module to help learners understand its content.",
            class_name="text-gray-600 mb-6",
        ),
        rx.el.div(
            rx.el.label("Module Title", class_name="font-semibold text-gray-700"),
            rx.el.input(
                placeholder="e.g. Introduction to Sales",
                default_value=ModuleCreationState.module_title,
                on_change=ModuleCreationState.set_module_title,
                class_name="w-full mt-2 p-2 border border-gray-300 rounded-md",
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.label("Module Description", class_name="font-semibold text-gray-700"),
            rx.el.textarea(
                placeholder="A brief summary of what this module covers.",
                default_value=ModuleCreationState.module_description,
                on_change=ModuleCreationState.set_module_description,
                class_name="w-full mt-2 p-2 border border-gray-300 rounded-md",
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.label("Tags", class_name="font-semibold text-gray-700"),
            rx.el.div(
                rx.el.input(
                    placeholder="Add a tag and press enter",
                    on_change=ModuleCreationState.set_current_tag,
                    on_key_down=lambda e: rx.cond(
                        e == "Enter", ModuleCreationState.add_tag(), rx.noop()
                    ),
                    class_name="flex-grow p-2 border border-gray-300 rounded-l-md",
                    default_value=ModuleCreationState.current_tag,
                ),
                rx.el.button(
                    "Add Tag",
                    on_click=ModuleCreationState.add_tag,
                    class_name="bg-teal-600 text-white px-4 py-2 rounded-r-md hover:bg-teal-700",
                ),
                class_name="flex mt-2",
            ),
            rx.el.div(
                rx.foreach(
                    ModuleCreationState.module_tags,
                    lambda tag: rx.el.span(
                        tag,
                        rx.el.button(
                            rx.icon("x", class_name="h-3 w-3"),
                            on_click=lambda: ModuleCreationState.remove_tag(tag),
                            class_name="ml-2 text-red-500 hover:text-red-700",
                        ),
                        class_name="flex items-center bg-gray-200 text-gray-800 text-sm font-medium mr-2 mb-2 px-2.5 py-0.5 rounded-full",
                    ),
                ),
                class_name="flex flex-wrap mt-2",
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.label(
                    "Estimated Time (minutes)", class_name="font-semibold text-gray-700"
                ),
                rx.el.input(
                    type="number",
                    placeholder="e.g. 15",
                    default_value=ModuleCreationState.estimated_time,
                    on_change=ModuleCreationState.set_estimated_time,
                    class_name="w-full mt-2 p-2 border border-gray-300 rounded-md",
                ),
                class_name="w-full md:w-1/2 md:pr-2",
            ),
            rx.el.div(
                rx.el.label("Difficulty", class_name="font-semibold text-gray-700"),
                rx.el.select(
                    ["Beginner", "Intermediate", "Advanced"],
                    default_value=ModuleCreationState.difficulty,
                    on_change=ModuleCreationState.set_difficulty,
                    class_name="w-full mt-2 p-2 border border-gray-300 rounded-md bg-white",
                ),
                class_name="w-full md:w-1/2 md:pl-2 mt-4 md:mt-0",
            ),
            class_name="flex flex-col md:flex-row",
        ),
        class_name="w-full max-w-2xl mx-auto",
    )


def chunk_item(chunk: ContentChunk, index: rx.Var[int]) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "grip-vertical", class_name="h-5 w-5 text-gray-400 mr-3 cursor-grab"
            ),
            rx.el.div(
                rx.el.p(chunk["title"], class_name="font-semibold text-gray-800"),
                rx.el.p(
                    chunk["content"].to_string()[:50] + "...",
                    class_name="text-sm text-gray-500",
                ),
                class_name="flex-1",
            ),
            rx.el.button(
                rx.icon("copy", class_name="h-4 w-4"),
                on_click=lambda: ModuleCreationState.edit_chunk(chunk["id"]),
                class_name="p-2 hover:bg-gray-100 rounded-md",
            ),
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4 text-red-500"),
                class_name="p-2 hover:bg-red-50 rounded-md",
            ),
            class_name="flex items-center p-4 border border-gray-200 rounded-lg bg-white shadow-sm",
        ),
        class_name="w-full",
    )


def customize_step() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Customize Content", class_name="text-2xl font-semibold text-gray-800 mb-2"
        ),
        rx.el.p(
            "Break down your content into bite-sized chunks, add interactive elements, and embed multimedia.",
            class_name="text-gray-600 mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Content Chunks",
                    class_name="text-xl font-semibold text-gray-800 mb-4",
                ),
                rx.el.div(
                    rx.el.input(
                        placeholder="New chunk title",
                        default_value=ModuleCreationState.new_chunk_title,
                        on_change=ModuleCreationState.set_new_chunk_title,
                        class_name="flex-grow p-2 border border-gray-300 rounded-l-md",
                    ),
                    rx.el.button(
                        "Add Chunk",
                        on_click=ModuleCreationState.add_chunk,
                        class_name="bg-teal-600 text-white px-4 py-2 rounded-r-md hover:bg-teal-700",
                    ),
                    class_name="flex mb-6",
                ),
                rx.el.div(
                    rx.foreach(ModuleCreationState.content_chunks, chunk_item),
                    class_name="space-y-4",
                ),
                class_name="w-full lg:w-1/2 lg:pr-4",
            ),
            rx.el.div(
                rx.el.h3(
                    "Interactive Elements",
                    class_name="text-xl font-semibold text-gray-800 mb-4",
                ),
                rx.el.select(
                    ["quiz", "flashcard"],
                    placeholder="Select element type...",
                    on_change=ModuleCreationState.set_new_interactive_type,
                    class_name="w-full p-2 border border-gray-300 rounded-md mb-2 bg-white",
                ),
                rx.el.input(
                    placeholder="Element title...",
                    on_change=ModuleCreationState.set_new_interactive_title,
                    class_name="w-full p-2 border border-gray-300 rounded-md mb-4",
                    default_value=ModuleCreationState.new_interactive_title,
                ),
                rx.el.button(
                    "Add Interactive Element",
                    on_click=ModuleCreationState.add_interactive_element,
                    class_name="w-full bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 mb-6",
                ),
                rx.el.h3(
                    "Multimedia Embeds",
                    class_name="text-xl font-semibold text-gray-800 mb-4 mt-8",
                ),
                rx.el.select(
                    ["video", "image", "audio"],
                    placeholder="Select media type...",
                    on_change=ModuleCreationState.set_multimedia_type,
                    class_name="w-full p-2 border border-gray-300 rounded-md mb-2 bg-white",
                ),
                rx.el.input(
                    placeholder="Media URL or upload...",
                    on_change=ModuleCreationState.set_multimedia_url,
                    class_name="w-full p-2 border border-gray-300 rounded-md mb-4",
                    default_value=ModuleCreationState.multimedia_url,
                ),
                rx.el.button(
                    "Add Multimedia",
                    on_click=ModuleCreationState.add_multimedia,
                    class_name="w-full bg-purple-600 text-white px-4 py-2 rounded-md hover:bg-purple-700",
                ),
                class_name="w-full lg:w-1/2 lg:pl-4 mt-8 lg:mt-0",
            ),
            class_name="flex flex-col lg:flex-row",
        ),
        class_name="w-full max-w-6xl mx-auto",
    )


def preview_step() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Preview & Theme", class_name="text-2xl font-semibold text-gray-800 mb-2"
        ),
        rx.el.p(
            "See how your module will look and apply theme customizations.",
            class_name="text-gray-600 mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.button(
                        rx.icon("smartphone", class_name="h-5 w-5"),
                        on_click=lambda: ModuleCreationState.set_preview_device(
                            "mobile"
                        ),
                        class_name=rx.cond(
                            ModuleCreationState.preview_device == "mobile",
                            "p-2 rounded-md bg-teal-100 text-teal-700",
                            "p-2 rounded-md hover:bg-gray-100",
                        ),
                    ),
                    rx.el.button(
                        rx.icon("tablet", class_name="h-5 w-5"),
                        on_click=lambda: ModuleCreationState.set_preview_device(
                            "tablet"
                        ),
                        class_name=rx.cond(
                            ModuleCreationState.preview_device == "tablet",
                            "p-2 rounded-md bg-teal-100 text-teal-700",
                            "p-2 rounded-md hover:bg-gray-100",
                        ),
                    ),
                    rx.el.button(
                        rx.icon("laptop", class_name="h-5 w-5"),
                        on_click=lambda: ModuleCreationState.set_preview_device(
                            "desktop"
                        ),
                        class_name=rx.cond(
                            ModuleCreationState.preview_device == "desktop",
                            "p-2 rounded-md bg-teal-100 text-teal-700",
                            "p-2 rounded-md hover:bg-gray-100",
                        ),
                    ),
                    class_name="flex justify-center gap-4 mb-6 p-2 bg-gray-100 rounded-lg border",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.h1(
                            ModuleCreationState.module_title,
                            class_name="text-2xl font-bold mb-2",
                            style={"color": ModuleCreationState.theme_primary_color},
                        ),
                        rx.el.p(
                            ModuleCreationState.module_description,
                            class_name="text-gray-600 mb-4",
                        ),
                        rx.foreach(
                            ModuleCreationState.content_chunks,
                            lambda chunk: rx.el.div(
                                rx.el.h2(
                                    chunk["title"],
                                    class_name="text-xl font-semibold mt-4 mb-2",
                                ),
                                rx.el.p(chunk["content"].to_string()),
                                class_name="mb-4 p-4 border rounded-lg",
                            ),
                        ),
                        class_name="p-6 bg-white border rounded-lg shadow-inner h-full overflow-y-auto",
                        style={"fontFamily": ModuleCreationState.theme_font},
                    ),
                    class_name=rx.match(
                        ModuleCreationState.preview_device,
                        (
                            "mobile",
                            "w-full max-w-sm mx-auto h-[70vh] bg-gray-800 p-2 rounded-xl border-4 border-gray-800 shadow-2xl",
                        ),
                        (
                            "tablet",
                            "w-full max-w-2xl mx-auto h-[70vh] bg-gray-800 p-2 rounded-xl border-4 border-gray-800 shadow-2xl",
                        ),
                        (
                            "desktop",
                            "w-full mx-auto h-[70vh] bg-gray-200 p-2 rounded-xl",
                        ),
                        "w-full mx-auto h-[70vh] bg-gray-200 p-2 rounded-xl",
                    ),
                ),
                class_name="w-full lg:w-2/3",
            ),
            rx.el.div(
                rx.el.h3(
                    "Theme Customization", class_name="text-xl font-semibold mb-4"
                ),
                rx.el.div(
                    rx.el.label("Primary Color", class_name="font-medium"),
                    rx.el.input(
                        type="color",
                        default_value=ModuleCreationState.theme_primary_color,
                        on_change=ModuleCreationState.set_theme_primary_color,
                        class_name="w-full h-10 p-1 border rounded-md",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Font Family", class_name="font-medium"),
                    rx.el.select(
                        ["Lora", "Inter", "Roboto", "Open Sans"],
                        default_value=ModuleCreationState.theme_font,
                        on_change=ModuleCreationState.set_theme_font,
                        class_name="w-full mt-1 p-2 border rounded-md bg-white",
                    ),
                    class_name="mb-4",
                ),
                rx.upload.root(
                    rx.el.div(
                        rx.icon("image-up", class_name="h-6 w-6 mr-2"),
                        "Upload Logo",
                        class_name="flex items-center justify-center p-4 border-2 border-dashed rounded-md cursor-pointer hover:bg-gray-50",
                    ),
                    id="logo_upload",
                    on_drop=ModuleCreationState.handle_upload(
                        rx.upload_files(upload_id="logo_upload")
                    ),
                ),
                class_name="w-full lg:w-1/3 p-6 bg-gray-50 rounded-lg border ml-0 lg:ml-8 mt-8 lg:mt-0",
            ),
            class_name="flex flex-col lg:flex-row",
        ),
        class_name="w-full mx-auto",
    )


def publish_step() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Publish Module", class_name="text-2xl font-semibold text-gray-800 mb-2"
        ),
        rx.el.p(
            "Finalize your module status and share it with your audience.",
            class_name="text-gray-600 mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h3("Publishing Status", class_name="text-lg font-semibold mb-2"),
                rx.el.select(
                    ["draft", "review", "approved", "published"],
                    default_value=ModuleCreationState.module_status,
                    on_change=ModuleCreationState.set_module_status,
                    class_name="w-full p-2 border rounded-md bg-white",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.el.h3("Sharing Options", class_name="text-lg font-semibold mb-2"),
                rx.el.button(
                    "Generate Share Link",
                    on_click=ModuleCreationState.generate_share_link,
                    class_name="w-full bg-indigo-600 text-white p-2 rounded-md hover:bg-indigo-700 mb-4",
                ),
                rx.cond(
                    ModuleCreationState.share_link != "",
                    rx.el.div(
                        rx.el.input(
                            default_value=ModuleCreationState.share_link,
                            disabled=True,
                            class_name="w-full p-2 border rounded-md bg-gray-100",
                        ),
                        rx.el.p(
                            ModuleCreationState.embed_code,
                            class_name="text-xs bg-gray-100 p-2 mt-2 rounded font-mono",
                        ),
                    ),
                ),
                class_name="mb-6",
            ),
            class_name="w-full max-w-md mx-auto p-8 border rounded-lg shadow-sm bg-gray-50",
        ),
        class_name="w-full mx-auto",
    )


def create_module_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Create New Module", class_name="text-3xl font-bold text-gray-800"
                ),
                rx.el.p(
                    "Follow the steps to build your microlearning module.",
                    class_name="text-gray-600 mt-1",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.foreach(ModuleCreationState.steps, step_indicator),
                    class_name="flex justify-between w-full max-w-4xl mx-auto",
                ),
                rx.el.div(
                    class_name="relative w-full h-px bg-gray-300 mt-4",
                    style={
                        "top": "-2.75rem",
                        "z-index": "-1",
                        "max-width": "calc(100% - 10rem)",
                        "margin": "0 auto",
                    },
                ),
                class_name="mb-12",
            ),
            rx.el.div(
                rx.match(
                    ModuleCreationState.current_step,
                    (1, upload_step()),
                    (2, configure_step()),
                    (3, customize_step()),
                    (4, preview_step()),
                    (5, publish_step()),
                    rx.el.div("Unknown step"),
                ),
                class_name="bg-white p-8 rounded-xl border border-gray-200 shadow-sm",
            ),
            rx.el.div(
                rx.el.button(
                    "Previous",
                    on_click=ModuleCreationState.previous_step,
                    disabled=~ModuleCreationState.can_go_previous,
                    class_name="px-6 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300 disabled:opacity-50 disabled:cursor-not-allowed",
                ),
                rx.el.div(
                    rx.el.button(
                        "Save as Draft",
                        class_name="px-6 py-2 bg-white border border-gray-300 text-gray-800 rounded-md hover:bg-gray-50",
                    ),
                    rx.cond(
                        ModuleCreationState.current_step == 5,
                        rx.el.button(
                            "Publish Module",
                            on_click=lambda: ModuleCreationState.set_module_status(
                                "published"
                            ),
                            class_name="px-6 py-2 bg-green-600 text-white rounded-md hover:bg-green-700",
                        ),
                        rx.el.button(
                            "Next",
                            on_click=ModuleCreationState.next_step,
                            disabled=~ModuleCreationState.can_go_next,
                            class_name="px-6 py-2 bg-teal-600 text-white rounded-md hover:bg-teal-700 disabled:opacity-50 disabled:cursor-not-allowed",
                        ),
                    ),
                    class_name="flex gap-4",
                ),
                class_name="flex justify-between items-center mt-8 pt-6 border-t border-gray-200",
            ),
            class_name="w-full max-w-6xl mx-auto",
        ),
        class_name="p-4 md:p-6 lg:p-8",
    )