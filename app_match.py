import streamlit as st
import pandas as pd

st.set_page_config(page_title="GLNovel Match", page_icon="📚", layout="centered")

# Estilo focado em tons de roxo e rosa (vibe aplicativo de relacionamento)
st.markdown("""
    <style>
    .main { background-color: #0B0914; }
    h1 { color: #FF4D8D !important; text-align: center; font-family: sans-serif; font-weight: 800; }
    .card-match { background-color: #161224; padding: 20px; border-radius: 12px; border: 2px solid #FF4D8D; color: white; text-align: center; margin-top: 20px; }
    .btn-link { background-color: #FF4D8D; color: white; padding: 10px 20px; text-radius: 8px; text-decoration: none; font-weight: bold; display: inline-block; margin-top: 10px; border-radius: 5px;}
    </style>
""", unsafe_allow_html=True)

st.title("💘 GLNOVEL MATCH")
st.markdown("<p style='text-align: center; color: #9D9AEC;'>Encontre o seu próximo livro ou fanfic tailandesa ideal em poucos cliques!</p>", unsafe_allow_html=True)
st.markdown("---")

# --- BANCO DE DADOS DE NOVELS/FANFICS ---
novels = [
    {"Titulo": "GAP (Aoyama)", "Tipo": "Official Novel (Original de GAP)", "Vibe": "Corporativo / Chefe e Funcionária", "Estilo": "Slow Burn / Drama", "Onde": "Disponível no MEB / Amazon", "Link": "https://www.mebmarket.com"},
    {"Titulo": "The Secret of Us", "Tipo": "Official Novel", "Vibe": "Médico / Romance de Escritório", "Estilo": "Enemies to Lovers (Segunda Chance)", "Onde": "Disponível no MEB", "Link": "https://www.mebmarket.com"},
    {"Titulo": "23.5 Degrees (Afternoon)", "Tipo": "Official Novel", "Vibe": "Escolar / Adolescentes", "Estilo": "Romance Fofo / Identidade Secreta", "Onde": "Disponível no MEB", "Link": "https://www.mebmarket.com"},
    {"Titulo": "Pluto (Chao Planoy)", "Tipo": "Official Novel", "Vibe": "Mistério / Drama Intenso", "Estilo": "Plot Twist / Identidade Trocada", "Onde": "Disponível no MEB", "Link": "https://www.mebmarket.com"},
    {"Titulo": "Destiny's Thread", "Tipo": "Fanfic (Wattpad)", "Vibe": "Fantasia / Fio Vermelho do Destino", "Estilo": "Romance Fofo / Universo Alternativo", "Onde": "Disponível de graça no Wattpad", "Link": "https://www.wattpad.com"},
    {"Titulo": "CEO's Secret", "Tipo": "Fanfic (Ao3)", "Vibe": "Corporativo / Chefe e Funcionária", "Estilo": "Drama Intenso / Segredos", "Onde": "Disponível no Archive of Our Own", "Link": "https://archiveofourown.org"}
]

# --- INTERFÁCIA DO QUIZ ---
st.subheader("🎯 Responda o Quiz e dê Match:")

vibe_escolhida = st.radio(
    "1. Qual cenário ou dinâmica você prefere ler hoje?",
    ["Corporativo / Chefe e Funcionária", "Médico / Romance de Escritório", "Escolar / Adolescentes", "Mistério / Drama Intenso", "Fazenda / Interior"]
)

estilo_escolhido = st.radio(
    "2. Qual o ritmo/estilo do relacionamento?",
    ["Slow Burn / Drama", "Enemies to Lovers (Segunda Chance)", "Romance Fofo / Identidade Secreta", "Plot Twist / Identidade Trocada", "Drama Intenso / Segredos"]
)

st.markdown("<br>", unsafe_allow_html=True)

if st.button("💘 ENCONTRAR MEU MATCH PERFEITO"):
    # Filtra os dados de acordo com o gosto do usuário
    resultado = [n for n in novels if n["Vibe"] == vibe_escolhida or n["Estilo"] == estilo_escolhido]
    
    if resultado:
        # Pega o primeiro melhor match encontrado
        match = resultado[0]
        st.balloons()
        st.markdown(f"""
        <div class="card-match">
            <h2 style="color: #FF4D8D;">🔥 DEU MATCH!</h2>
            <hr style="border-color: #FF4D8D;">
            <h3>📖 {match['Titulo']}</h3>
            <p><strong>Tipo:</strong> {match['Tipo']}</p>
            <p><strong>Ambiente:</strong> {match['Vibe']}</p>
            <p><strong>Pegada da História:</strong> {match['Estilo']}</p>
            <p style="color: #9D9AEC;">📌 {match['Onde']}</p>
            <a class="btn-link" href="{match['Link']}" target="_blank">🧭 Começar a Ler Agora →</a>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Fallback caso escolha uma combinação sem match direto
        st.info("Irmão, essa combinação exata não tem no banco ainda, mas encontramos um clássico que você vai pirar:")
        match = novels[0] # Sugere o primeiro (GAP) como coringa
        st.markdown(f"""
        <div class="card-match">
            <h2 style="color: #FF4D8D;">🔥 MATCH SUGERIDO</h2>
            <h3>📖 {match['Titulo']}</h3>
            <p><strong>Ambiente:</strong> {match['Vibe']}</p>
            <p><strong>Pegada:</strong> {match['Estilo']}</p>
            <a class="btn-link" href="{match['Link']}" target="_blank">🧭 Começar a Ler Agora →</a>
        </div>
        """, unsafe_allow_html=True)