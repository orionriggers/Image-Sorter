# translations.py — Testi e traduzioni IT/EN
VERSION = "1.47.10"
#
# COME AGGIUNGERE UNA NUOVA LINGUA
# 1. Aggiungi un blocco in LANG:  "xx": { "lang_name": "Nome", "app_name": "Image Sorter", ... }
# 2. Copia tutte le chiavi da "it" e traduci i valori
# 3. Aggiungi le shortcuts in SHORTCUTS["xx"] copiando la struttura da "it"
# 4. Aggiungi le voci di widget in _IT_EN solo se il testo IT non viene già
#    gestito da T() — _IT_EN serve per widget costruiti con testo hardcoded
#
# Il programma rileva automaticamente le lingue disponibili e le mostra
# nel tab Info/Lingua senza modificare image_sorter.py

# ──────────────────────────────────────────────────────────────────────────────
# STRUTTURA: ogni chiave è affiancata da IT e EN per facilità di confronto
# ──────────────────────────────────────────────────────────────────────────────

LANG = {

    # ── ITALIANO ──────────────────────────────────────────────────────────────
    "it": {
        "lang_name":        "Italiano",

        # Generali
        "close":            "Chiudi",
        "settings":         "Impostazioni",
        "browse":           "Naviga",

        # Tab impostazioni
        "tab_preset":       "  Preset  ",
        "tab_dest":         "  Destinazioni  ",
        "tab_view":         "  Visualizza  ",
        "tab_tags":         "  Tag  ",
        "tab_keys":         "  Tasti  ",
        "tab_deck":         "  Stream Deck  ",
        "tab_info":         "  Info  ",
        "tab_history":      "  Storico  ",
        # Template dinamici (usano .format(**kwargs))
        # Toolbar principale
        # Info tab e varie
        "about_tagline":    "Un programma per gestione immagini e file",
        "about_warranty":   "Questo programma non fornisce nessuna garanzia di utilizzo",
        "btn_open":         "Apri",
        "btn_open_manual":  "Apri Manuale",
        "btn_export_cfg":     "Esporta impostazioni",
        "btn_import_cfg":     "Importa impostazioni",
        "btn_export_presets": "Esporta preset",
        "btn_import_presets": "Importa preset",
        "cfg_all":            "Impostazioni",
        "cfg_presets":        "Preset",
        "cfg_export_ok":      "Esportato: {path}",
        "cfg_import_ok":      "Importato. Riavvia per applicare.",
        "cfg_import_err":     "Errore: {msg}",
        "preset_hint":      "* = preset attivo  |  colori: sidebar e Deck",
        "btn_quit":         "Esci",

        "btn_deck":         "Deck",
        "btn_sdeck":        "S-Deck",
        "btn_sidebar":      "Sidebar",
        "btn_fullscreen":   "Schermo intero",
        "btn_compare":      "Confronta",
        "btn_extend":       "Estendi",
        "btn_original":     "Originale",
        "btn_exif":         "Info EXIF",
        "btn_rating_ov":    "Flag",
        "btn_tags_win":     "Tag...",
        "btn_settings":     "Impostazioni",
        "btn_history":      "Storico",
        "btn_timeline":     "Timeline",
        "btn_browse":       "Naviga",
        "btn_play":         "Play",
        # Timeline sort
        "sort_shot":        "Scatto",
        "sort_file":        "File",
        "sort_place":       "Luogo",
        "stat_moved":       "Spostati:",


        "stat_remaining":    "Rimanenti:",
        "stat_completed":    "Completato",
        "n_selected":        "{n} selezionati",
        "hist_undo":        "Annulla",
        "hist_empty":       "Nessuna operazione registrata",

        # Header bottoni (solo chiavi nuove: le altre sono già definite sopra)

        # Navigazione

        # Browser cartelle
        "browser_dupes":        "Cerca doppioni",

        # Destinazioni preset

        # Preset tab

        # Visualizza tab

        # Tasti tab

        # Stream Deck tab

        # Info tab

        # Menu contestuale immagine

        # Ritaglio

        # Conversione formato

        # Cerca doppioni
        "dup_title":            "Cerca doppioni",

        # Analisi cartelle

        # Rinomina serie

        # Timeline / Deep Browser
        # EXIF Editor
        # Messaggi operazioni
    },

    # ── ENGLISH ───────────────────────────────────────────────────────────────
    "en": {
        "lang_name":        "English",

        # General
        "close":            "Close",
        "settings":         "Settings",
        "browse":           "Browse",

        # Settings tabs
        "tab_preset":       "  Preset  ",
        "tab_dest":         "  Destinations  ",
        "tab_view":         "  Display  ",
        "tab_tags":         "  Tags  ",
        "tab_keys":         "  Shortcuts  ",
        "tab_deck":         "  Stream Deck  ",
        "tab_info":         "  Info  ",
        "tab_history":      "  History  ",
        # Dynamic templates
        # Main toolbar
        # Info tab and misc
        "about_tagline":    "A program for image and file management",
        "about_warranty":   "This program provides no warranty of use",
        "btn_open":         "Open",
        "btn_open_manual":  "Open Manual",
        "btn_export_cfg":     "Export settings",
        "btn_import_cfg":     "Import settings",
        "btn_export_presets": "Export presets",
        "btn_import_presets": "Import presets",
        "cfg_all":            "Settings",
        "cfg_presets":        "Presets",
        "cfg_export_ok":      "Exported: {path}",
        "cfg_import_ok":      "Imported. Restart to apply.",
        "cfg_import_err":     "Error: {msg}",
        "preset_hint":      "* = active preset  |  colors: sidebar and Deck",
        "btn_quit":         "Quit",

        "btn_deck":         "Deck",
        "btn_sdeck":        "S-Deck",
        "btn_sidebar":      "Sidebar",
        "btn_fullscreen":   "Full Screen",
        "btn_compare":      "Compare",
        "btn_extend":       "Extend",
        "btn_original":     "Original",
        "btn_exif":         "EXIF Info",
        "btn_rating_ov":    "Flag",
        "btn_tags_win":     "Tags...",
        "btn_settings":     "Settings",
        "btn_history":      "History",
        "btn_timeline":     "Timeline",
        "btn_browse":       "Browser",
        "btn_play":         "Play",
        # Timeline sort
        "sort_shot":        "Shot",
        "sort_file":        "File",
        "sort_place":       "Place",
        "stat_moved":       "Moved:",


        "stat_remaining":    "Remaining:",
        "stat_completed":    "Completed",
        "n_selected":        "{n} selected",
        "hist_undo":        "Undo",
        "hist_empty":       "No operations recorded",

        # Header buttons (only new keys: the rest are already defined above)

        # Navigation

        # Folder browser
        "browser_dupes":        "Find duplicates",

        # Preset destinations

        # Preset tab

        # Display tab

        # Shortcuts tab

        # Stream Deck tab

        # Info tab

        # Image context menu

        # Crop

        # Format conversion

        # Find duplicates
        "dup_title":            "Find duplicates",

        # Disk analyzer

        # Batch rename

        # Timeline / Deep Browser
        # EXIF Editor
        # Operation messages
    },

}  # fine LANG


