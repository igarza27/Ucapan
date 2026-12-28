import streamlit as st

nama = st.query_params.get("untuk", "Sahabat")

if "sobek" not in st.session_state:
    st.session_state.sobek = False

def sobek():
    st.session_state.sobek = True

if st.session_state.sobek:
    st.title(":red[1 Januari 2027]")
    st.write(f"Selamat Tahun Baru, {nama}!")
    st.balloons()
    st.button("Pesta lagi")        

else:
    st.title("31 Desember 2026")
    st.write("Ada pesan di balik lembar ini.")
    st.button("Sobek lembar", on_click=sobek)
