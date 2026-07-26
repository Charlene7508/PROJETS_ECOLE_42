*This activity has been created as part of the 42 curriculum by chlepain.*


# 42---GET NEXT LINE

**Lecture d'un fichier ligne par ligne via un descripteur de fichier en C.**

---

## 📌 Description
Ce projet est réalisé dans le cadre du **Tronc Commun de l'École 42**.  Il introduit deux concepts fondamentaux du langage C : les variables statiques et la gestion d'un descripteur de fichier (fd), en imposant une rigueur mémoire stricte.

- **Objectif :** Écrire une fonction get_next_line() capable de retourner, à chaque appel, la ligne suivante d'un fichier (ou de l'entrée standard) jusqu'à atteindre la fin du fichier.
- **Langage & outils :** C (Norme 42), GCC.


### Prototype de la fonction
 
```c
char *get_next_line(int fd);
```
 
| Paramètre | Description |
|-----------|-------------|
| `fd` | Le descripteur de fichier sur lequel lire |
| **Retour** | La ligne lue (incluant le `\n` final si présent), ou `NULL` à la fin du fichier ou en cas d'erreur |
 
 
### Fonctions auxiliaires développées
 
| Fonction | Description |
|----------|-------------|
| ft_strlen | Retourne la longueur d'une string (gère le NULL) |
| ft_strchr | Cherche la première occurrence d'un caractère |
| ft_strjoin | Concatène deux strings dans une nouvelle allocation |
| ft_substr | Extrait une substring à partir d'un index donné |
| ft_calloc | Alloue et initialise une zone mémoire à zéro |

---


## 🛠️ Compétences techniques validées
- **Variables statiques :** Mémorisation d'un état entre plusieurs appels d'une même fonction.
- **Descripteurs de fichier :** Lecture via l'appel système `read()` avec gestion des cas EOF, erreur et fd invalide.
- **Gestion de la mémoire :** Allocations dynamiques imbriquées avec libération systématique sur tous les chemins d'exécution (zéro fuite vérifiée avec valgrind).
- **Algorithmie :** Lecture incrémentale par buffers de taille variable (`BUFFER_SIZE`) jusqu'à la rencontre d'un caractère séparateur, sans charger l'intégralité du fichier en mémoire.


## 🎯 Approche projet & soft skills
Au-delà de la technique, la réalisation de ce projet m'a permis de consolider des piliers essentiels à tout environnement professionnel :
1. **Rigueur & normes :** Respect d'un cahier des charges strict (La Norme 42) et de contraintes de qualité logicielle élevées (zéro fuite mémoire).
2. **Autonomie & résolution de problèmes :** Capacité à décomposer des problèmes complexes en sous-tâches gérables pour atteindre l'objectif final.
3. **Conception durable :** Création d'un code modulaire et documenté, pensé pour être maintenu et réutilisé dans des projets futurs.
4. **Gestion de l'incertitude :** Recherche et auto-formation sur des concepts non enseignés, une compétence clé pour s'adapter à l'évolution constante des technologies.


## 📐 Algorithme retenu
 
Le projet a été structuré autour de **5 fonctions** aux responsabilités clairement séparées :
 
1. **`extract_char`** — effectue un seul appel à `read()` et retourne le buffer fraîchement alloué, terminé par `\0`.
2. **`read_and_stock`** — boucle d'appels à `extract_char` qui concatène les morceaux dans la variable statique jusqu'à trouver un `\n` ou atteindre la fin du fichier.
3. **`extract_line`** — extrait la ligne à retourner à l'utilisateur (du début jusqu'au `\n` inclus, ou jusqu'à la fin si pas de `\n`).
4. **`update_static`** — conserve dans la variable statique uniquement le surplus situé après le `\n`, qui sera traité au prochain appel.
5. **`get_next_line`** — orchestre les 4 fonctions précédentes et gère la variable `static char *` qui mémorise l'état entre les appels.



## 📖 Ressources

### Documentation de référence
- [Man pages C](https://www.man7.org/linux/man-pages/) — référence des fonctions libc
- [cppreference.com](https://en.cppreference.com/w/c) — documentation C complète
- [Valgrind](https://valgrind.org/docs/manual/quick-start.html) — détection des fuites mémoire
- [La Norme 42](https://cdn.intra.42.fr/pdf/pdf/960/norme.en.pdf) — règles de codage
- [Codequoi.com](https://www.codequoi.com/manipuler-un-fichier-a-laide-de-son-descripteur-en-c/) - manipulation d'un file descriptor

### Utilisation de l'IA
L'IA (Claude) a été utilisée dans ce projet comme outil pédagogique pour :
- **Comprendre les concepts** : explications des notions C (pointeurs, mémoire, structures)
- **Révision** : génération de fiches de révision pour chaque fonction
- **Tests** : aide à la création des fichiers de test
- **Débogage** : analyse des erreurs de compilation et de logique


## 💻 Instruction - Installation & utilisation
1. Clonez le dépôt :
   git clone [https://github.com/Charlene7508/42---GNL.git]
2. Compiler le projet en précisant la valeur de `BUFFER_SIZE` souhaitée :
    cc -Wall -Wextra -Werror -D BUFFER_SIZE=42 get_next_line.c get_next_line_utils.c main.c -o gnl
3. Exécutez :
   ./gnl