# ──────────────────────────────────────────────────────────────────────────────
# SHORTCUTS — sezioni di scorciatoie per il tab Tasti
# Struttura: lista di (titolo_sezione, [(tasto, descrizione), ...])
# ──────────────────────────────────────────────────────────────────────────────

SHORTCUTS = {
    "it": [
        ("Navigazione", [
            ("\u2192  /  \u2190",                  "File successivo / precedente"),
            ("Ctrl + \u2190  o  Ctrl + X",         "Annulla ultimo spostamento"),
            ("PagSu / PagGiu",                     "Preset precedente / successivo"),
            ("Tab  o  N",                          "Preset successivo"),
            ("Shift+Tab",                          "Preset precedente"),
            ("Rotella mouse",                      "Naviga file (scrolla se zoom > 1)"),
        ]),
        ("Smistamento", [
            ("1 \u2013 9 , 0",                     "Sposta nel preset attivo"),
            ("Ctrl + 1\u20139 , 0",                "Copia nel preset attivo"),
            ("CANC \u00d7 2",                      "Cestina il file"),
            ("CANC + Invio (anche tastierino)",     "Cestina (conferma alternativa)"),
        ]),
        ("Zoom e visualizzazione", [
            ("+ / \u2212",                         "Zoom in / out"),
            ("Z",                                  "Adatta al canvas (fit)"),
            ("X",                                  "Dimensione originale (1:1)"),
            ("F  o  Invio (anche tastierino)",      "Schermo intero / Player"),
            ("H",                                  "Mostra / nascondi intestazione"),
            ("I",                                  "Overlay info EXIF"),
            ("Ctrl + F",                           "Overlay valutazione (flag: stelle e colore)"),
            ("W",                                  "Modalità Confronta (anteprime precedente/successiva)"),
        ]),
        ("Pannelli e finestre", [
            ("O  o  B",                            "Browser cartelle"),
            ("S",                                  "Sidebar (inline / popup / nascosta)"),
            ("D  /  P",                            "Deck: 1 col > 2 col > N col > chiudi"),
            ("Ctrl + D",                           "S-Deck: attiva/disattiva modalità preset"),
            ("R",                                  "Impostazioni"),
            ("Ctrl + R",                           "Rinomina file corrente"),
            ("Ctrl + T",                           "Apre la finestra Tag sul file corrente"),
            ("Esc",                               "Chiudi finestra aperta / esci"),
            ("Q",                                  "Esci"),
        ]),
        ("Modifica immagine", [
            ("C",                                  "Ruota 90\u00b0 orario (Clockwise)"),
            ("A",                                  "Ruota 90\u00b0 antiorario (Anticlockwise)"),
            ("K",                                  "Ritaglia (Krop)"),
            ("\u2192 / \u2190  durante crop",      "Immagine successiva / precedente"),
            ("Invio  durante crop",               "Ritaglia prossimo"),
            ("1-9 / 0  durante crop",             "Ritaglia e sposta nel preset"),
            ("Shift + 1-9 / 0  durante crop",     "Sposta nel preset senza ritagliare"),
            ("Ctrl + Z",                           "Annulla ultimo crop"),
            ("Ctrl + X  o  Ctrl + \u2190",         "Annulla ultimo spostamento"),
        ]),
        ("Analisi cartelle", [
            ("Click spicchio",                     "Naviga nella cartella"),
            ("Doppio click spicchio",              "Apre nel browser Image Sorter"),
            ("Tasto destro spicchio",              "Menu: naviga / file manager / browser"),
            ("Slider Livelli (1\u20136)",          "Profondità corone visualizzate"),
            ("Click riga \u25b2 Su",               "Sale di livello nell'albero"),
        ]),
        ("PDF multipagina", [
            ("\u2191 / \u2193",                    "Pagina precedente / successiva"),
            ("Slider barra",                       "Salta a pagina specifica"),
            ("M",                                  "Mostra/nascondi miniature pagine"),
        ]),
        ("Browser cartelle (Naviga)", [
            ("Ctrl + N",                           "Crea nuova sottocartella nella cartella aperta"),
            ("Ctrl + A",                           "Seleziona tutti i file"),
            ("Ctrl + C / X / V",                   "Copia / Taglia / Incolla"),
            ("Canc, poi Canc o Invio",             "Cestina file selezionati (conferma col secondo tasto)"),
            ("Ctrl + Canc",                       "Cestina il file prima di quello selezionato"),
            ("\u2191\u2193\u2190\u2192",                   "Sposta la selezione fra le anteprime"),
            ("\u2191\u2193\u2190\u2192  dopo clic nell'albero", "Cartella precedente/successiva (\u2190 \u2192 chiude/apre)"),
            ("Click singolo",                      "Seleziona file o cartella"),
            ("Ctrl + click",                       "Aggiunge/rimuove dalla selezione"),
            ("Shift + click",                      "Seleziona range contiguo"),
            ("Shift + \u2191\u2193\u2190\u2192",  "Estende selezione con frecce"),
            ("Doppio click",                       "Apri file / naviga cartella"),
            ("Tasto destro",                       "Menu: rinomina, copia, taglia, cestina, converti, ripristina"),
            ("A-Z / Z-A",                          "Ordine alfabetico diretto/inverso"),
            ("Spunta Albero",                      "Mostra/nasconde pannello albero cartelle"),
            ("Tasti 1-9 (con selezione attiva)",  "Sposta file selezionati nel preset corrispondente"),
            ("Tasto destro (file nello storico)", "Mostra voce Ripristina se operazione recente"),
        ]),
        ("Timeline", [
            ("T",                                  "Apre la timeline dalla finestra principale"),
            ("+ Cartella",                         "Aggiunge cartella sorgente"),
            ("Slider Profondita (0-5)",            "0=illimitata, 1=solo cartella corrente"),
            ("1-9 / 9-1",                          "Ordine crescente/decrescente"),
            ("Bottone 1x / 2x",                    "Dimensione anteprime normale / doppia"),
            ("Bottone Deck",                       "Apre/chiude il Deck dalla Timeline"),
            ("Bordo rosso",                        "Scansione include cartelle private"),
            ("↑↓←→",           "Sposta la selezione tra le anteprime"),
            ("Shift+↑↓←→",     "Estende la selezione"),
            ("Ctrl+click",                         "Selezione multipla"),
            ("Doppio click",                       "Apre nel visualizzatore principale"),
            ("Tasto destro",                       "Menu: apri, rinomina, ruota, EXIF, mappa, cestina, ripristina"),
            ("Mappa GPS",                          "Apre mappa interattiva nel browser"),
            ("Barra preset (selezione attiva)",   "Sposta tutti i file selezionati"),
            ("Ctrl+Z",                             "Annulla ultimo spostamento (singolo o batch)"),
        ]),
        ("Cartelle private", [
            ("Impostazioni > Info > Privacy",      "Apre il gestore cartelle private"),
            ("Drag & drop sulla lista",            "Aggiunge cartella alla lista privata"),
            ("+ Aggiungi cartella",                "Browser HUD per aggiungere cartella"),
            ("Cartella in rosso nel browser",      "Cartella privata non ancora sbloccata"),
            ("Click su cartella rossa",            "Chiede conferma sblocco per la sessione"),
            ("Rimuovi selezionata",                "Rimuove dalla lista privata"),
            ("Svuota lista",                       "Cancella tutte le cartelle private"),
            ("Sblocca tutto per questa sessione",  "Sblocca tutte le cartelle per la sessione"),
        ]),
        ("Drag & Drop sul tastierino", [
            ("Trascina cartella su tasto",         "Imposta la cartella come destinazione del tasto"),
            ("Trascina su tasto occupato",         "Chiede conferma prima di sovrascrivere"),
            ("Richiede: pip install tkinterdnd2",  "Installare una volta sola"),
        ]),
        ("Privacy e indicatori visivi", [
            ("Bordo rosso (viewer)",              "File corrente in cartella privata"),
            ("Bordo rosso (Browser)",             "Cartella corrente segnata privacy"),
            ("Bordo rosso (Timeline)",            "Almeno una cartella scansionata segnata privacy"),
            ("Cartelle rosse in Browser",         "Cartella privata o sottocartella di cartella privata"),
        ]),
        ("Storico e ripristino", [
            ("Impostazioni > Storico",             "Visualizza storico operazioni (ultimi 200)"),
            ("Annulla (riga storico)",             "Ripristina la singola operazione"),
            ("Seleziona + Annulla selezionati",   "Ripristina più operazioni in un colpo"),
            ("Tasto destro > Ripristina",         "Compare se il file ha operazioni negli ultimi 10 giorni"),
            ("Ctrl+Z",                             "Annulla ultima operazione (viewer/browser/timeline)"),
            ("Backup crop",                        "Impostazioni > Storico: percorso e limite MB configurabili"),
            ("Pulisci elenco",                     "Svuota lo storico operazioni"),
            ("Elimina backup",                     "Elimina tutti i backup crop salvati"),
        ]),
        ("Modifica EXIF", [
            ("I",                                  "Overlay info EXIF sull'immagine"),
            ("Tasto destro > Info EXIF",           "Popup info EXIF (anche dal browser)"),
            ("Tasto destro > Modifica EXIF...",    "Apre il dialog (anche su selezione multipla)"),
            ("Ora corrente",                       "Imposta la data scatto all'ora attuale"),
            ("Applica a tutti",                    "Scrive i dati su tutti i file selezionati"),
            ("Invio",                              "Salva le modifiche"),
        ]),
    ],
    "en": [
        ("Navigation", [
            ("\u2192  /  \u2190",                  "Next / previous file"),
            ("Ctrl + \u2190  or  Ctrl + X",        "Undo last move"),
            ("PgUp / PgDn",                        "Previous / next preset"),
            ("Tab  or  N",                         "Next preset"),
            ("Shift+Tab",                          "Previous preset"),
            ("Mouse wheel",                        "Navigate files (scroll if zoom > 1)"),
        ]),
        ("Sorting", [
            ("1 \u2013 9 , 0",                     "Move to active preset"),
            ("Ctrl + 1\u20139 , 0",                "Copy to active preset"),
            ("DEL \u00d7 2",                       "Move to trash"),
            ("DEL + Enter (also numpad)",           "Trash (alternative confirm)"),
        ]),
        ("Zoom & display", [
            ("+ / \u2212",                         "Zoom in / out"),
            ("Z",                                  "Fit to canvas"),
            ("X",                                  "Original size (1:1)"),
            ("F  or  Enter (also numpad)",         "Fullscreen / Player"),
            ("H",                                  "Show / hide header"),
            ("I",                                  "EXIF info overlay"),
            ("Ctrl + F",                           "Rating overlay (flag: stars and color)"),
            ("W",                                  "Compare mode (previous/next preview)"),
        ]),
        ("Panels & windows", [
            ("O  or  B",                           "Folder browser"),
            ("S",                                  "Sidebar (inline / popup / hidden)"),
            ("D  /  P",                            "Deck: 1 col > 2 col > N col > close"),
            ("Ctrl + D",                           "S-Deck: toggle preset mode"),
            ("R",                                  "Settings"),
            ("Ctrl + R",                           "Rename current file"),
            ("Ctrl + T",                           "Open Tag window for current file"),
            ("Esc",                                "Close open window / quit"),
            ("Q",                                  "Quit"),
        ]),
        ("Image editing", [
            ("C",                                  "Rotate 90\u00b0 clockwise"),
            ("A",                                  "Rotate 90\u00b0 anticlockwise"),
            ("K",                                  "Crop"),
            ("\u2192 / \u2190  during crop",       "Next / previous image"),
            ("Enter  during crop",                "Crop next"),
            ("1-9 / 0  during crop",              "Crop and move to preset"),
            ("Shift + 1-9 / 0  during crop",      "Move to preset without cropping"),
            ("Ctrl + Z",                           "Undo last crop"),
            ("Ctrl + X  or  Ctrl + \u2190",        "Undo last move"),
        ]),
        ("Disk analyzer", [
            ("Click on slice",                     "Navigate into folder"),
            ("Double click on slice",              "Open in Image Sorter browser"),
            ("Right click on slice",               "Menu: navigate / file manager / browser"),
            ("Levels slider (1\u20136)",           "Number of rings displayed"),
            ("Click \u25b2 Up row",                "Go up one level in tree"),
        ]),
        ("Multi-page PDF", [
            ("\u2191 / \u2193",                    "Previous / next page"),
            ("Bar slider",                         "Jump to specific page"),
            ("M",                                  "Show/hide page thumbnails"),
        ]),
        ("Folder browser (Navigate)", [
            ("Ctrl + N",                           "Create new subfolder in the open folder"),
            ("Ctrl + A",                           "Select all files"),
            ("Ctrl + C / X / V",                   "Copy / Cut / Paste"),
            ("Delete, then Delete or Enter",       "Trash selected files (confirm with the second key)"),
            ("Ctrl + Delete",                     "Trash the file before the selected one"),
            ("\u2191\u2193\u2190\u2192",                   "Move selection between thumbnails"),
            ("\u2191\u2193\u2190\u2192  after clicking the tree", "Previous/next folder (\u2190 \u2192 collapse/expand)"),
            ("Single click",                       "Select file or folder"),
            ("Ctrl + click",                       "Add/remove from selection"),
            ("Shift + click",                      "Select contiguous range"),
            ("Shift + \u2191\u2193\u2190\u2192",  "Extend selection with arrows"),
            ("Double click",                       "Open file / navigate folder"),
            ("Right click",                        "Menu: rename, copy, cut, trash, convert, restore"),
            ("A-Z / Z-A",                          "Alphabetical order direct/reverse"),
            ("Tree checkbox",                      "Show/hide folder tree panel"),
            ("Keys 1-9 (with active selection)",  "Move selected files to corresponding preset"),
            ("Right click (file in history)",     "Shows Restore option if recent operation found"),
        ]),
        ("Timeline", [
            ("T",                                  "Open timeline from main window"),
            ("+ Folder",                           "Add source folder"),
            ("Depth slider (0-5)",                 "0=unlimited, 1=current folder only"),
            ("1-9 / 9-1",                          "Ascending/descending order"),
            ("1x / 2x button",                     "Normal / double thumbnail size"),
            ("Deck button",                        "Open/close Deck from Timeline"),
            ("Red border",                         "Scan includes private folders"),
            ("↑↓←→",           "Move selection between thumbnails"),
            ("Shift+↑↓←→",     "Extend selection"),
            ("Ctrl+click",                         "Multi-selection"),
            ("Double click",                       "Open in main viewer"),
            ("Right click",                        "Menu: open, rename, rotate, EXIF, map, trash, restore"),
            ("GPS Map",                            "Open interactive map in browser"),
            ("Preset bar (active selection)",     "Move all selected files"),
            ("Ctrl+Z",                             "Undo last move (single or batch)"),
        ]),
        ("Private folders", [
            ("Settings > Info > Privacy",          "Opens private folder manager"),
            ("Drag & drop onto list",              "Adds folder to private list"),
            ("+ Add folder",                       "HUD browser to add folder"),
            ("Red folder in browser",              "Private folder not yet unlocked"),
            ("Click on red folder",                "Asks unlock confirmation for session"),
            ("Remove selected",                    "Removes from private list"),
            ("Clear list",                         "Clears all private folders"),
            ("Unlock all for this session",        "Unlocks all folders for the session"),
        ]),
        ("Drag & Drop on keypad", [
            ("Drag folder onto key",               "Sets folder as key destination"),
            ("Drag onto occupied key",             "Asks confirmation before overwriting"),
            ("Requires: pip install tkinterdnd2",  "Install once"),
        ]),
        ("Privacy & visual indicators", [
            ("Red border (viewer)",               "Current file is in a private folder"),
            ("Red border (Browser)",              "Current folder is marked private"),
            ("Red border (Timeline)",             "At least one scanned folder is marked private"),
            ("Red folders in Browser",            "Private folder or subfolder of private folder"),
        ]),
        ("History & restore", [
            ("Settings > History",                 "View operation history (last 200)"),
            ("Undo (history row)",                "Restores the single operation"),
            ("Select + Undo selected",            "Restore multiple operations at once"),
            ("Right click > Restore",             "Appears if file has operations in last 10 days"),
            ("Ctrl+Z",                             "Undo last operation (viewer/browser/timeline)"),
            ("Crop backup",                        "Settings > History: path and MB limit configurable"),
            ("Clear list",                         "Clears the operation history"),
            ("Delete backups",                     "Deletes all saved crop backups"),
        ]),
        ("EXIF editor", [
            ("I",                                  "EXIF info overlay on the image"),
            ("Right click > EXIF info",            "EXIF info popup (also from the browser)"),
            ("Right click > Edit EXIF...",         "Opens dialog (also on multiple selection)"),
            ("Current time",                       "Set shot date to current time"),
            ("Apply to all",                       "Write data to all selected files"),
            ("Enter",                              "Save changes"),
        ]),
    ],
}  # fine SHORTCUTS


