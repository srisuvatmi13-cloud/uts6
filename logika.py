def konversi_nilai(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 80:
        return "A-"
    elif nilai >= 75:
        return "B+"
    elif nilai >= 70:
        return "B"
    elif nilai >= 65:
        return "B-"
    elif nilai >= 60:
        return "C+"
    elif nilai >= 55:
        return "C"
    elif nilai >= 45:
        return "D"
    else:
        return "E"