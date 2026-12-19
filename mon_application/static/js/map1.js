const data =  {
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "UFR_SES": "ufr_ses",
        "Laboratoires": "laboratoire",
        "Rectorat": "rectorat",
        "Restaurant": "restaurant",
        "Amphi": "amphi"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9621443,
          14.79163
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "Laboratoires": "laboratoire"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.961179,
          14.792121
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "Rectorat": "rectorat"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9610384,
          14.7913291
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "Restaurant": "restaurant"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9609462,
          14.7911116
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "Amphi": "amphi"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9615591,
          14.7906485
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {},
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9626405,
          14.7901815
        ]
      }
    }
  ]
}
window.addEventListener("map:init", function (e) {
    const detail = e.deatil
    const map = e.detail.map;                                   // objet carte Leaflet
    const lc = map.layerscontrol || L.control.layers().addTo(map); // contrôle des couches
    const data_Geijson = L.geoJSON (JSON.parse(data).addTo(map));
    L.geoJSON(data).addTo(map)



    
}),false;