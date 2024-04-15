# Randrasaniaina_Harena_UA01330FS2024_exo1
Ce programme ,écrit en Python, génère la table de vérité d'une fonction logique donnée. A partir de cette table, il donne aussi la première et la seconde forme canonique de la fonction en question. 
# Utilisation
### les opérateurs utilisés:
Les opérateurs logiques prisent en compte sont : (`+`,`*`, `-`)
* `"+"` : OR
* `"*"` : AND
* `"-"` : NOT

### les parenthèse sont aussi valables:
par exemple:`-(A)*(B+C)+(A*B*C)` qui signifie `"NOT A AND (B OR C) OR (A AND B AND C)"`
    

# Contenu du programme
(Les fonctions sont dans le fichier `Algorithme.txt` en pseudo-code, d'ailleur ce dérnier ne contient que des fonctions)
* `shuting_yard` : qui est l'implémentation de l'algorithme qui porte ce nom. Son objectif est de transformer une expression algébrique infixe en Notation Polonnaise Inverse [(NPI)](https://fr.wikipedia.org/wiki/Notation_polonaise_inverse) qui est plus facile à traiter dans l'évalution des expressions.
* `generate_truth_table` : comme son nom l'indique, c'est elle qui va générer la table de vérité. Les en-têtes de la table ainsi que les valeurs des variables ou opérations entre les variables. `La dérnière colonne contient les valeurs de la fonction logique donnée`.
* `to_canonic_form` : c'est la fonction donnant la forme canonique de la fonction à partir de sa table de vérité. Elle prend en paramètre la table de vérité qui est une liste à 2 dimensions et un entier qui indique le rang de la forme canonique (première ou deuxième).
* `print_table` : C'est une fonction qui affiche la table de vérité en prenant en argument ladite table. (Cette fonction n'est pas dans le fichier Algorithme.txt puisqu'il s'agit que d'une fonction d'affichage)

