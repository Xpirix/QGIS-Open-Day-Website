---
title: "The Proxy Handler plugin"
date: "2023-09-29"
session: 2
event: "QOD-September-2023"
wiki_url: "https://github.com/qgis/QGIS/wiki/QOD-September-2023"
time: "11h00"
time_url: "https://www.timeanddate.com/worldclock/fixedtime.html?year=2023&month=09&day=29&hour=11&min=00&sec=00&msg=QGISOpenDay-session3"
duration: "~30 min"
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
  - name: "Luna"
    role: "Session planning and speaker coordination"
    contact: "@Luna Asefaw"
    contact_url: "https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ"
country: "Israel"
language: "English"
youtube_id: "yZZ2cLMChZE"
youtube_url: "https://youtube.com/live/yZZ2cLMChZE?feature=share"
jitsi_url: "https://meet.jit.si/InsufficientEndingsPossessElsewhere"
---

The [Proxy Handler plugin](https://plugins.qgis.org/plugins/prefix_proxy/) is used for adding a prefix proxy to specific URLs, i.e. their addresses are built in the following way:

`[https://proxy.server.url/proxy]?[https://the.service.you/need/probably/arcgis/rest/services]?[url_params=their values]`

This is needed because QGIS allows setting a global proxy, but not a prefix proxy, and not for specific URLs. For Layers that need other URL parameters (like OGC WMS/WFS/etc. or ArcGIS REST), the question mark (?) in the middle of the URL causes QGIS to drop the necessary second question mark and construct the other URL parameters poorly.
