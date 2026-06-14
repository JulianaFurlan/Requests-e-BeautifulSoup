import streamlit as st
import requests as rq

st.title("Séries!")

search_query = st.text_input("Digite o nome de uma serie", value="breaking bad")

@st.cache_data
def get_serie(nome):
    response = rq.get(f"https://api.tvmaze.com/singlesearch/shows?q={nome}")

    if response.status_code == 200:
        return response.json()

    return None

@st.cache_data
def get_elenco(serie_id):
    response = rq.get(f"https://api.tvmaze.com/shows/{serie_id}/cast")

    if response.status_code == 200:
        return response.json()

    return None

info = get_serie(search_query)

if info:
    imagem = info.get("image")
    img_url = imagem["original"] if imagem else None

    col1, col2 = st.columns([1, 1.5], gap="large")

    with col1:
        if img_url:
            st.image(img_url, use_container_width=True)

    with col2:
        st.subheader(info["name"])

        generos = info.get("genres", [])
        if generos:
            st.write("Generos: " + ", ".join(generos))

        nota = info.get("rating", {}).get("average")
        if nota:
            st.progress(min(nota / 10, 1.0), text=f"**Nota:** {nota}/10")

        status = info.get("status", "N/A")
        idioma = info.get("language", "N/A")
        estreia = info.get("premiered", "N/A")
        encerrou = info.get("ended", "Em exibicao")

        st.write(f"**Status:** {status}")
        st.write(f"**Idioma:** {idioma}")
        st.write(f"**Estreia:** {estreia}")
        st.write(f"**Encerrou:** {encerrou if encerrou else 'Em exibicao'}")

        resumo = info.get("summary", "")
        if resumo:
            resumo_limpo = resumo.replace("<p>", "").replace("</p>", "").replace("<b>", "**").replace("</b>", "**")
            st.markdown("**Resumo:**")
            st.write(resumo_limpo)

    st.divider()
    st.markdown("### Elenco principal")

    elenco = get_elenco(info["id"])

    if elenco:
        colunas = st.columns(4)

        for i, membro in enumerate(elenco[:8]):
            col = colunas[i % 4]
            personagem = membro.get("character", {})
            ator = membro.get("person", {})

            foto = ator.get("image")
            foto_url = foto["medium"] if foto else None

            with col:
                if foto_url:
                    st.image(foto_url, use_container_width=True)
                st.caption(f"**{ator.get('name', '')}**")
                st.caption(f"como {personagem.get('name', '')}")

else:
    st.error(f"Serie nao encontrada: {search_query}")