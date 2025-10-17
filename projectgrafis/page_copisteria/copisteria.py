import reflex as rx

from ..navigation.routes import Routes
from ..utils import utils


rx.page( route=Routes.COPISTERIA, 
        title=utils.copisteria_title,
        description=utils.copisteria_description,
        meta=utils.copisteria_meta,
        image=utils.preview
         )
def copisteria() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Project Grafis! ☢️", size="9"),
            rx.text(
                "Página copisteria 🖨️",
            ),
          
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )