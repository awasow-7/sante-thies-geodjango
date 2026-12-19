
// Données envoyées par la vue (balises json_script du template carte.html)
var lire = function (id) { return JSON.parse(document.getElementById(id).textContent); };

var etablissements = lire("etablissements");   // GeoJSON (serialize 'geojson')
var communes = lire("communes");               // GeoJSON
var categories = lire("categories");           // {id: nom}
var nomsCommunes = lire("noms-communes");      // {id: nom}
var totaux = lire("totaux");                   // {id commune: nombre d'établissements}
var urlDetail = lire("url-detail");            // ex. /mon_application/detail_etablissements/0/

var palette = ["#d62728", "#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd", "#8c564b", "#e377c2"];
var couleurs = {};
Object.keys(categories).forEach(function (id, i) {
    couleurs[id] = palette[i % palette.length];
});

var echapper = function (texte) {
    var d = document.createElement("div");
    d.textContent = texte;
    return d.innerHTML;
};

var communesLayer;

// Survol / sortie sur une commune (comme dans le dépôt du prof)
var mouseoverFunction = function (e) {
    var layer = e.target;
    layer.setStyle({ weight: 4, color: "orange", dashArray: "" });
    layer.bringToFront();
};
var mouseoutFunction = function (e) {
    communesLayer.resetStyle(e.target);
};

var onEachCommune = function (feature, layer) {
    layer.on({ mouseover: mouseoverFunction, mouseout: mouseoutFunction });
    layer.bindPopup(
        "<div class='popup'><h5>" + echapper(feature.properties.nom) + "</h5><p>" +
        (totaux[feature.id] || 0) + " établissement(s)</p></div>"
    );
};

window.addEventListener("map:init", function (e) {
    var map = e.detail.map;                                   // objet carte Leaflet
    var lc = map.layerscontrol || L.control.layers().addTo(map); // contrôle des couches

    // --- couche des communes ---
    communesLayer = L.geoJSON(communes, {
        style: { color: "darkblue", weight: 2, fillOpacity: 0.05 },
        onEachFeature: onEachCommune
    }).addTo(map);
    lc.addOverlay(communesLayer, "Communes");

    // --- couche des établissements (au-dessus des communes) ---
    map.createPane("etabs");
    map.getPane("etabs").style.zIndex = 650;
    var etabsLayer = L.layerGroup().addTo(map);
    lc.addOverlay(etabsLayer, "Établissements");

    var selCat = document.getElementById("filtre-categorie");
    var selCom = document.getElementById("filtre-commune");
    var compteur = document.getElementById("compteur");

    Object.keys(categories).forEach(function (id) { selCat.add(new Option(categories[id], categories[id])); });
    Object.keys(nomsCommunes).forEach(function (id) { selCom.add(new Option(nomsCommunes[id], nomsCommunes[id])); });

    function afficher() {
        etabsLayer.clearLayers();
        var n = 0, bornes = [];
        etablissements.features.forEach(function (f) {
            if (!f.geometry) { return; }
            var p = f.properties;
            var cat = categories[p.categorie] || "";
            var com = nomsCommunes[p.commune] || "";
            if (selCat.value && cat !== selCat.value) { return; }
            if (selCom.value && com !== selCom.value) { return; }
            var ll = [f.geometry.coordinates[1], f.geometry.coordinates[0]];
            L.circleMarker(ll, {
                pane: "etabs", radius: 7, color: "#fff", weight: 1.5,
                fillColor: couleurs[p.categorie] || "#555", fillOpacity: 0.9
            }).bindPopup(
                "<strong>" + echapper(p.nom) + "</strong><br>" + echapper(cat) +
                "<br>Commune : " + echapper(com) +
                "<br><a href='" + urlDetail.replace("/0/", "/" + f.id + "/") + "'>Voir le détail</a>"
            ).addTo(etabsLayer);
            bornes.push(ll);
            n++;
        });
        compteur.textContent = n + " établissement(s)";
        return bornes;
    }

    var bornes = afficher();
    if (communesLayer.getLayers().length) {
        map.fitBounds(communesLayer.getBounds());
    } else if (bornes.length) {
        map.fitBounds(bornes, { padding: [40, 40] });
    }
    var recadrer = function () {
        var b = afficher();
        if (b.length) { map.fitBounds(b, { padding: [40, 40], maxZoom: 15 }); }
    };
    selCat.addEventListener("change", recadrer);
    selCom.addEventListener("change", recadrer);

    // bouton « me localiser » (plugin LocateControl de django-leaflet, comme chez le prof)
    if (L.control.locate) { L.control.locate().addTo(map); }

    // légende
    var legende = L.control({ position: "bottomright" });
    legende.onAdd = function () {
        var div = L.DomUtil.create("div", "legende");
        div.innerHTML = Object.keys(categories).map(function (id) {
            return "<div><i style='background:" + couleurs[id] + "'></i>" + echapper(categories[id]) + "</div>";
        }).join("");
        return div;
    };
    legende.addTo(map);
});
