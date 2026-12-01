---
title: "Making Point Clouds with OpenDroneMap"
date: "2021-01-29T12:30:00Z"
session: 4
event: "QHF-January-2021"
wiki_url: "https://github.com/qgis/QGIS/wiki/QHF-January-2021"
time: "12H30 UTC"
time_url: "https://www.timeanddate.com/worldclock/fixedtime.html?year=2021&month=1&day=29&hour=12&min=30&sec=0&msg=QGISOpenDay-PointClouds"
duration: "1 hour"
presenters:
  - "Jorge Gustavo"
hosts:
  - "Tim Sutton"
language: "English"
youtube_id: "FYoEP7Sodnw"
youtube_url: "https://youtu.be/FYoEP7Sodnw"
---

We will use [OpenDroneMap](https://www.opendronemap.org/) to get point clouds from images. OpenDroneMap can run from docker, so you don't have to install anything (you must have docker, of course). We will use WebODM, which is ODM with a nice web interface.

We will cover the full life cycle, starting from surveying ground control points. Ground control points will be collected using an [ArduSimple](https://www.ardusimple.com/) precise GPS with live corrections. It costs around 400 €. We will use [SW Maps](https://play.google.com/store/apps/details?id=np.com.softwel.swmaps), made in Nepal. It is not open source. It is free and the author Avinab Malla answers emails. SW Maps enables the use of and eternal GPS and supports live differential corrections.

They we will fly using Pix4D Capture. It is not open source. It is free and there is a community support forum. Any equivalent software can be used to get the pictures.

We discuss some good practices for the flight, like flight height, image overlapping, camera angle, etc. Some flights will be made available using different configurations.

Then we run OpenDroneMap. OpenDroneMap is a huge software stack. Processing images with full resolution requires lots of RAM and takes time. We will see how easy is to use multiple nodes to run it (so you can take advantage of computers near by). Before using the point cloud in QGIS, we will briefly introduce some nice visualizations tools already available in ODM.

Finally, we will open the point cloud in QGIS.
