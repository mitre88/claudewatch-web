### 1. Donnez-lui un moyen de vérifier son travail
Dites comment vous saurez que c’est terminé : un test qui doit passer, un résultat attendu, une capture à reproduire.

```text title="Exemple" copy
Ajoute 10 % de remise aux commandes de plus de 100 €. C’est terminé quand npm test passe et qu’une commande d’exactement 100 € n’a pas de remise.
```

### 5. Posez une question à part
`/btw` répond à une petite question sur la session sans l’ajouter à la conversation.

```text title="Claude Code" copy
/btw quel fichier as-tu modifié en premier ?
```

### 8. Lancez une commande sans sortir
Commencez par `!` pour utiliser le terminal. Le résultat entre dans la session et Claude peut s’en servir.

```text title="Claude Code" copy
! git status
```

### 11. Repartez de zéro entre deux tâches
La conversation de la tâche précédente alourdit chaque nouveau message. Donnez-lui un nom en sortant et vous pourrez y revenir.

```text title="Claude Code" copy
/clear export-factures
```

### 12. Compactez avec des consignes
Dites ce qui doit survivre au résumé.

```text title="Claude Code" copy
/compact garde les noms des tests en échec et les décisions prises
```

### 14. Gardez vos limites sous les yeux
Demandez une ligne d’état avec vos mots et Claude Code écrit le script.

```text title="Claude Code" copy
/statusline affiche le pourcentage utilisé sur cinq heures et sur la semaine
```

### 18. Demandez un texte qui tient sur l’écran
Le téléphone est bon pour décider et mauvais pour lire des diffs. Indiquez la longueur dans le message.

```text title="Court exprès" copy
Résume les changements d’aujourd’hui en cinq lignes. Termine par la seule décision que tu attends de moi.
```
