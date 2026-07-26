*This activity has been created as part of the 42 curriculum by mde-nas, chlepain.*

# Push_swap

## Description

Push_swap est un projet de tri algorithmique : à partir d'une pile d'entiers, le programme doit afficher la séquence d'opérations la plus courte possible pour trier la pile A dans l'ordre croissant (le plus petit au sommet), en utilisant uniquement deux piles (A et B) et un ensemble limité de 11 opérations.

## Opérations autorisées


| Opération | Description |
|-----------|-------------|
| `sa` | Swap les 2 premiers éléments de la pile A |
| `sb` | Swap les 2 premiers éléments de la pile B |
| `ss` | `sa` et `sb` simultanément |
| `pa` | Prend la tête de B et la met en tête de A |
| `pb` | Prend la tête de A et la met en tête de B |
| `ra` | Rotate A : le premier élément devient le dernier |
| `rb` | Rotate B : le premier élément devient le dernier |
| `rr` | `ra` et `rb` simultanément |
| `rra` | Reverse rotate A : le dernier élément devient le premier |
| `rrb` | Reverse rotate B : le dernier élément devient le premier |
| `rrr` | `rra` et `rrb` simultanément |

Chaque opération exécutée est affichée sur stdout et dans le bench mode>

 ---

## Algorithmes

### Mesure du désordre (disorder)

Avant tout tri, le programme calcule un ratio de désordre entre 0 et 1. Pour chaque paire (i, j) où i apparaît avant j dans la pile, si valeur[i] > valeur[j] c'est une inversion. Le disorder est le ratio inversions / total des paires.

- `0` = pile déjà triée
- `1` = pile complètement inversée

Il est affiché dans le bench mode et utilisé dans l'algorithme adaptive.

### 1. Simple — O(n²)

Recherche et extraction répétitive du nombre le plus petit de la pile A via `rotate_min`, sélection des opérations les plus optimales et push vers B. Quand A est vide, tous les éléments sont récupérés dans A dans l'ordre trié.

**Performance (500 nombres) :** ~32 000 opérations

### 2. Medium — O(n√n) — Tri par chunks

Divise les valeurs en chunks de taille √n. Pour chaque chunk, une valeur seuil est calculée (la chunk-ième plus petite valeur). Les éléments ≤ seuil sont poussés vers B immédiatement ; les autres sont décalée en attendant le prochain chunk les concernant.
Recherche et extraction répétitive du nombre le plus grand de la pile A via `rotate_max`, sélection des opérations les plus optimales et push vers A.

**Performance (500 nombres) :** ~8 200 opérations

### 3. Complex — O(n log n) — Radix Sort (LSD)

Normalise d'abord toutes les valeurs en rangs 0..n-1 (pour éviter les négatifs et les grandes valeurs en binaire). Puis trie bit par bit du moins significatif au plus significatif : si le bit courant est 0 → push vers B, si 1 → rotate A. Après chaque passe, tous les éléments sont récupérés depuis B vers A.

Nombre de passes = ⌊log₂(n)⌋

**Performance (500 nombres) :** ~6 784 opérations

### 4. Adaptive — Algorithme personnalisé

Sélectionne la meilleure stratégie selon le disorder mesuré :

| Disorder | Stratégie | Complexité |
|----------|-----------|------------|
| < 0.2 | `low_algo` : bubble sort en un seul passage (sans pile B) | O(n) |
| 0.2 ≤ d < 0.5 | `medium_algo` : tri par chunks | O(n√n) |
| ≥ 0.5 | `complex_algo_radix` : radix sort | O(n log n) |

**Justification des seuils :** Un disorder inférieur à 0.2 signifie très peu d'inversions — un seul passage correctif suffit en restant uniquement dans la pile A. Entre 0.2 et 0.5, le chunk sort est efficace. Au-dessus de 0.5, le radix sort avec son O(n log n) constant est optimal.


---
## Instructions

### Compilation

```bash
cd libft
make
cd ..
cc -Wall -Wextra -Werror -fPIE *.c libft/libft.a -o push_swap
```

### Utilisation

```bash
./push_swap [flags] <entiers>
```

**Flags disponibles :**

| Flag | Description |
|------|-------------|
| `--simple` | Force l'algorithme O(n²) |
| `--medium` | Force l'algorithme O(n√n) |
| `--complex` | Force l'algorithme O(n log n) |
| `--adaptive` | Force l'algorithme adaptatif (comportement par défaut) |
| `--bench` | Affiche les statistiques de benchmark sur stderr après le tri |


### Benchmarks de performance du projet

| Algorithme | 100 nombres | 500 nombres | Statut |
|------------|------------|-------------|--------|
| --simple | ~1 500 ops | ~32 000 ops | ✅ valide |
| --medium | ~800 ops | ~8 200 ops | ✅ bon |
| --complex | ~1 084 ops | ~6 784 ops | ✅ bon |
| --adaptive | ~812 ops | ~8 186 ops | ✅ bon |

Seuils du sujet : < 2 000 (100 nombres) / < 12 000 (500 nombres).

## Ressources

### Références
- [Man pages C](https://www.man7.org/linux/man-pages/) — référence des fonctions libc
- [cppreference.com](https://en.cppreference.com/w/c) — documentation C complète
- [Valgrind](https://valgrind.org/docs/manual/quick-start.html) — détection des fuites mémoire
- [La Norme 42](https://cdn.intra.42.fr/pdf/pdf/960/norme.en.pdf) — règles de codage
- [Radix Sort — Wikipedia](https://fr.wikipedia.org/wiki/Tri_par_base)
- [Les algorithmes de tri](https://interstices.info/les-algorithmes-de-tri/)

### Utilisation de l'IA

Claude (Anthropic) a été utilisé pour :

- **Comprendre les concepts** : complexité algorithmique, manipulation de listes chaînées
- **Conception de l'architecture** : choix des structures de données (t_bench, t_flags), organisation des fichiers, découpage des fonctions pour respecter la Norme
- **Débogage** : identification des segfaults (ft_lstclear avec del NULL, variables non initialisées), interprétation des erreurs Valgrind
- **Revue de code** : conformité norminette, vérification des signatures de fonctions, détection d'erreurs logiques
Tout le contenu généré par l'IA a été relu, compris et validé avant intégration. Les deux apprenants sont capables d'expliquer et de défendre chaque partie du code implémenté.
