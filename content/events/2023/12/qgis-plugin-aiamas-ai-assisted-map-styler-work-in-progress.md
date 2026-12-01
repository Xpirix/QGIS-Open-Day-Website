---
title: "QGIS Plugin AIAMAS - AI-Assisted Map Styler (work-in-progress)"
date: "2023-12-08T10:00:00Z"
session: 2
event: "QOD-December-2023"
wiki_url: "https://github.com/qgis/QGIS/wiki/QOD-December-2023"
time: "10h00 UTC"
time_url: "https://www.timeanddate.com/worldclock/fixedtime.html?year=2023&month=12&day=08&hour=10&min=00&sec=0&msg=QGISOpenDay-session2"
duration: "~45 min"
presenters:
  - "Stefan Keller"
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
country: "Switzerland"
language: "English"
youtube_id: "GsnwlWwBBKY"
youtube_url: "https://youtube.com/live/GsnwlWwBBKY?feature=share"
---

This talk is about a work-in-progress QGIS plugin that uses AI to suggest map symbols (icons), including their color, for newly loaded datasets. The goal of the talk is to gather examples of layer names and feedback from the community in the early stages of implementation.
The plugin uses semantic search to match layer names with colors and map symbols/icons. Suggested colors can be adapted to a color palette for web optimization or color-blindness. Behind the scenes, machine learning algorithms are used such as pre-trained large language models and clustering (open source sentence transformers from Hugging Face). This is like asking ChatGPT "What is the color of playgrounds on a map? Please output as RGB code in a sentence". This allows the user to quickly create visually appealing maps without tedious manual work.
