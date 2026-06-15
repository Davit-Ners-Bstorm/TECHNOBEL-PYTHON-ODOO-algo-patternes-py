ls = ['A', 'B', 'C']

def backtrack(path = None):
    print('ENTREE BACKTRACK')
    if path is None:
        path = []
    
    if len(path) == len(ls):
        print('*****CONDITION--------------------------', path)
        return
    
    for i, char in enumerate(ls):
        if char not in path:
            print('---ENTREE BOUCLE', char)
            print('--------AVANT APPEND-------------------', path, char)
            path.append(char)
            print('------------APRES APPEND-------------------', path)
            print('###############################ENTREE NUMERO', i + 1,' ###############################')
            backtrack(path)
            print('###############################SORTIE NUMERO', i + 1, '###############################')
            print('---------------AVANT BACKTRACK', path, char, '-----------------------')
            path.pop()
            print('----------------------APRES BACKTRACK -------------->', path)
    return path

    
backtrack()
