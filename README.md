# AmbuLink
# Test PFE — ING-01 : Moteur intelligent de dispatch et de routage

**Candidate :** Ons Ghariani  
**Entreprise :** AmbuLink  
**Sujet choisi :** `ING-01` — Affectation de 10 appels d'urgence à 5 ambulances (données fictives)

---

## Contenu du dépôt
- `dispatch.py` : Script Python autonome exécutant l'algorithme de dispatch et affichant les affectations ainsi que le bilan par ambulance dans le terminal.
- `index.html` : Interface web légère (HTML/CSS/JS autonome) reprenant la charte graphique d'AmbuLink (bleu marine et rouge urgence), le logo/emblème, des icônes d'ambulances, une carte 2D interactive (clic sur une ligne pour mettre en valeur un trajet) et le tableau des affectations.

---

## Explication de la logique (Critères, Limites, Améliorations)

- **Critères de décision :** L'algorithme priorise d'abord les appels selon leur niveau de gravité médicale (`1 = Critique` traité en priorité absolue avant les niveaux `2` et `3`). Pour chaque appel, il sélectionne ensuite l'ambulance minimisant le délai estimé d'arrivée, calculé en additionnant la distance jusqu'au patient et le temps d'attente résiduel si l'ambulance est déjà engagée sur une intervention. Dès qu'une ambulance est affectée, sa position est mise à jour vers le lieu de l'appel.
- **Limites actuelles :** Les distances sont calculées « à vol d'oiseau » (distance euclidienne sur une grille fictive), sans tenir compte du réseau routier réel, des sens interdits ni du trafic. De plus, la durée d'intervention sur place est fixée de manière constante (10 minutes) et le trajet vers l'hôpital de destination n'est pas encore intégré.
- **Améliorations possibles :** Intégrer une API de calcul d'itinéraires réels (Google Maps) pour estimer les temps de trajet avec trafic, distinguer le niveau d'équipement des véhicules (ambulances médicalisées SMUR vs transport sanitaire simple), et remplacer l'affectation séquentielle par une optimisation globale (algorithme hongrois) afin de réduire le temps d'attente moyen sur l'ensemble des appels simultanés.

---

## Exécution rapide
```bash
python dispatch.py
