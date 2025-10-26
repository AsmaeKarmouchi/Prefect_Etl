<h2> Installation et Configuration</h2>

<h3> 1️ Créer un environnement virtuel</h3>
<pre><code>python -m venv venv
</code></pre>

<h3> 2️ Activer l’environnement virtuel</h3>

<p><strong>Sous Windows :</strong></p>
<pre><code>venv\Scripts\activate
</code></pre>

<p><strong>Sous macOS / Linux :</strong></p>
<pre><code>source venv/bin/activate
</code></pre>

<hr>

<h3> 3️ Installer les dépendances</h3>
<pre><code>pip install -r requirements.txt
</code></pre>

<p><strong>Contenu du fichier <code>requirements.txt</code> :</strong></p>
<pre><code>prefect==2.14.6
pandas
requests
</code></pre>

<p> <code>sqlite3-binary</code> n’a pas besoin d’être installé : il est inclus dans Python par défaut.</p>

<hr>

<h3> Lancer le pipeline ETL</h3>
<pre><code>python etl_prefect.py
</code></pre>

<p>Le flow exécutera automatiquement les trois étapes :</p>
<ol>
  <li><strong>Extraction</strong> : récupération des données Vélib’ via l’API publique.</li>
  <li><strong>Transformation</strong> : nettoyage, filtrage et ajout d’un indicateur de disponibilité.</li>
  <li><strong>Chargement</strong> : insertion des données dans une base SQLite locale (<code>velib_data.db</code>).</li>
</ol>

<hr>

<h3> Visualisation avec Prefect UI <em>(optionnel)</em></h3>

<p>Lance le serveur local Prefect pour suivre les exécutions du flow :</p>
<pre><code>prefect server start
</code></pre>

<p>Puis ouvre <a href="http://127.0.0.1:4200" target="_blank">http://127.0.0.1:4200</a> pour accéder à l’interface.</p>

<h4>Vue du Dashboard</h4>
<img src="./Dashboard.png" width="800" height="500" alt="Dashboard Prefect">

<h4>Graphe d’exécution</h4>
<img src="./image.png" width="800" height="500" alt="Graphique d’exécution Prefect">

<hr>

<h3> Auteur</h3>
<p><strong>Asmae Karmouchi</strong></p>
