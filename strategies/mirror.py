def strategy (my_moves, their_moves):
    """Mirror plays C first then copy the opponent's last move"""
    if len(their_moves) == 0:
        return "C"
    return their_moves[-1]


