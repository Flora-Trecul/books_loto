# 📚 Loto littéraire

Ce projet est un outil d'automatisation pour le **Challenge ABC 2026** organisé par **Melaina** sur Booknode. 🔗 Lien ici : [Challenge ABC 2026 - Booknode](https://forum.booknode.com/viewtopic.php?f=485)

**Le concept :** Compléter des grilles de loto en lisant des livres dont le titre, le prénom d'auteur ou le nom d'auteur commencent par une lettre spécifique. Chaque case correspond à une consigne. Par exemple _Prénom en H_ ou _Titre en L_.

Ce script Python remplit 3 objectifs :
1. **Trouver les meilleures grilles** en se basant sur vos livres déjà lus
2. **Filtrer votre 'Pile à Lire'** (livres que vous possédez mais n'avez pas lus) par lettre
2. **Suggérer des lectures** pour compléter une grille en se basant sur votre 'Pile à Lire'

<br>

---
<br>

## 💻 Comment lancer le projet ?

### Option 1 : Terminal

Pour obtenir rapidement les meilleures grilles et des suggestions de lecture dans votre terminal :

	python main.py


### Option 2 : Streamlit

Pour une démo complète et interactive du projet :

1. **Installez Streamlit**
	```Bash
    pip install streamlit
2. **Lancez l'application** (la commande lance automatiquement le script dans votre navigateur)
	```Bash
    streamlit run streamlit.py
3. Si vous modifiez la liste de livres, **arrêtez l'application** (`Ctrl + C` dans le terminal) **puis relancez-la**
<br>
<br>

---
<br>

## 📂 Utiliser vos lectures

J'ai utilisé ma bibliothèque Booknode pour la démonstration mais vous pouvez la remplacer par vos propres livres. Pour cela, rendez-vous dans le dossier [`src/data`](./src/data).

> **⚠️ Précision 1 :** Le script est adapté aux titres de livres en français. Des titres anglais avec des articles (_'a', 'the', etc._) pourraient ne pas être associés à la bonne lettre.

> **⚠️ Précision 2 :** Les livres avec plusieurs auteurs ne sont pas gérés, il faudra en garder un seul.

### 1. Renseignez vos livres lus dans le fichier [`my_books.txt`](./src/data/my_books.txt)
Ce fichier contient vos lectures de l'année, triées par mois.
* **Structure :** Nom du mois en majuscules (exemple : 'JANVIER'), suivi du titre sur une ligne, puis de l'auteur sur la ligne suivante.
* **Optionnel :** Si le fichier est vide, le script utilisera automatiquement le contenu du fichier `to_read_books.txt`.

### 2. Renseignez les livres de votre PAL dans le fichier [`to_read_books.txt`](./src/data/to_read_books.txt) 

Ce fichier contient les livres que vous possédez mais n'avez pas encore lus (votre Pile à Lire).
* **Structure :** Un titre sur une ligne, l'auteur sur la ligne suivante.
* **Optionnel :** Si le fichier est vide, le script utilisera automatiquement le contenu du fichier `my_books.txt`.

<br>

> **💡 Astuce :** Pour ma part, j'ai simplement sélectionné les livres de ma PAL sur Booknode, puis je les ai copiés-collés dans le fichier `to_read_books.txt`.  
> Les données obtenues sont déjà au formatage requis.

<br>
<br>

---
<br>

## 🛠️ Gérer les cas particuliers pour les auteurs

Le script découpe automatiquement les noms d'auteurs (gestion des particules, des initiales, des auteurs anonymes ou avec un nom unique, etc.). 

Cependant, pour les auteurs avec un **double nom de famille** sans trait d'union (exemple : *Mary Higgins Clark*), il faudra les **ajouter à la liste d'exceptions** pour garantir la précision des initiales :

1. Ouvrez le fichier [`src/books.py`](./src/books.py).
2. Ajoutez l'auteur dans le dictionnaire `AUTHORS_DOUBLE_LAST_NAME` en respectant la structure :
   ```python
   AUTHORS_DOUBLE_LAST_NAME = {
       'Mary Higgins Clark': ('Mary', 'Higgins Clark'),
       # Ajoutez vos cas particuliers ici
   }
<br>

---
<br>

## 💯 Détail des fonctionnalités


**1. Calcul du score global d'une grille :**
- 1 case validée → points selon la difficulté de la grille
- 1 ligne validée → points selon la difficulté de la grille
- 1 grille validée → points selon la difficulté de la grille

<br>

**2. Ajout des bonus spécifiques aux livres :**
- Chaque mois, 2 ou 3 lettres donnent des points bonus aux livres → points selon la difficulté de la lettre
- Lettre présente plusieurs fois dans les initiales d'un livre → points de la case doublés ou triplés _(exemple : x 2 pour un livre de **R**ick **R**iordan)_

<br>

**3. Affichage des résultats :**
- Affichage des grilles complètes avec le meilleur score → détail des livres qui valident la grille
- Contrainte : 1 livre ne peut être utilisé qu'une seule fois
- Affichage de la meilleure grille incomplète → détail des validations + suggestions de lectures pour les cases non validées

<br>

**4. Traitement des données :**
- Récupération du titre, prénom et nom d'auteur à partir des fichiers .txt
- Récupération de la lettre associée, _non accentuée_
- Traitement général des auteurs → le premier mot est le prénom, le dernier mot est le nom

<br>

**5. Cas particuliers - titres :**
- Les articles ne comptent pas _(exemple : Les Monstres → lettre M)_
- Tomes de séries → seul le titre du tome compte
- Pas de titre spécifique pour le tome → on utilise le titre de la série ou la lettre X

<br>

**6. Cas particuliers - auteurs :**
- Les particules _('van', 'le', 'de la', etc.)_ ne comptent pas si elles sont détachées du nom
- Auteur avec un seul nom _(exemple : 'Tiphs')_ → pour le prénom et le nom, on utilise soit la lettre X soit l'initiale du nom
- Auteur anonyme → 'X' pour le prénom et le nom

<br>

---
<br>

## 🌟 Merci d'avoir jeté un œil à mon travail ; si vous avez des suggestions, n'hésitez pas à me contacter sur [LinkedIn](https://linkedin.com/in/flora-trecul/) !
