from shiny import App
from ui import app_ui
from server import server

# Haupteinstiegspunkt der Shiny-App.
# Hier werden das UI-Layout (app_ui) und die Server-Logik (server)
# zu einem App-Objekt zusammengefuehrt, das von der Shiny-Runtime ausgefuehrt werden kann.
app = App(app_ui, server)
