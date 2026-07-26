import streamlit as st
import pandas as pd
import funciones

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
        st.dataframe(df_productos)