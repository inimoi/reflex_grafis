import reflex as rx

from ..navigation.routes import Routes
from ..utils import utils


rx.page( route=Routes.REGISTER, 
        title=utils.register_title,
        description=utils.register_description,
        meta=utils.register_meta,
        image=utils.preview )
def register() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Project Grafis! ☢️", size="9"),
            rx.text(
                "Página REGISTRO  📝",
                
            ),
          
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )