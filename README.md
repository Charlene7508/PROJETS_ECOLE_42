# 📂 PROJETS_ECOLE_42

**Projets réalisés dans le cadre du Tronc Commun de l'École 42 Paris, individuels ou en groupe.**

Après 10 ans en gestion de projet événementiel, j'ai intégré l'École 42 Paris en avril 2026. Ce repo regroupe mes projets du cursus. Chaque dossier garde son propre README détaillé — ci-dessous, une explication rapide de chacun.

---

### [`42---LIBFT`](./42---LIBFT)
Recodage d'une partie de la bibliothèque standard C (`ft_strlen`, `ft_split`, gestion de listes chaînées...). Premier projet du cursus : pose les bases de la gestion mémoire et de la rigueur imposée par la Norme 42.

### [`42---GNL`](./42---GNL)
Une fonction `get_next_line()` qui lit un fichier ligne par ligne, quelle que soit sa taille, sans jamais le charger entièrement en mémoire. Introduit les variables statiques et la lecture bas niveau via descripteurs de fichier.

### [`42---PRINTF`](./42---PRINTF)
Recodage de `printf` avec gestion des arguments variables (`%d`, `%s`, `%x`...). Fait travailler les fonctions variadiques (`va_list`) et le parsing de chaînes de formatage.

### [`42---PUSH_SWAP`](./42---PUSH_SWAP)
Trier une pile de nombres avec le minimum d'opérations possible, en utilisant seulement deux piles et 11 opérations autorisées. Premier vrai projet algorithmique du cursus, avec plusieurs stratégies allant du O(n²) au O(n log n).

### [`42---A_MAZE_ING`](./42---A_MAZE_ING)
Générateur de labyrinthes en Python, en binôme avec Elio B.. Génération par backtracking récursif (DFS randomisé) produisant un labyrinthe parfait, avec insertion d'un motif "42" toujours muré. Sortie encodée en hexadécimal (bit par mur) et affichage terminal en couleurs avec menu interactif (régénérer, afficher/masquer le chemin, changer de palette). Répartition du binôme : Elio sur le moteur de génération (`MazeGenerator`, validation de config, solver de chemin), moi sur les sorties et l'UX (encodage hex, affichage terminal, menu, point d'entrée).

---

## 🛠️ Stack technique

`C` · `Makefile` · `GCC` · `Valgrind` · `Git`
