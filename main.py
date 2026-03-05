import flet as ft

def main(page: ft.Page):
    page.Title = "Calculadora de Propina"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    numero = ft.TextField(label="Número",width=200)

    texto_porcentajes = ft.Text("Selecciona el porcentaje de propina no conforme a como te atendieron bby:",color="white")

    resultado = ft.Text(size=20)

    def calcular_propina(e):
        try:
            num = float(numero.value)
            porcentaje = slider.value
            resultado = num * porcentaje / 100
            texto_porcentajes.value = f"Seleccionaste un {porcentaje:.0f}% de propina."
            resultado.value = f"El monto de la propina es: {resultado:.2f}"
        except:
            resultado.value = "Por favor, ingresa un número válido."

        page.update()

    slider = ft.Slider(
        min=0,
        max=30,
        divisions=6,
        value = 10,
        color="white",
        on_change=calcular_propina  
    )

    page.add(
        numero,
        texto_porcentajes,
        slider,
        resultado
    )

ft.app(target=main)


