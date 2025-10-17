import reflex as rx

from ..navigation.routes import Routes
from ..utils import utils


rx.page( route=Routes.LOGIN, 
        title=utils.login_title,
        description=utils.login_description,
        meta=utils.login_meta,
        image=utils.preview )
def login() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Project Grafis! ☢️", size="9"),
            rx.text(
                "Página LOGIN 🔐",
                
            ),
          
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )