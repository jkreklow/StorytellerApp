from shiny import ui

# CSS-Definitionen zur optischen Gestaltung der App.
# Hier werden Variablen fuer Farben und spezifische Klassen definiert, um ein konsistentes Design zu gewaehrleisten.
app_css = """
:root {
    --primary-turquoise: #17a2b8;
    --dark-turquoise: #138496;
    --light-turquoise: #e0f7fa;
}

.navbar-brand {
    font-weight: bold;
    color: var(--primary-turquoise) !important;
}

.wizard-header {
    display: flex;
    align-items: center;
    gap: 15px;
    padding: 10px 0;
}

.wizard-logo {
    width: 50px;
    height: 50px;
    background-color: var(--primary-turquoise);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
}

.card-header {
    background-color: var(--primary-turquoise) !important;
    color: white !important;
    font-weight: bold;
}

.btn-primary {
    background-color: var(--primary-turquoise) !important;
    border-color: var(--dark-turquoise) !important;
}

.btn-primary:hover {
    background-color: var(--dark-turquoise) !important;
}

.sidebar {
    background-color: var(--light-turquoise) !important;
}

h3 {
    color: var(--dark-turquoise);
}
"""

# Definition der Benutzeroberflaeche (UI) der App.
# ui.page_fluid erstellt ein Layout, das sich der Fensterbreite anpasst.
app_ui = ui.page_fluid(
    # Einbinden der CSS-Styles in den Header der Seite.
    ui.head_content(
        ui.tags.style(app_css)
    ),
    # Kopfzeile der App mit Logo und Titel.
    ui.div(
        {"class": "wizard-header"},
        ui.div(
            # Ein einfaches SVG-Icon, das einen Zauberer darstellt.
            ui.HTML('''
                <svg viewBox="0 0 100 100" width="50" height="50">
                    <path d="M50 10 L20 60 L80 60 Z" fill="white" stroke="#17a2b8" stroke-width="2"/>
                    <circle cx="50" cy="45" r="12" fill="#ffe0b2"/>
                    <path d="M35 55 Q50 85 65 55" fill="none" stroke="white" stroke-width="4"/>
                    <path d="M40 42 A2 2 0 1 0 44 42 A2 2 0 1 0 40 42" fill="black"/>
                    <path d="M56 42 A2 2 0 1 0 60 42 A2 2 0 1 0 56 42" fill="black"/>
                </svg>
            '''),
            {"class": "wizard-logo"}
        ),
        ui.h2("Der interaktive Geschichtenerzähler", style="color: #17a2b8; margin: 0;")
    ),
    
    # Hauptlayout mit Sidebar und Hauptinhaltsbereich.
    ui.layout_sidebar(
        # Sidebar fuer Benutzereingaben und Konfiguration.
        ui.sidebar(
            ui.h3("Willkommen!"),
            ui.markdown("""
                Bereit für ein Abenteuer? Gib unten ein Thema oder ein Setting ein und starte deine Reise.
                
                **Vorschläge:**
                * Eine verlassene Raumstation im Jahr 2150
                * Ein verzauberter Jahrmarkt um Mitternacht
                * Als Meisterdieb im historischen Venedig
            """),
            # Textbereich fuer das Setting der Geschichte.
            ui.input_text_area(
                "story_setting", 
                "Dein Story-Setting:", 
                placeholder="Worüber soll die Geschichte handeln?",
                rows=3
            ),
            # Dropdown zur Auswahl der Sprache.
            ui.input_select(
                "language",
                "Sprache des Abenteuers:",
                {"de": "Deutsch", "en": "Englisch", "fr": "Französisch", "da": "Dänisch"},
                selected="de"
            ),
            # Button zum Starten oder Zuruecksetzen des Spiels.
            ui.input_action_button("reset_game", "Neues Abenteuer starten", class_="btn-danger w-100"),
            ui.hr(),
            ui.p("Wähle eine Option aus der Liste rechts, um die Geschichte fortzusetzen."),
            ui.input_select(
                "model_choice",
                "KI-Modell wählen (Groq):",
                {
                    "llama-3.3-70b-versatile": "Llama 3.3 70B (Standard)",
                    "openai/gpt-oss-120b": "GPT OSS 120B",
                    "llama-3.1-8b-instant": "Llama 3.1 8B Instant"
                },
                selected="llama-3.3-70b-versatile"
            ),
            width=350
        ),
        # Hauptbereich zur Anzeige der Geschichte und der Optionen.
        ui.column(
            12,
            # Karte zur Anzeige des aktuellen Texts der Geschichte.
            ui.card(
                ui.card_header("Deine Geschichte"),
                ui.output_ui("story_display"),
                full_screen=True
            ),
            # Container fuer die dynamisch generierten Handlungsoptionen.
            ui.output_ui("options_container")
        )
    )
)