# ──────────────────────────────────────────────────────────────────────────────
# _IT_EN — dizionario per traduzione widget hardcoded (IT → lingua attiva)
# Usato da _translate_widgets() in image_sorter.py
# Aggiungere qui le voci non ancora gestite da T()
# ──────────────────────────────────────────────────────────────────────────────

_IT_EN = {
    # Header
    "Apri": "Open",
    "Originale": "Original",
    "Estendi": "Fit",
    "Min.": "Thumbs",
    "CANC": "DEL",
    "Impostazioni": "Settings",
    "Info EXIF": "EXIF Info",
    "Info EXIF  [I]": "EXIF Info  [I]",
    "Info EXIF  (primo file)": "EXIF Info  (first file)",
    "Tastierino": "Keypad",
    "Browser": "Browser",
    "Schermo intero": "Fullscreen",
    "Intestaz.": "Header",
    "Esci": "Quit",
    # Navigazione
    "< INDIETRO": "< BACK",
    "SALTA >": "SKIP >",
    "Salta >": "Skip >",
    "< Indietro": "< Back",
    # Browser
    "Browser cartelle": "Folder browser",
    "Apri come sorgente": "Open as source",
    "File manager": "File manager",
    "Cerca doppioni": "Find duplicates",
    "Analisi cartelle": "Disk analyzer",
    "  Analisi cartelle": "  Disk analyzer",
    "  Analisi cartelle  ": "  Disk analyzer  ",
    "Nuova cartella": "New folder",
    "Cestina selezionati": "Trash selected",
    "Deseleziona tutto": "Deselect all",
    "Rinomina serie": "Batch rename",
    "Imposta come sorgente": "Set as source",
    "Apri in Timeline": "Open in Timeline",
    "Nuova sottocartella...": "New subfolder...",
    "Analizza spazio occupato": "Analyse disk usage",
    "Proprieta cartella": "Folder properties",
    "File gia' esistente": "File already exists",
    "Salta": "Skip",
    "Cerca": "Search",
    "Nessun risultato per la ricerca": "No search results",
    "Scrivi cosa cercare nel campo Filtro.": "Type what to search in the Filter field.",
    "GPS  -  clic: copia posizione   |   destro: mappa": "GPS  -  click: copy location   |   right: map",
    "GPS: clic per copiare la posizione": "GPS: click to copy location",
    "Mostra su mappa": "Show on map",
    "Filtro:": "Filter:",
    "Nessun risultato per il filtro": "No match for the filter",
    "Inserisci posizione GPS...": "Enter GPS location...",
    "Coordinate non riconosciute.": "Coordinates not recognised.",
    "Copia posizione GPS": "Copy GPS location",
    "Incolla posizione GPS": "Paste GPS location",
    "Posizione GPS": "GPS location",
    "Posizione copiata negli appunti": "Location copied to clipboard",
    "Posizione GPS assegnata": "GPS location assigned",
    "Ripristina posizione precedente": "Restore previous location",
    "Assegna posizione": "Assign location",
    "Oggi non chiedere piu'": "Don't ask again today",
    "Lascia li'": "Leave them",
    "Modello personalizzato": "Custom template",
    "Modello:": "Template:",
    "Rinominati in serie": "Batch renamed",
    "Ripristina nomi (era stato rinominato)": "Restore names (was renamed)",
    "Ripristina nome originale": "Restore original name",
    "nome originale": "original name",
    "numero progressivo": "sequence number",
    "data di scatto": "shot date",
    "ora di scatto": "shot time",
    "marca fotocamera": "camera make",
    "modello fotocamera": "camera model",
    "tempo di posa": "exposure time",
    "larghezza px": "width px",
    "altezza px": "height px",
    "nome cartella": "folder name",
    "Rinomina serie...": "Batch rename...",
    "Converti": "Convert",
    "Assegna": "Assign",
    "Lista": "List",
    "Ordina:": "Sort:",
    "| Ordina:": "| Sort:",
    " | Ordina:": " | Sort:",
    "Anteprime:": "Previews:",
    "Anteprima": "Preview",
    "Avanti >": "Forward >",
    "+ Nuova cartella": "+ New folder",
    "Vista": "View",
    "Nascoste": "Hidden",
    "Vai \u2192": "Go \u2192",
    "Vai a:": "Go to:",
    "clic=seleziona | dbl-clic=apri | Ctrl+A=tutti": "click=select | dbl-click=open | Ctrl+A=all",
    "  clic=seleziona | dbl-clic=apri | Ctrl+A=tutti": "  click=select | dbl-click=open | Ctrl+A=all",
    "Cartella selezionata — usa i tasti 1-9 o il deck per spostarla":
        "Folder selected \u2014 use keys 1-9 or deck to move it",
    "Cartella selezionata — usa 1-9 o deck": "Folder selected \u2014 use 1-9 or deck",
    "Cartella vuota": "Empty folder",
    "Accesso rapido": "Quick access",
    "Copia percorso": "Copy path",
    "Copia": "Copy",
    "Taglia": "Cut",
    "Incolla": "Paste",
    "Rinomina": "Rename",
    "Cestina": "Trash",
    # Selezione
    "selezionati": "selected",
    "+ Aggiungi cartella": "+ Add folder",
    # Settings tab labels (per _translate_widgets su Notebook)
    "  Preset  ": "  Preset  ",
    "  Destinazioni  ": "  Destinations  ",
    "  Visualizza  ": "  Display  ",
    "  Tasti  ": "  Shortcuts  ",
    "  Stream Deck  ": "  Stream Deck  ",
    "  Lingua  ": "  Language  ",
    "  Info  ": "  Info  ",
    "Chiudi": "Close",
    "Salva": "Save",
    "Annulla": "Cancel",
    "Applica": "Apply",
    "  Applica  ": "  Apply  ",
    "APPLICA": "APPLY",
    "Conferma": "Confirm",
    # Preset tab
    "+ Nuovo": "+ New",
    "+ nuovo": "+ new",
    "Duplica": "Duplicate",
    "Elimina preset": "Delete preset",
    "Nome preset:": "Preset name:",
    "Modalità attuale:": "Current mode:",
    "Colonne:": "Columns:",
    "USA QUESTO PRESET": "USE THIS PRESET",
    "  USA QUESTO PRESET  ": "  USE THIS PRESET  ",
    "Usa questo preset": "Use this preset",
    "PRESET ATTIVO": "ACTIVE PRESET",
    "Fissa": "Fixed",
    "Finestra": "Window",
    "Popup": "Popup",
    # Destinazioni
    "Etichetta:": "Label:",
    "Percorso:": "Path:",
    "Percorso destinazione:": "Destination path:",
    "Sfoglia": "Browse",
    "Scegli cartella": "Choose folder",
    "Scegli cartella di destinazione": "Choose destination folder",
    "Svuota tasto": "Clear key",
    "AUTO": "AUTO",
    "nome + percorso per tasto  |  AUTO = ~/Immagini/Smistati/  |  ... = percorso libero":
        "label + path per key  |  AUTO = ~/Pictures/Sorted/  |  ... = custom path",
    # Visualizza tab
    "Tipi di file da visualizzare": "File types to display",
    "Immagini": "Images",
    "Video": "Videos",
    "File senza estensione": "Files without extension",
    "rilevati automaticamente via magic bytes": "detected automatically via magic bytes",
    "Estensioni aggiuntive (separate da virgola):": "Additional extensions (comma separated):",
    "Estensioni aggiuntive da includere (separate da virgola):": "Additional extensions (comma separated):",
    "Es: .heic, .arw, .cr2, .dng": "E.g: .heic, .arw, .cr2, .dng",
    "Es: gimp, inkscape, darktable, shotwell": "E.g: gimp, inkscape, darktable, shotwell",
    "  (fallback: data modifica file)": "  (fallback: file modification date)",
    # Tasti tab
    "Scorciatoie da tastiera": "Keyboard shortcuts",
    "Navigazione": "Navigation",
    "Smistamento": "Sorting",
    "Zoom e visualizzazione": "Zoom & display",
    "Pannelli e finestre": "Panels & windows",
    "Modifica immagine": "Image editing",
    "PDF multipagina": "Multi-page PDF",
    "Analisi cartelle (finestra separata)": "Disk analyzer (separate window)",
    # Stream Deck tab
    "Riavvia StreamController alla chiusura": "Restart StreamController on close",
    "Azione:": "Action:",
    "Parametro:": "Parameter:",
    "Programma:": "Program:",
    "Immagine tasto:": "Key image:",
    "Luminosità:": "Brightness:",
    "Clicca un tasto qui sopra per configurarlo": "Click a key above to configure it",
    "Clicca un tasto qui sopra": "Click a key above",
    "(nessun parametro richiesto)": "(no parameter required)",
    "Salva tasto": "Save key",
    "Svuota": "Clear",
    # Info tab
    "Lingua / Language": "Language / Lingua",
    "Riavvia il programma per applicare la lingua.": "Restart the program to apply the language.",
    "un programma per gestire immagini e file": "a program for managing images and files",
    # Crop
    "Sovrascrivi originale": "Overwrite original",
    "Salva con nuovo nome": "Save with new name",
    "Salva e sposta": "Save and move",
    "Ritaglia prossimo": "Crop next",
    "Click: colonna attiva (tastiera e Deck fisico)": "Click: active column (keyboard and physical Deck)",
    "Trascina: sposta la colonna": "Drag: move the column",
    "Tasto destro: rinomina il preset": "Right-click: rename the preset",
    "(nessuna destinazione)": "(no destination)",
    "Tasto preset = ritaglia e sposta": "Preset key = crop and move",
    "Shift + tasto preset = sposta senza ritagliare": "Shift + preset key = move without cropping",
    "Ritaglia e avanza": "Crop and advance",
    "Successiva": "Next",
    "Ritaglia": "Crop",
    "Magnete": "Magnet",
    "Trova foto": "Find photo",
    "Selezione auto": "Auto select",
    "Nessuna foto riconosciuta": "No photo detected",
    "✂ Ritaglia": "✂ Crop",
    "Come vuoi salvare l'immagine ritagliata?": "How to save the cropped image?",
    # Menu contestuale immagine
    "Ruota 90\u00b0 orario  [C]": "Rotate 90\u00b0 CW  [C]",
    "Ruota 90\u00b0 antiorario  [A]": "Rotate 90\u00b0 CCW  [A]",
    "Converti in JPG": "Convert to JPG",
    "Converti in GIF": "Convert to GIF",
    "Modifica con...": "Edit with...",
    "Apri cartella": "Open folder",
    "Elimina": "Delete",
    "Elimina direttamente (senza conferma) per questa sessione":
        "Delete directly (no confirmation) for this session",
    "Rinomina...": "Rename...",
    # Conversione
    "Conversione multipla": "Batch conversion",
    "JPG  (massima compatibilità)": "JPG  (maximum compatibility)",
    "GIF  (animazioni, colori limitati)": "GIF  (animations, limited colours)",
    # Cerca doppioni
    "Avvia scansione SHA256": "Start SHA256 scan",
    "Avvia scansione rapida": "Start quick scan",
    "Confronta A vs B": "Compare A vs B",
    "Stop": "Stop",
    "Cestina selezionati ({n})": "Trash selected ({n})",
    "Cestinati {n} file.": "{n} file(s) trashed.",
    "Cartella {lbl}:": "Folder {lbl}:",
    "{done} file cestinati": "{done} file(s) trashed",
    "Nessun duplicato trovato ({total} file scansionati).": "No duplicates found ({total} files scanned).",
    "{n} coppie trovate": "{n} pairs found",
    "{n} coppie duplicate su {total} file scansionati.": "{n} duplicate pairs out of {total} files scanned.",
    "{n_groups} gruppi  —  {n_dupes} file duplicati": "{n_groups} groups  —  {n_dupes} duplicate files",
    "Rinomina {n} file selezionati": "Rename {n} selected files",
    "Errore: {msg}": "Error: {msg}",
    "{n} file selezionati — converti in:": "{n} files selected — convert to:",
    "Estensione errata: {ext}": "Wrong extension: {ext}",
    "Errore imprevisto. Log salvato in:\n{path}": "Unexpected error. Log saved in:\n{path}",
    "(nessuna)": "(none)",
    "Proporzioni:": "Aspect ratio:",
    "Ord:": "Sort:",
    "Prof:": "Depth:",
    "Pronto.": "Ready.",
    "Nuovo nome:": "New name:",
    "Cestina selezionati (0)": "Trash selected (0)",
    "Confronta A vs B — mostra i file presenti in entrambe le cartelle:": "Compare A vs B — show files in both folders:",
    "Confronto...": "Comparing...",
    "Sub": "Sub",
    "Scansione...": "Scanning...",
    "Scansione ricorsiva": "Recursive scan",
    "Sottocartelle": "Subfolders",
    "Cestina tutti i duplicati (mantieni 1)": "Trash all duplicates (keep 1)",
    "Cestina tutti i duplicati di B (mantieni A)": "Trash all B duplicates (keep A)",
    "  Contenuto (SHA256)  ": "  Content (SHA256)  ",
    "  Rapida (nome+dim)   ": "  Quick (name+size) ",
    "  Confronta A vs B    ": "  Compare A vs B    ",
    "Cartelle da analizzare (confronto esatto SHA256):": "Folders to scan (exact SHA256 match):",
    "Cartelle da analizzare (confronto nome + dimensione):": "Folders to scan (name + size match):",
    "Ordina: Dimensione": "Sort: Size",
    "Ordina: Cartella": "Sort: Folder",
    "Ordina: Nome file": "Sort: File name",
    "Dimensione": "Size",
    "Cartella": "Folder",
    "Nome file": "File name",
    "Ignora": "Ignore",
    "Nessun duplicato.": "No duplicates.",
    # Riepilogo cartelle (doppioni)
    "Riepilogo cartelle": "Folder summary",
    "Riepilogo doppioni per cartella": "Duplicate summary by folder",
    "Spazio recuperabile": "Recoverable space",
    "Gruppi": "Groups",
    "Per cartella": "By folder",
    "Cartelle con contenuto quasi identico": "Folders with nearly identical content",
    "Cartelle interamente duplicate": "Fully duplicated folders",
    "Cartelle con lo stesso nome in punti diversi": "Folders with the same name in different places",
    "Mostra in file manager": "Show in file manager",
    # "Apri in Image Sorter" già registrata sopra (DiskAnalyzer)
    "Filtra risultati su questa cartella": "Filter results to this folder",
    "Mostra tutti": "Show all",
    "Prossimo": "Next",
    "Copia tutto": "Copy all",
    "Copiato": "Copied",
    "Nessun dato disponibile.": "No data available.",
    "{n_folders} cartelle coinvolte  —  {n_files} file duplicati recuperabili  —  {size} recuperabili in totale":
        "{n_folders} folders involved  —  {n_files} recoverable duplicate files  —  {size} recoverable in total",
    "(gran parte del contenuto di una cartella si ritrova anche nell'altra — la riga in grassetto è la radice del confronto, sotto i singoli file in comune)":
        "(most of one folder's content is also found in the other — the bold line is the root of the comparison, with the individual shared files below it)",
    '"{b}"  —  {n} file in comune su {base} ({pct:.0f}%)':
        '"{b}"  —  {n} shared files out of {base} ({pct:.0f}%)',
    "(ogni file al loro interno è già copia di un originale altrove: si possono cancellare per intero)":
        "(every file inside is already a copy of an original elsewhere: safe to delete entirely)",
    "→ originali in:": "→ originals in:",
    "(nome identico, contenuto non necessariamente confrontato: un segnale in più da verificare a occhio — clic sul nome per aprire/chiudere l'elenco delle cartelle)":
        "(identical name, content not necessarily compared: an extra signal worth checking by eye — click the name to open/close the folder list)",
    '+ "{name}"  —  trovata in {n} punti diversi:': '+ "{name}"  —  found in {n} different places:',
    'Filtro attivo: "{folder}"': 'Active filter: "{folder}"',
    "Tieni questa cartella, cestina le altre del gruppo": "Keep this folder, trash the others in the group",
    "Gruppo di {n} cartelle quasi identiche:": "Group of {n} nearly identical folders:",
    "Nessuna selezione": "No selection",
    "Trascina il mouse (o Maiusc+clic) per selezionare una o più righe di cartella, poi riprova.":
        "Drag the mouse (or Shift+click) to select one or more folder rows, then try again.",
    "Nessuna cartella": "No folder",
    "La selezione non contiene righe di cartella cestinabili.":
        "The selection doesn't contain any folder rows that can be trashed.",
    # Disk analyzer
    "Analizza": "Analyze",
    "Livelli:": "Levels:",
    "Apri nel browser": "Open in browser",
    "(radice)": "(root)",
    "Nome": "Name",
    "Dim.": "Size",
    "File": "Files",
    # Rinomina serie
    "Anteprima (primi 5 file):": "Preview (first 5 files):",
    "Nome file:": "File name:",
    "Formato:": "Format:",
    "Metodo:": "Method:",
    "Criteri:": "Criteria:",
    # Timeline / Deep browser
    "Visualizzazione profonda":"Deep view",
    "  Visualiz. profonda  ":"  Deep view  ",
    "Scansiona":"Scan",
    "Profondita:":"Depth:",
    "Illimitata":"Unlimited",
    "1 livello":"1 level",
    "2 livelli":"2 levels",
    "3 livelli":"3 levels",
    "4 livelli":"4 levels",
    "5 livelli":"5 levels",
    "Mappa GPS":"GPS Map",
    "Naviga":"Navigate",
    "Tutti i file":"All files",
    "  Anno":"  Year",
    "  Luogo":"  Place",
    "Griglia":"Grid",
    "Data scatto":"Shot date",
    "Data file":"File date",
    "Posizione":"Location",
    "+ Cartella":"+ Folder",
    "Scansione completata.":"Scan complete.",
    "Scansione interrotta.":"Scan interrupted.",
    "Nessuna immagine con dati GPS trovata.":"No images with GPS data found.",
    # EXIF Editor
    "Modifica EXIF...":"Edit EXIF...",
    "Modifica EXIF":"Edit EXIF",
    "Data scatto:":"Shot date:",
    "GPS latitudine:":"GPS latitude:",
    "GPS longitudine:":"GPS longitude:",
    "Autore:":"Author:",
    "Ora corrente":"Current time",
    "Applica le modifiche a tutti i file selezionati":"Apply changes to all selected files",
    "Salva e vai al successivo":"Save and go to next",
    "< Prec":"< Prev",
    "Succ >":"Next >",
    # Cartelle private
    "Cartelle private":"Private folders",
    "Privato":"Private",
    "Privacy":"Privacy",
    "Cartella privata":"Private folder",
    "Sblocca per questa sessione?":"Unlock for this session?",
    "Sblocca":"Unlock",
    "Sbloccata":"Unlocked",
    "Svuota lista":"Clear list",
    "Rimuovi selezionata":"Remove selected",
    "Scegli cartella privata":"Choose private folder",
    "cartelle private":"private folders",
    "sbloccate questa sessione":"unlocked this session",
    # Dialog HUD
    "Sovrascrivi destinazione?":"Overwrite destination?",
    "Sovrascrivi":"Overwrite",
    "Seleziona":"Select",
    "Scegli cartella destinazione":"Choose destination folder",
    "Scegli immagine tasto":"Choose key image",
    "Scegli programma":"Choose program",
    "Scegli cartella da esplorare":"Choose folder to explore",
    "Scegli cartella da analizzare":"Choose folder to analyze",
    "  Su":"  Up",
    "Su":"Up",
    # DnD tastierino
    "Il tasto":"Key",
    "Sostituire con:":"Replace with:",
    # browse_file_hud
    "Scegli file":"Choose file",
    "Analizza cartella":"Disk analyzer",
    # AVIF
    ".avif":".avif",
    # Sblocca privacy
    "Sblocca tutto per questa sessione":"Unlock all for this session",
    "Tutte le cartelle sbloccate per questa sessione.":"All folders unlocked for this session.",
    # Timeline
    "Recenti":"Recent",
    "Vecchie":"Older",
    "Recenti prima":"Recent first",
    "Vecchie prima":"Older first",
    # Messaggi
    "Nessuna cartella aperta": "No folder open",
    "  Nessuna cartella aperta": "  No folder open",
    "Nessuna immagine trovata\nin questa cartella.": "No images found\nin this folder.",
    "Cartella non trovata.": "Folder not found.",
    "File già esistente.": "File already exists.",
    "Nome non valido.": "Invalid name.",
    "Nome già esistente.": "Name already exists.",
    "Ultima usata:": "Last used:",
    "Ricorda dimensioni": "Remember size",
    "Ricorda per le prossime volte": "Remember for next time",
    "Inserisci data EXIF": "Enter EXIF date",
    # Aggiunte audit completo v1.29.0 — stringhe statiche prive di
    # traduzione trovate confrontando tutti i text="..." del programma
    # col dizionario _IT_EN
    "  (0-255 per R,G,B)": "  (0-255 for R,G,B)",
    "  APPLICA  ": "  APPLY  ",
    "  Anteprima": "  Preview",
    "  Formato:": "  Format:",
    "  Nuova cartella": "  New folder",
    "  Preset:": "  Preset:",
    "  Salva tasto  ": "  Save key  ",
    "  Seleziona": "  Select",
    "+ Pag.": "+ Page",
    "Albero": "Tree",
    "Annulla selezionati": "Undo selected",
    "Apri in Image Sorter": "Open in Image Sorter",
    "Apri nel file manager": "Open in file manager",
    "Backup crop:": "Crop backup:",
    "Benvenuto in Image Sorter\n\n": "Welcome to Image Sorter\n\n",
    "Cartella:": "Folder:",
    "Cartelle:": "Folders:",
    "Cestino temporaneo:": "Temporary trash:",
    "Chiedi di svuotare a fine sessione": "Ask to empty at end of session",
    "Colonne (3+):": "Columns (3+):",
    "Colore (R,G,B):": "Color (R,G,B):",
    "Deck": "Deck",
    "Default": "Default",
    "Deseleziona": "Deselect",
    "Elimina backup": "Delete backup",
    "Elimina destinazione": "Delete destination",
    "Es: ": "E.g.: ",
    "Già esistente.": "Already exists.",
    "Inserisci un percorso.": "Enter a path.",
    "Le cartelle qui elencate richiedono conferma prima di essere":
        "Folders listed here require confirmation before being",
    "Le impostazioni vengono applicate al prossimo caricamento cartella.":
        "Settings are applied on the next folder load.",
    "Limite (MB):": "Limit (MB):",
    "Modalita:": "Mode:",
    "Nessuna destinazione configurata.\nVuoi impostarla ora?":
        "No destination configured.\nDo you want to set it now?",
    "Nome file  |  Dimensione  |  Data modifica  |  Risoluzione":
        "File name  |  Size  |  Modified date  |  Resolution",
    "Nome:": "Name:",
    "Nuovo nome cartella:": "New folder name:",
    "OK": "OK",
    "Nessuna immagine precedente da cestinare": "No previous image to trash",
    "Seleziona un solo file per cestinare il precedente":
        "Select a single file to trash the previous one",
    "Premi CANC di nuovo  (o Invio)  \u2192  Cestino":
        "Press DEL again  (or Enter)  \u2192 Trash",
    "Preset:": "Preset:",
    "Pulisci elenco": "Clear list",
    "Scegli questa cartella": "Choose this folder",
    "Seleziona tutto": "Select all",
    "Sidebar": "Sidebar",
    "Sorgente": "Source",
    "Timeline": "Timeline",
    "Trascina una cartella sulla lista per aggiungerla.":
        "Drag a folder onto the list to add it.",
    "Usati: 0 KB": "Used: 0 KB",
    "Vai": "Go",
    "\u2713  Annullato": "\u2713  Undone",
    # Trovate estendendo l'audit a disk_analyzer.py, exif_editor.py, timeline.py
    "\u25b2  (radice)": "\u25b2  (root)",
    "\u25b2  Su": "\u25b2  Up",
    "(sola lettura)": "(read-only)",
    "IPTC / XMP": "IPTC / XMP",
    "  Cartella": "  Folder",
    "1x": "1x",
    # Serie 1.46 (Impostazioni, Naviga, suggerimenti al passaggio del mouse)
    "Colore R,G,B:": "Color R,G,B:",
    "Log errori:": "Error log:",
    "Apri file": "Open file",
    "Aggiorna": "Refresh",
    "Aggiungi la cartella corrente ai preferiti (max 3)":
        "Add the current folder to favorites (max 3)",
    "Togli la cartella corrente dai preferiti":
        "Remove the current folder from favorites",
    "Cancella il filtro per nome": "Clear the name filter",
    "Anteprime piccole": "Small thumbnails",
    "Anteprime medie": "Medium thumbnails",
    "Anteprime grandi": "Large thumbnails",
    "Ordina per nome": "Sort by name",
    "Ordina per dimensione": "Sort by size",
    "Ordina per data di modifica": "Sort by modification date",
    "Ordina per data di scatto (EXIF)": "Sort by capture date (EXIF)",
    "Filtra per valutazione, colore e tag": "Filter by rating, color and tag",
    "Cambia vista: griglia / lista / elenco": "Switch view: grid / list / details",
    "Elenco": "Details",
    "destro: togli dai preferiti": "right-click: remove from favorites",
    "destro: impostazioni Deck": "right-click: Deck settings",
    # Menu contestuali (tasto destro) — tradotti in _post_menu dalla v1.47.1
    "Cestina questo file": "Trash this file",
    "Sposta nel cestino": "Move to trash",
    "Nessun file nel gruppo": "No files in the group",
    "Ritaglia...": "Crop...",
    "Ridimensiona...": "Resize...",
    "Attuale:": "Current:",
    "Nuova:": "New:",
    "Largh.:": "Width:",
    "Alt.:": "Height:",
    "Mantieni proporzioni": "Keep proportions",
    "Rapide:": "Quick:",
    "Ridimensiona": "Resize",
    "Ridimensiona prossimo": "Resize next",
    "Tag...": "Tags...",
    "Proprietà...": "Properties...",
    "Ruota 90 orario": "Rotate 90 CW",
    "Ruota 90 antiorario": "Rotate 90 CCW",
    "Ruota 90° orario": "Rotate 90° CW",
    "Ruota 90° antiorario": "Rotate 90° CCW",
    "Ruota orario  [C]": "Rotate CW  [C]",
    "Ruota antiorario  [A]": "Rotate CCW  [A]",
    "Play video": "Play video",
    "Apri PDF": "Open PDF",
    "Senza conferma per questa sessione": "No confirmation for this session",
    "Sposta": "Move",
    "Naviga qui": "Browse here",
    "Naviga su": "Browse up",
    "Apri nel browser Image Sorter": "Open in the Image Sorter browser",
    "Assegna questa posizione ai selezionati":
        "Assign this location to the selected files",
    "Ripristina": "Restore",
    "Ripristina (spostato)": "Restore (moved)",
    "Ripristina batch": "Restore batch",
    "Rimuovi questa copia": "Remove this copy",
    "Ripristina originale (ritagliato)": "Restore original (cropped)",
    "Ripristina originale (ridimensionato)": "Restore original (resized)",
    "Annulla taglia (riporta all'origine)": "Undo cut (move back to origin)",
    "Ripristina (era stato spostato)": "Restore (was moved)",
    "Ripristina batch (era stato spostato)": "Restore batch (was moved)",
    "Ripristina originale (era stato ritagliato)": "Restore original (was cropped)",
    "Ripristina originale (era stato ridimensionato)": "Restore original (was resized)",
    # Testi rimasti in italiano (controllo completo dell'interfaccia, v1.47.2)
    "Stream Deck gestito da Image Sorter e dal demone di autostart.":
        "Stream Deck managed by Image Sorter and the autostart daemon.",
    "Stream Deck non connesso": "Stream Deck not connected",
    "Nome etichetta": "Label name",
    "Percorso (vuoto = AUTO)": "Path (empty = AUTO)",
    "Modifica": "Edit",
    "Aspetto:": "Appearance:",
    "Gestione tag e Gruppi Tag": "Tags and Tag Groups",
    "Gruppi Tag": "Tag Groups",
    "Tag nel gruppo selezionato:": "Tags in the selected group:",
    "(seleziona un gruppo per gestirne i tag)": "(select a group to manage its tags)",
    "Ordine dei tag nella nuvola (Ctrl+T, Naviga, Timeline):":
        "Tag order in the cloud (Ctrl+T, Browser, Timeline):",
    "Alfabetico": "Alphabetical",
    "Uso recente": "Recently used",
    "Frequenza": "Frequency",
    ".mp4  .mov  .avi  .mkv  .webm  .m4v  .flv  (richiede ffmpeg)":
        ".mp4  .mov  .avi  .mkv  .webm  .m4v  .flv  (requires ffmpeg)",
    ".pdf  (richiede poppler-utils)": ".pdf  (requires poppler-utils)",
    "rilevati automaticamente tramite magic bytes": "detected automatically via magic bytes",
    "Scrivania": "Desktop",
    "Documenti": "Documents",
    "  |  Filtro:": "  |  Filter:",
    "Dim": "Size",
    "Data": "Date",
    "Scatto": "Shot",
    "Filtro *": "Filter *",
    "Valutazione minima:": "Minimum rating:",
    "Colore:": "Color:",
    "(nessun tag in libreria)": "(no tags in the library)",
    "(nessun tag ancora nella libreria)": "(no tags in the library yet)",
    "Cancella filtro": "Clear filter",
    "Ruotato": "Rotated",
    "Tutti i file": "All files",
    "  Anno": "  Year",
    # Modelli per _Tf (segnaposto {..}, formattati dopo la traduzione)
    'Mostra "{f}" in file manager': 'Show "{f}" in file manager',
    'Apri "{f}" in Image Sorter': 'Open "{f}" in Image Sorter',
    'Filtra risultati su "{f}"': 'Filter results to "{f}"',
    'Tieni "{a}" (+{n} sottocartelle), cestina "{b}" e le sue':
        'Keep "{a}" (+{n} subfolders), trash "{b}" and its subfolders',
    'Tieni "{b}" (+{n} sottocartelle), cestina "{a}" e le sue':
        'Keep "{b}" (+{n} subfolders), trash "{a}" and its subfolders',
}  # fine _IT_EN

