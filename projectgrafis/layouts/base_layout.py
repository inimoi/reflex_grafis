import reflex as rx

from ..ui import navbar, footer


def base_layout(children: rx.Component) -> rx.Component:
    return rx.fragment(
            navbar(),
            rx.container(
            
                rx.fragment( 
                children,
                
                ),
                footer(),
                            
            ),
        )