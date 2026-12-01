---
title: "Automatic identification of ditches and streams in elevation data using raster algorithms"
date: "2021-09-24T13:00:00Z"
session: 2
event: "QOD-September-2021"
wiki_url: "https://github.com/qgis/QGIS/wiki/QOD-September-2021"
time: "13h00 UTC"
time_url: "https://www.timeanddate.com/worldclock/fixedtime.html?year=2021&month=9&day=24&hour=13&min=00&sec=0&msg=QGISOpenDay-IMMO"
duration: "~40 min"
presenters:
  - "Jacob Levallius"
organizers:
  - name: "Amy"
    role: "Session planning and speaker coordination"
    contact: "@Amz"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
  - name: "Zinzi"
    role: "Publishing platform and workflows"
    contact: "@zinzixakayi"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
  - name: "Seabilwe"
    role: "Social Media"
    contact: "@Seabilwe"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
  - name: "Victoria"
    role: "Support"
    contact: "@Victoria Neema"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
country: "Sweden"
language: "English"
youtube_id: "fz6-94uBoig"
youtube_url: "https://youtu.be/fz6-94uBoig"
---

Hydrological flow models are today commonly made using surface elevation sourced from LIDAR data. One big problem with this elevation data when calculating water flow is that culverts aren't represented and therefore the elevation data needs to be modified. Culverts have to be identified, digitised and "burned" into the elevation raster. Culverts are usually found along ditches and streams and these can to some degree be identified visually in the elevation raster using hillside symbology. However, if ditches and streams could be automatically identified the process of finding culverts would be easier. This presentation shows how to automatically identify ditches and streams of certain sizes and shapes using raster calculations with slope, aspect and neighbourhood analysis. The resulting raster features are then converted to polylines for further workflows to find and digitise culverts.