# ──────────────────────────────────────────────────────────────────────────────
# Testi con parti variabili (numeri, nomi): provati in ordine quando il testo
# non e' tale e quale in _IT_EN. I gruppi con nome che inizia per "t_" vengono
# tradotti a loro volta (stesse regole); gli altri restano com'erano.
# Nel modello inglese {s} vale "s" se il gruppo n e' diverso da 1.
# ──────────────────────────────────────────────────────────────────────────────
_IT_EN_PATTERNS = [
    (r"^(?P<n>\d+) file selezionati$",                 "{n} file{s} selected"),
    (r"^Cestina i (?P<n>\d+) file selezionati$",       "Trash the {n} selected file{s}"),
    (r"^Riproduci in sequenza \((?P<n>\d+) video\)$", "Play in sequence ({n} video{s})"),
    (r"^Incolla qui \((?P<t_m>Sposta|Copia) (?P<n>\d+) file\)$",
                                                       "Paste here ({t_m} {n} file{s})"),
    (r"^Apri (?P<n>\d+) cartell[ae] in file manager$", "Open {n} folder{s} in file manager"),
    (r"^Modifica con (?P<p>[^.].*)$",                   "Edit with {p}"),
    (r"^Assegna la posizione di (?P<f>.+) ai selezionati(?P<sp>\s+)\((?P<n>\d+)\)$",
                                                       "Assign the location of {f} to the selected files{sp}({n})"),
    (r"^Usati: (?P<x>.+)$",                             "Used: {x}"),
    # "<testo> (3 file)" e "<testo> (3 file)..."
    (r"^(?P<t_b>.+?)(?P<sp>\s+)\((?P<n>\d+) file\)(?P<e>\.*)$", "{t_b}{sp}({n} file{s}){e}"),
    # "<testo>  (3)": conteggio della selezione in coda
    (r"^(?P<t_b>.+?)(?P<sp>\s+)\((?P<n>\d+)\)$",       "{t_b}{sp}({n})"),
]
