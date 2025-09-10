
import streamlit as st

def get_theme_css(theme):
    google_fonts_import = "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap');"
    font_family = "'Inter', sans-serif"
    accent_color = "#10A37F"

    google_yellow = "#FBBC05"
    dark_background = "#202124"
    light_background = "#aec5da"
    light_sidebar = "#c1c3ef"
    dark_surface = "#303134"
    light_surface = "#FFFFFF"
    dark_text = "#E8EAED"
    light_text = "#383a3f"

    if theme == "dark":
        return f"""
            <style>
                {google_fonts_import}
                .stApp {{
                    background-color: #343541;
                    color: #FFFFFF;
                    font-family: {font_family};
                }}
                [data-testid="stSidebar"] {{
                    background-color: #202123;
                }}
                .st-emotion-cache-1y4p8pa {{
                    color: #FFFFFF;
                    font-size: 1.5rem;
                }}
                [data-testid="stChatMessage"] {{
                    background-color: #444654;
                    border-radius: 10px;
                    padding: 1rem;
                    margin: 10px 0;
                }}
                [data-testid="stChatInput"] div[data-testid="stTextInput"] > div {{
                    background-color: #444654;
                    border: 1px solid #202123;
                }}
                [data-testid="stChatInput"] textarea {{
                    color: #FFFFFF;
                }}
                .stButton>button {{
                    background-color: {accent_color};
                    color: white;
                    border-radius: 5px;
                    border: none;
                }}
            </style>
        """
    else: # Light Theme
        return f"""
            <style>
                {google_fonts_import}
                .stApp {{
                    background-color: {light_background};
                    color: #000000;
                    font-family: {font_family};
                }}
                [data-testid="stSidebar"] {{
                    background-color: {light_sidebar};
                    border-right: 1px solid #DCDCDC;
                }}
                .st-emotion-cache-1y4p8pa {{
                    color: #000000;
                    font-size: 1.5rem;
                }}
                [data-testid="stChatMessage"] {{
                    background-color: {light_surface};
                    border-radius: 10px;
                    padding: 1rem;
                    margin: 10px 0;
                }}
                [data-testid="stChatInput"] div[data-testid="stTextInput"] > div {{
                    background-color: {light_surface};
                    border: 1px solid #DCDCDC;
                }}
                [data-testid="stChatInput"] textarea {{
                    color: #000000;
                }}
                .stButton>button {{
                    background-color: {accent_color};
                    color: white;
                    border-radius: 5px;
                    border: none;
                }}
            </style>
        """
