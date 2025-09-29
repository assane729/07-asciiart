#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    caracteres=[]
    occurrences=[]
    caracteres.append(s[0])
    occurrences.append(1)
    for i in range(1, len(s)):
        caractere_courant = s[i]
        if caractere_courant == caracteres[-1]:
            occurrences[-1] += 1
        else:
            caracteres.append(caractere_courant)
            occurrences.append(1)

    return list(zip(caracteres, occurrences))


def artcode_r(s):

    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici 
    
    if not s:
       return []
    premier_caractere = s[0]
    compteur = 1
    while compteur < len(s) and s[compteur]==premier_caractere:
        compteur +=1
    reste_encoded = artcode_r(s[compteur:])
    return [(premier_caractere, compteur)] + reste_encoded

    

    # cas de base
    # recherche nombre de caractères identiques au premier
    # appel récursif

    

#### Fonction principale


def main():
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
