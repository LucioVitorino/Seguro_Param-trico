
def calculate_precipitation_indicators(
    current_total_mm: float,
    historical_average_mm: float
) -> dict:
    """
    Calcula os indicadores contínuos de défice e excesso
    de precipitação em relação à média histórica.

    Estes indicadores não determinam, por si só,
    a activação de uma indemnização.
    """

    if current_total_mm < 0:
        raise ValueError("A precipitação actual não pode ser negativa.")

    if historical_average_mm <= 0:
        raise ValueError(
            "A média histórica deve ser superior a zero."
        )

    difference = current_total_mm - historical_average_mm

    deviation_percentage = (
        difference / historical_average_mm
    ) * 100

    drought_deficit_percentage = max(
        0,
        -deviation_percentage
    )

    excess_percentage = max(
        0,
        deviation_percentage
    )

    return {
        "current_precipitation_mm": round(current_total_mm, 2),
        "historical_average_mm": round(historical_average_mm, 2),
        "difference_mm": round(difference, 2),
        "deviation_percentage": round(deviation_percentage, 2),
        "drought_deficit_percentage": round(
            drought_deficit_percentage, 2
        ),
        "excess_percentage": round(excess_percentage, 2)
    }
