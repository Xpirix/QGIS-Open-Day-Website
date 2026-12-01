---
title: "Freestyling with QGIS"
date: "2021-08-27T14:00:00Z"
session: 3
event: "QOD-August-2021"
wiki_url: "https://github.com/qgis/QGIS/wiki/QOD-August-2021"
time: "14h00 UTC"
time_url: "https://www.timeanddate.com/worldclock/fixedtime.html?year=2021&month=8&day=27&hour=14&min=00&sec=0&msg=QGISOpenDay-Touringmodelbuilder"
duration: "~1 hr"
presenters:
  - "Tim Sutton and You!"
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
youtube_id: "ZLmdft26seE"
youtube_url: "https://youtu.be/ZLmdft26seE"
---

This is going to be something a little different:
- We are going to make a randomly generated DEM at the start of the session
- The DEM will be shared on GitHub
- You can follow along by downloading the DEM
- What follows will be a freestyle session where I take the DEM and see how interesting a map I can make with it using only the DEM, datasets derived from it, or new data captured locally during the session.
- You can follow along trying to replicate what I do or use your imagination to make your own fantasy map
- At the end of the session share screenshots of work, and if possible the project and we will give a QGIS mug to the winner!

You can create your own procedurally generated DEM using [this module](https://github.com/vikineema/dem-utils) (python 3) or [this module](https://github.com/ArMoraer/dem-utils) (python 2) using a command like this:

```
python3 dem_generator.py --width 2000 --height 2000 --waterratio 0.3 --island --preset mountainous_island dem.tif
```

![Mug](https://www.qgis.org/en/_images/shop_mug_2017.png)

 To share your entries, and for more info, see the [Freestyle Page](https://github.com/timlinux/QGIS-Freestyle/blob/main/README.md)!

[![QGIS Freestyle](https://img.youtube.com/vi/ZLmdft26seE/0.jpg)](https://www.youtube.com/watch?v=ZLmdft26seE)
