import streamlit as st


def style_background_home():
    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    color: #1e293b !important;
                    }

                .stApp div[data-testid="stColumn"] h1,
                .stApp div[data-testid="stColumn"] h2,
                .stApp div[data-testid="stColumn"] h3,
                .stApp div[data-testid="stColumn"] h4 {
                    color: #1e293b !important;
                }
        </style>  

                """
                , unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                    color: #1e293b !important;
                }

                [data-testid="stHeadingWithActionElements"] h1,
                [data-testid="stHeadingWithActionElements"] h2,
                [data-testid="stHeadingWithActionElements"] h3,
                [data-testid="stHeadingWithActionElements"] h4,
                [data-testid="stWidgetLabel"] p {
                    color: #1e293b !important;
                }

        </style>  

                """
                , unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=PT+Serif:wght@400;700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@100..900&display=swap');


         /* Hide Top Bar of streamlit */

            #MainMenu, footer, header {
                visibility: hidden;
            }

            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'PT Serif', serif !important;
                font-weight: 700 !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important;
                margin-bottom:0rem !important;
                letter-spacing: -0.5px !important;
            }


            h2 {
                font-family: 'PT Serif', serif !important;
                font-weight: 700 !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }

            h3, h4, p {
                font-family: 'Inter', sans-serif;    
            }


            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button, button p, button span {
                color: white !important;
            }

            button:hover{
                transform :scale(1.05)}
        </style>  

                """
                , unsafe_allow_html=True)