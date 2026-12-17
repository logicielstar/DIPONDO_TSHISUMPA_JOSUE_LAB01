# UPL Mining Data Platform — LAB-01

Dossier de soumission du Travail Pratique LAB-01 (*Configuration d'une infrastructure Data Engineering pour UPL Mining Data Platform*).

## Contenu du dossier
- `Rapport_LAB01.pdf` : rapport technique complet
- `Screenshots/` : captures d'écran numérotées `01` à `14`
- `Scripts/test_minio.py` : test de disponibilité MinIO
- `Scripts/test_sqlserver.py` : test de connexion SQL Server via `pyodbc`
- `Scripts/setup_upl_dwh.sql` : scripts SQL de base (`UPL_DWH` et `upl_etl`)
- `requirements.txt` : dépendances Python
- `.env.example` : modèle sans secrets ni mots de passe
- `docker-compose.yml` : définition du service MinIO

## Exécution rapide
```bash
pip install -r requirements.txt
cp .env.example .env
python Scripts/test_sqlserver.py
python Scripts/test_minio.py
```
