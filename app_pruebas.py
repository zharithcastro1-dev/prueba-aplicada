from liquidador import liquidar_servicio

def ejecutar_pruebas():
   
    casos = [
        {
            "nombre": "Caso 1: Residencial Estrato 1 (Liquidación Completa)",
            "datos": [10, 'residencial', 1, {'acueducto': True, 'alcantarillado': True, 'aseo': True}]
        },
        {
            "nombre": "Caso 2: Comercial (Contribución 50% - Sin Aseo)",
            "datos": [8, 'comercial', 0, {'acueducto': True, 'alcantarillado': True, 'aseo': False}]
        },
        {
            "nombre": "Caso 3: ERROR DE ROBUSTEZ (Consumo Negativo)",
            "datos": [-10, 'residencial', 2, {'acueducto': True, 'alcantarillado': True, 'aseo': True}]
        },
        {
            "nombre": "Caso 4: Industrial (Contribución 30%)",
            "datos": [11, 'industrial', 0, {'acueducto': True, 'alcantarillado': True, 'aseo': False}]
        }
    ]

    print("=== REPORTE DE CALIDAD DE SOFTWARE - FACTURACIÓN ===")
    
    for c in casos:
        print(f"\n> {c['nombre']}")
        res = liquidar_servicio(*c['datos'])
        
        if "error" in res:
            print(f" DETECTADO: {res['error']}")
        else:
            print(f" Subtotal Base: ${res['subtotal']:,.0f}")
            print(f" {res['tipo_ajuste']}: ${res['ajuste']:,.0f}")
            print(f" TOTAL A COBRAR: ${res['total']:,.0f}")

if __name__ == "__main__":
    ejecutar_pruebas()