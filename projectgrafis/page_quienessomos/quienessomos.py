import reflex as rx

from ..navigation.routes import Routes
from ..utils import utils


rx.page( route=Routes.QUIENESSOMOS, 
        title=utils.quienessomos_title,
        description=utils.quienessomos_description,
        meta=utils.quienessomos_meta,
        image=utils.preview
        )
def quienessomos() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Project Grafis! ☢️", size="9"),
            rx.text(
                "Página quienes somos 🙈",
                
            ),
          
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )