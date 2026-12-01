---
title: "qlyrx plugin"
date: "2021-10-29T14:00:00Z"
session: 4
event: "QOD-October-2021"
wiki_url: "https://github.com/qgis/QGIS/wiki/QOD-October-2021"
time: "14h00 UTC"
time_url: "https://www.timeanddate.com/worldclock/fixedtime.html?year=2021&month=10&day=29&hour=14&min=00&sec=0&msg=QGISOpenDay-Bogin"
duration: "30 minutes"
presenters:
  - "Dror Bogin"
organizers:
  - name: "Amy"
    role: "Session planning and speaker coordination"
    contact: "@Amz"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
  - name: "Seabilwe"
    role: "Social Media"
    contact: "@Seabilwe"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
  - name: "Victoria"
    role: "Support"
    contact: "@Victoria Neema"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
  - name: "Zinzi"
    role: "Publishing platform and workflows"
    contact: "@zinzixakayi"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
country: "Israel"
language: "English"
youtube_id: "KqUD0Ywlcl0"
youtube_url: "https://youtu.be/KqUD0Ywlcl0"
---

Passing data between proprietary and open source GIS software is easy, passing symbology is hard. While parsing esri ArcMap .lyr files into QGIS is still in development, qlyrx allows you to get the symbology out of esri's ArcGis Pro's .lyrx files, apply that symbology to the same data and convert it to QGIS .qml. The plugin uses base python modules along with PyQGIS to make the parsing process as easy as possible. To use the plugin you open the window, select your layer, select the .lyrx file with its style and click OK. I'll talk about how we got stated with developing the plugin, show how to use it, and where is development headed.
