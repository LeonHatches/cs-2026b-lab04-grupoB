def calcular_multa(prestado_date, expected_return_date, max_delay_days, daily_fine):
    """
    Calcula la multa por retraso de un libro.

    :param prestado_date: Fecha en la que el libro fue prestado.
    :param expected_return_date: Fecha límite para devolver el libro.
    :param max_delay_days: Tiempo de retraso máximo permitido.
    :param daily_fine: Monto por día de retraso.
    :return: Monto total de la multa.
    """

    from datetime import datetime

    # Convertir los parámetros a datetime
    prestado_date = datetime.strptime(prestado_date, '%Y-%m-%d')
    expected_return_date = datetime.strptime(expected_return_date, '%Y-%m-%d')
    
    # Calcular la diferencia en días
    delay_days = abs((expected_return_date - prestado_date).days)

    # Restar el tiempo de retraso máximo permitido
    delay_days = max(0, delay_days - max_delay_days)

    # Calcular la multa
    total_fine = delay_days * daily_fine

    return total_fine

# Ejemplo de uso
print(calcular_multa('2023-10-01', '2023-10-15', 7, 5))
