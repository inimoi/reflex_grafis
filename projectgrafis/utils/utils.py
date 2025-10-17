import reflex as rx


# Común a todas las páginas


def lang() -> rx.Component:
    return rx.script("document.documentElement.lang='es'")


preview ="https://i.ibb.co/7W8k0n5/grafis-logo-2024.png"

_meta = [
    {"name": "og:type", "content": "website"},
    {"name": "og:image", "content": preview},
    {"name": "twitter:card", "content": "summary_large_image"},
    {"name": "twitter:site", "content": "@mouredev"}
]

# Index

index_title = "Grafis Papelería Copistería | Inicio"
index_description = "Todo lo que necesites en temas de papelería y copistería."

index_meta = [
    {"name": "og:title", "content": index_title},
    {"name": "og:description", "content": index_description},
]
index_meta.extend(_meta)

# Contacto

contacto_title = "Grafis Papelería Copistería | Inicio"
contacto_description = "Contacta con nosotros para cualquier consulta o pedido."

contacto_meta = [
    {"name": "og:title", "content": contacto_title},
    {"name": "og:description", "content": contacto_description},
]
contacto_meta.extend(_meta)

# Quienes Somos

quienessomos_title = "Grafis Papelería Copistería | Quienes Somos"
quienessomos_description = "Conoce más sobre Grafis, nuestra historia, misión y visión."

quienessomos_meta = [
    {"name": "og:title", "content": quienessomos_title},
    {"name": "og:description", "content": quienessomos_description},
]
quienessomos_meta.extend(_meta) 

# Donde Encontrarnos

dondeencontrarnos_title = "Grafis Papelería Copistería | Dónde Encontrarnos"
dondeencontrarnos_description = "Encuentra la ubicación de Grafis y visítanos."

dondeencontrarnos_meta = [
    {"name": "og:title", "content": dondeencontrarnos_title},
    {"name": "og:description", "content": dondeencontrarnos_description},
]
dondeencontrarnos_meta.extend(_meta) 

# PAPELERIA

papeleria_title = "Grafis Papelería Copistería | Papelería"
papeleria_description = "Descubre nuestra amplia gama de productos de papelería."   
papeleria_meta = [
    {"name": "og:title", "content": papeleria_title},
    {"name": "og:description", "content": papeleria_description},
]
papeleria_meta.extend(_meta)    

# COPISTERIA    

copisteria_title = "Grafis Papelería Copistería | Copistería"
copisteria_description = "Servicios de copistería de alta calidad en Grafis."
copisteria_meta = [
    {"name": "og:title", "content": copisteria_title},
    {"name": "og:description", "content": copisteria_description},
]
copisteria_meta.extend(_meta)   



# AUTH PAGES

# login

login_title = "Grafis Papelería Copistería | Login"
login_description = "Accede a tu cuenta en Grafis." 

login_meta = [
    {"name": "og:title", "content": login_title},
    {"name": "og:description", "content": login_description},
]
login_meta.extend(_meta)

# register  

register_title = "Grafis Papelería Copistería | Registro"
register_description = "Crea una cuenta en Grafis."

register_meta = [
    {"name": "og:title", "content": register_title},
    {"name": "og:description", "content": register_description},
]
register_meta.extend(_meta)







# Date

LOCAL_TIMEZONE_SCRIPT = "Intl.DateTimeFormat().resolvedOptions().timeZone"

WEEKDAYS = {
    0: "Lunes",
    1: "Martes",
    2: "Miércoles",
    3: "Jueves",
    4: "Viernes",
    5: "Sábado",
    6: "Domingo"
}

MONTHS = {
    1: "Enero",
    2: "Febrero",
    3: "Marzo",
    4: "Abril",
    5: "Mayo",
    6: "Junio",
    7: "Julio",
    8: "Agosto",
    9: "Septiembre",
    10: "Octubre",
    11: "Noviembre",
    12: "Diciembre"
}

