import reflex as rx



def base_layout(*args, **kwargs) -> rx.Component:
    return rx.container(
        
        rx.fragment( 
            *args, 
            **kwargs,
        ),
        
        id='my-base-container'
    )