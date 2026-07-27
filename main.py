import streamlit as st
import pandas as pd
import funciones
from io import BytesIO

tab1, tab2 = st.tabs(["Ingreso de productos", "Productos ingresados"])

with tab1:
    if "productos" not in st.session_state:
        st.session_state["productos"] = []
    with st.form("product_form"):
        col1, col2 = st.columns(2)
        with col1:
            nombre_producto = st.text_input("Ingrese el nombre del producto")
            código_producto = st.text_input("Ingrese el código del producto")
        with col2:
            precio_producto = st.number_input("Ingrese el precio del producto en pesos colombianos", min_value=0.0, step=1000.0)
            stock_producto = st.number_input("Ingrese la cantidad de stock del producto", min_value=0, step=1)
        st.write("ésta es la parte de la conversión")
        cantidad_producto = st.number_input("Ingrese la cantidad del producto que deseas convertir", min_value=0, step=1)
        unidad_medida_producto = st.selectbox("Selecciona la unidad de medida del producto", ["Ml", "Oz"])
        unidad_medida_deseada = st.selectbox("Selecciona la unidad de medida deseada", ["Ml", "Oz"])   

        enviado = st.form_submit_button("Convertir y guardar producto")

    if enviado:
        if nombre_producto and código_producto and precio_producto and stock_producto and cantidad_producto:
            cantidad_convertida, unidad_deseada = funciones.convertir(cantidad_producto, unidad_medida_producto, unidad_medida_deseada)
            if cantidad_convertida == "Error: No se puede convertir entre estas unidades.":
                st.toast("Error: No se puede convertir entre estas unidades.", icon="⚠️")
            else:
                st.toast("¡Tu producto ha sido creado con éxito! puedes mirarlo en **Productos ingresados**", icon="✅")
                producto = funciones.producto(nombre_producto, código_producto, precio_producto, stock_producto, cantidad_convertida, unidad_deseada)
                st.session_state["productos"].append(producto.to_dict())
        else:
            st.toast("Por favor, completa todos los campos antes de enviar el formulario.", icon="⚠️")

with tab2:
    if st.session_state["productos"]:
        df_productos = pd.DataFrame(st.session_state["productos"])
        st.dataframe(df_productos, 
                     column_config={"unidad_medida": st.column_config.TextColumn("Unidad de Medida"),
                                     "cantidad": st.column_config.NumberColumn("Precio", format="%.2f")},
                     hide_index=True)
        bor, guar = st.columns(2)

        with bor:
            st.subheader("Eliminar producto 🗑️")
            elección = st.selectbox("**selecciona un producto para eliminarlo**🗑️", options=st.session_state["productos"], format_func=lambda x: f"{x['nombre']} - {x['codigo']}")

            izq1, cent1, der1 = st.columns([1,2,1])
            with cent1:
                if st.button("Eliminar producto", type="primary"):
                    st.session_state["productos"].remove(elección)
                    st.rerun()


        with guar:
            st.subheader("Descargar inventario 💾")
            nombre_excel = st.text_input("**Ingresa el nombre que desees al Excel**")
            excel_memoria = BytesIO()
            with pd.ExcelWriter(excel_memoria, engine="openpyxl") as writer:
                df_productos.to_excel(writer, index=False, sheet_name="inventario")
            izq2, cent2, der2 = st.columns([1,2,1])

            with cent2:
                st.download_button(
                    label="Guardar inventario",
                    data=excel_memoria.getvalue(),
                    file_name=f"{nombre_excel}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )

            st.html("""
                <style>
                    /* Pintamos el botón de descarga con fondo verde */
                    div.stDownloadButton > button {
                        background-color: #2e7d32 !important; /* Un verde oscuro estilo Excel */
                        color: white !important;              /* Texto en blanco */
                        border: 1px solid #2e7d32 !important; /* Borde verde */
                    }
                    /* Efecto visual cuando pones el mouse encima */
                    div.stDownloadButton > button:hover {
                        background-color: #1b5e20 !important; /* Verde un poco más oscuro */
                        color: white !important;
                        border: 1px solid #1b5e20 !important;
                    }
                </style>
            """)