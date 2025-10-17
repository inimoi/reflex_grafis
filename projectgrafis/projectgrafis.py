"""Welcome to Reflex! This file outlines the steps to create a basic app."""

from .page_index import index
from .page_contacto import contacto
from .page_quienessomos import quienessomos
from .page_dondeencontrarnos import dondeencontrarnos
from .page_papeleria import papeleria
from .page_copisteria import copisteria
from .page_auth import login, register
import reflex as rx


app = rx.App()
app.add_page(index)
app.add_page(contacto)
app.add_page(quienessomos)
app.add_page(dondeencontrarnos)
app.add_page(papeleria)
app.add_page(copisteria)
app.add_page(login)
app.add_page(register)
