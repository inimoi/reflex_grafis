import reflex as rx

from ..navigation.routes import Routes
from ..utils import utils
from ..layouts import base_layout

rx.page( route=Routes.INDEX, 
        title=utils.index_title,
        description=utils.index_description,
        meta=utils.index_meta,
        image=utils.preview
        )    
def index() -> rx.Component:
    # Welcome Page (Index)
    my_child = rx.fragment(
            rx.container(
                rx.color_mode.button(position="top-right"),
                rx.vstack(
                    rx.heading("Project Grafis! ☢️", size="9"),
                    rx.text(
                        "Página index (home) 👤",
                        
                    ),
                
                    spacing="5",
                    justify="center",
                    min_height="85vh",
                ),
            )
        )
    return base_layout(my_child)
        
    