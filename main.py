def knight_moves(position):
    # Define Sets of possible positions moves
    two_moves_set = ('A1','A8','H1','H8')
    three_moves_set = ('A2','A7','B1','B8','G1','G8','H2','H7')
    four_moves_set = ('A3','A4','A5','A6','B2','B7','C1','C8','D1','D8','E1','E8','F1','F8','G2','G7','H3','H4','H5','H6')
    six_moves_set = ('B3','B4','B5','B6','C2','C7','D2','D7','E2','E7','F2','F7','G3','G4','G5','G6')
    eight_moves_set = ('C3','C4','C5','C6','D3','D4','D5','D6','E3','E4','E5','E6','F3','F4','F5','F6')
    # return value according position
    if position in two_moves_set: return 2
    elif position in three_moves_set: return 3
    elif position in four_moves_set: return 4
    elif position in six_moves_set: return 6
    elif position in eight_moves_set: return 8

if __name__ == '__main__':
    print(knight_moves("A1"))
    print('-------')
    print(knight_moves("D4"))
    print('-------')
    print(knight_moves("G6"))
    print('-------')
    print(knight_moves("B8"))
    print('-------')
    print(knight_moves("H3"))