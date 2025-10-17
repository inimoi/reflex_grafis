import reflex as rx

from ..navigation.routes import Routes
from ..utils import utils


rx.page( route=Routes.CONTACTO, 
        title=utils.contacto_title ,
        description=utils.contacto_description,
        meta=utils.contacto_meta,
        image=utils.preview
         )
def contacto() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Project Grafis! ☢️", size="9"),
            rx.text(
                "Página contacto 📡",
                
            ),
          
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )