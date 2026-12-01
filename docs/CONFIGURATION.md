# ⚙️ Configuration des workflows — SampleV1.

Guide de paramétrage étape par étape des deux workflows GitHub Actions
du projet (🌤️ Weather Report et ✅ Daily Sign-in).

### 1. Pousser les fichiers sur GitHub
Placez les fichiers dans le dépôt selon la structure :
- **.github/workflows/weather_report.yml**
- **.github/workflows/daily_sign.yml**
- **src/weather_push.py**
- **src/daily_sign.py**
>Commitez et poussez sur la branche main (les crons ne se déclenchent que sur la branche par défaut). Vérifiez dans l'onglet Actions que les deux workflows apparaissent.

### 2. Obtenir les clés API
### 3. Créer les secrets
1. Settings → Secrets and variables → Actions.
2. Onglet Secrets → Nouveau secret de dépôt.
3. Créer les 3 secrets
4. Créer les variables optionnelles
Onglet Variables → Nouvelle variable de dépôt.
5. Tester manuellement
Onglet Actions → sélectionner le workflow → Run workflow → branche main.
* *Ouvrir l'exécution pour consulter les logs de chaque étape*.
✅ Vert = configuration OK. ❌ Rouge = cliquer sur l'étape en échec pour voir l'erreur (secret manquant, clé invalide…).

6. Horaires (crons, en UTC)
Syntaxe cron : minute heure * * * (ex. 0 8 * * * = 08h00 UTC = 09h00 Paris en hiver).

7. Points de vigilance
- Les crons peuvent être retardés de quelques minutes par GitHub lors des pics de charge (normal).
- Les crons ne se déclenchent que sur la branche par défaut (main).
- Ne jamais committer les secrets en clair : ils sont injectés via ${{ secrets.NOM }}.
