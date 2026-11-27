def strategy(my_moves, their_moves):
    """Grudge always defects after first opponent's defect"""
    if "D" in their_moves:
        return "D"
    return "C"
