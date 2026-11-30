# CCL Lait — Gestion des cuves et contrôle qualité

Module complémentaire pour Odoo visant à enrichir la gestion des stocks avec des informations propres à la réception et au stockage du lait.

> **État du dépôt :** version nettoyée et documentée du code source fourni. Le nettoyage ne constitue pas une validation fonctionnelle ni une certification de compatibilité avec une version précise d'Odoo.

## Fonctionnalités présentes dans le code

- Marquage des produits comme produits laitiers (`product.template.is_milk`).
- Identification des emplacements utilisés comme cuves à lait.
- Définition d'une capacité maximale et calcul d'un volume courant à partir des quantités de stock.
- Ajout d'informations de transport sur les transferts/réceptions : citerne, chauffeur, heure d'arrivée et volume annoncé.
- Saisie du résultat du test pH, de la température et du résultat laboratoire.
- Blocage de la validation d'un transfert lorsque le pH est refusé, le laboratoire est non conforme ou la température est hors de l'intervalle codé (2 à 6 °C).
- Vue Kanban des cuves avec indicateur visuel de remplissage.

## Technologies

- Odoo ORM
- Python
- XML (vues et menus Odoo)
- CSV (fichier de droits d'accès fourni)

## Dépendances déclarées

Le manifeste déclare le module `stock` comme dépendance. Les autres dépendances transitives sont gérées par Odoo.

## Installation

1. Copier le dossier `ccl_lait` dans un répertoire d'addons personnalisé.
2. Vérifier que ce répertoire est déclaré dans `addons_path` de la configuration Odoo.
3. Redémarrer le serveur Odoo.
4. Activer le mode développeur, mettre à jour la liste des applications, puis rechercher **Module CCL Lait**.
5. Installer le module sur une base de test avant toute utilisation réelle.

Exemple de lancement (à adapter à votre installation) :

```bash
./odoo-bin -c /etc/odoo.conf -d nom_de_la_base -u ccl_lait
```

## Structure

```text
ccl_lait/
├── __init__.py
├── __manifest__.py
├── controllers/
│   ├── __init__.py
│   └── controllers.py
├── demo/
│   └── demo.xml
├── models/
│   ├── __init__.py
│   ├── product_template.py
│   ├── stock_location.py
│   └── stock_picking.py
├── security/
│   └── ir.model.access.csv
└── views/
    └── stock_views.xml
```

## Points à vérifier avant une utilisation réelle

Les points suivants sont visibles dans le code source et doivent être traités/testés avant de présenter le module comme prêt pour la production :

1. **Périmètre des réceptions :** `is_milk_reception` est défini avec `default=True`. Cela peut appliquer les contrôles lait à tous les transferts créés, et pas uniquement aux réceptions de lait. Il faut définir une règle métier fiable (type d'opération ou activation explicite).
2. **Champs qualité obligatoires :** le code bloque les valeurs explicitement refusées, mais ne vérifie pas que le pH et le résultat laboratoire ont été renseignés. La température vaut par défaut `0`, ce qui provoque un blocage si elle n'est pas saisie.
3. **Calcul du volume :** `current_volume` est calculé sans décorateur `@api.depends`. Il faut vérifier l'actualisation du calcul après chaque mouvement de stock et définir les dépendances adaptées à la version d'Odoo utilisée.
4. **Capacité maximale :** aucune règle serveur ne bloque un stockage dépassant `max_capacity`.
5. **Unité de mesure :** le calcul additionne `stock.quant.quantity`. Il faut garantir que l'unité de stock du produit correspond bien aux litres avant d'afficher le résultat en L.
6. **Volume annoncé/réceptionné :** le champ `announced_volume` est saisi, mais le code fourni ne le compare pas au volume effectivement reçu.
7. **Droits d'accès :** le fichier `security/ir.model.access.csv` référence `model_ccl_lait_ccl_lait`, alors qu'aucun modèle `ccl.lait` correspondant n'apparaît dans le code fourni. Ce CSV n'est pas déclaré dans la liste `data` du manifeste actuel ; ne pas l'ajouter sans corriger cette référence.
8. **Compatibilité Odoo :** les vues XML et le comportement ORM doivent être testés sur la version exacte d'Odoo ciblée. Le manifeste fourni ne précise pas explicitement une version Odoo.

## Limites connues du paquet fourni

- Les routes du contrôleur sont commentées : aucune route active n'est fournie.
- Le fichier de démonstration contient du contenu commenté : aucune donnée de démonstration active n'est chargée.
- Aucun test automatisé n'est inclus.
- Le paquet ne contient pas le serveur Odoo ni une base de données : c'est un addon, pas une installation ERP complète.

## Licence

Le manifeste déclare `LGPL-3`. Consultez les obligations de cette licence avant redistribution.
