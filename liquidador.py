def liquidar_servicio(consumo, tipo, estrato, servicios):
    if consumo < 0:
        return {"error": "El consumo no puede ser negativo"}

    tarifas = {
        'residencial': {'acue': 2000, 'alcan': 2500, 'aseo': 7000},
        'comercial':   {'acue': 3700, 'alcan': 3500, 'aseo': 2000},
        'industrial':  {'acue': 4300, 'alcan': 4500, 'aseo': 3500}
    }
    
    precios = tarifas.get(tipo.lower())
    if not precios:
        return {"error": "Tipo de usuario no válido"}

    v_acue = (consumo * precios['acue']) if servicios.get('acueducto') else 0
    v_alcan = (consumo * precios['alcan']) if servicios.get('alcantarillado') else 0
    v_aseo = precios['aseo'] if servicios.get('aseo') else 0
    
    subtotal = v_acue + v_alcan + v_aseo

    ajuste = 0
    label = "Sin ajuste"

    if tipo.lower() == 'residencial':
        if estrato == 1: 
            ajuste = -(subtotal * 0.70)
            label = "Subsidio Estrato 1 (-70%)"
        elif estrato == 2: 
            ajuste = -(subtotal * 0.40)
            label = "Subsidio Estrato 2 (-40%)"
        elif estrato == 3: 
            ajuste = -(subtotal * 0.15)
            label = "Subsidio Estrato 3 (-15%)"
    
    elif tipo.lower() == 'comercial':
        ajuste = (subtotal * 0.50)
        label = "Contribución Comercial (+50%)"
        
    elif tipo.lower() == 'industrial':
        ajuste = (subtotal * 0.30)
        label = "Contribución Industrial (+30%)"

    return {
        "ok": True,
        "subtotal": subtotal,
        "ajuste": ajuste,
        "tipo_ajuste": label,
        "total": subtotal + ajuste
    }