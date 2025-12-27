def test_recepcion_mercancia(client):
    # CORRECCIÓN ERROR 404:
    # Antes de ejecutar la recepción de mercadería,
    # se crea el producto correspondiente en el catálogo.
    # Esto garantiza que el recurso exista y evita errores 404 (Not Found).
    client.post(
        "/catalogo/crear",
        json={
            "id": "P100",
            "nombre": "Aceite",
            "codigoBarras": "555555",
            "precio": 3.0,
            "categoria": "Abarrotes",
            "stock": 5
        }
    )

    response = client.post("/inventario/recepcion/P100?cantidad=5")
    assert response.status_code == 200


def test_reporte_valor(client):
    # CORRECCIÓN DE EXPECTATIVA DE RESPUESTA:
    # El endpoint retorna un objeto JSON estructurado y no un valor primitivo.
    # La prueba valida la presencia de las claves esperadas y
    # el tipo de dato del valor total del inventario.
    response = client.get("/inventario/reporte-valor")

    assert response.status_code == 200

    data = response.json()
    assert "valor_total_inventario" in data
    assert "items" in data
    assert isinstance(data["valor_total_inventario"], (int, float))
