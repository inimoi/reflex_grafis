import reflex as rx

from ..navigation.routes import Routes
from ..utils import utils


rx.page( route=Routes.CONTACTO, 
        title=utils.dondeencontrarnos_title ,
        description=utils.dondeencontrarnos_description,
        meta=utils.dondeencontrarnos_meta,
        image=utils.preview
         )
def dondeencontrarnos() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Project Grafis! ☢️", size="9"),
            rx.text(
                "Página donde encontrarnos 🎭",
                
            ),
          
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )