import reflex as rx

from ..navigation.routes import Routes
from ..utils import utils


rx.page( route=Routes.PAPELERIA, 
        title=utils.papeleria_title,
        description=utils.papeleria_description,
        meta=utils.papeleria_meta,
        image=utils.preview
         )
def papeleria() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Project Grafis! ☢️", size="9"),
            rx.text(
                "Página papelería 📝",
            ),
          
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )