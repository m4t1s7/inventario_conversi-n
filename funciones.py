import pint

ureg = pint.UnitRegistry()

def convertir(cantidad, unidad_origen, unidad_deseada):
    if unidad_origen == "Ml":
        unidad_origen = ureg.milliliter
    if unidad_origen == "Oz":
        unidad_origen = ureg.fluid_ounce
    if unidad_deseada == "Ml":
        unidad_deseada = ureg.milliliter
    if unidad_deseada == "Oz":
        unidad_deseada = ureg.fluid_ounce
    try:
        cantidad_convertida = (cantidad * unidad_origen).to(unidad_deseada)
        if unidad_deseada == ureg.milliliter:
            unidad_deseada = "ml"
        elif unidad_deseada == ureg.fluid_ounce:
            unidad_deseada = "oz"
        return cantidad_convertida.magnitude, unidad_deseada
    except pint.errors.DimensionalityError:
        return "Error: No se puede convertir entre estas unidades.", ""

def crear_producto(nombre, codigo, precio, stock, cantidad, unidad_medida):
    producto = {
        "nombre": nombre,
        "codigo": codigo,
        "precio": precio,
        "stock": stock,
        "cantidad": cantidad,
        "unidad_medida": unidad_medida
    }
    return producto

    